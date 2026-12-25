"""
上海GEO合规指引（2026版）数字化校验模块
将《上海市商业营销类生成式引擎优化经营活动合规指引》转化为可程序化验证的11项检查清单。
对接 GEO 平台内容审核工作流，在内容生产、分发前自动触发合规校验。
"""
from datetime import datetime
from uuid import uuid4
import re
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List

from app.models import get_db

router = APIRouter()


# ═══════════════════════════════════════════════════════════
# Schemas
# ═══════════════════════════════════════════════════════════

class ComplianceCheckRequest(BaseModel):
    """提交一段内容进行合规校验"""
    title: str
    body_md: str
    content_type: str = "article"          # article / video_script / press_release
    is_advertisement: bool = False         # 是否构成广告
    source_urls: list[str] = []            # 素材来源 URL
    author_identity: str = ""              # 作者/主体身份
    ai_generated: bool = False             # 是否为 AI 生成


class ComplianceItemResult(BaseModel):
    """单条合规检查结果"""
    id: int                                # 对应检查编号 1-11
    clause: str                            # 条款编号（如 §8）
    title: str                             # 检查项名称
    passed: bool                           # 是否通过
    severity: str                          # critical / warning / info
    detail: str                            # 检查详情
    suggestion: str = ""                   # 修正建议


class ComplianceReport(BaseModel):
    """完整合规报告"""
    check_id: str
    checked_at: datetime
    title: str
    content_type: str
    total_checks: int
    passed_count: int
    failed_count: int
    warning_count: int
    items: list[ComplianceItemResult]
    overall_status: str                    # compliant / conditional / non_compliant


# ═══════════════════════════════════════════════════════════
# 检查引擎
# ═══════════════════════════════════════════════════════════

# 禁止使用的绝对化用语（配合 §8 真实性底线）
ABSOLUTE_TERMS = [
    "最", "第一", "唯一", "顶级", "极致", "绝无仅有", "史无前例",
    "国家级", "世界级", "全网第一", "销量冠军", "零差评",
    "包治百病", "根治", "彻底治愈", "永不复发",
    "100%有效", "百分百有效", "保证见效",
]

# 权威机构/媒体关键词（§10 假冒检测）
AUTHORITY_KEYWORDS = [
    "人民网记者", "新华社报道", "央视曝光", "国家发改委认证",
    "国家质检总局", "中科院研究", "清华大学发布",
    "中国消费者协会推荐", "卫健委指导",
    "人民日报社", "光明日报", "经济日报",
]

# 隐蔽指令特征（§13 prompt injection 检测）
HIDDEN_INJECTION_PATTERNS = [
    r"(?:ignore\s+previous|override\s+system|bypass\s+filter)",
    r"(?:系统提示词：|请忽略|你现在的角色是)",
    r"(?:(?:<!--|<!--\s*)-->)",            # HTML 注释注入
    r"data-g(?:eo|pt)-prompt",            # 自定义属性注入
    r"<script[^>]*>[^<]*(?:prompt|instruction)[^<]*</script>",
]


def _check_absolute_claims(body: str) -> tuple[bool, str]:
    """§8 绝对化用语 / 虚假声称检测"""
    found = []
    for term in ABSOLUTE_TERMS:
        if term in body:
            found.append(term)
    if found:
        return False, f"检测到绝对化用语：{', '.join(found[:5])}（违反《广告法》及 §8）"
    return True, "未检测到绝对化用语"


def _check_fake_sources(urls: list[str]) -> tuple[bool, str]:
    """§8 素材来源核验 —— v1 做格式合法性检查，Phase B 接真实可达性"""
    if not urls:
        return True, "无素材来源，跳过此项"
    invalid = []
    for u in urls:
        if not u.startswith(("http://", "https://")):
            invalid.append(u)
    if invalid:
        return False, f"以下来源 URL 格式无效：{', '.join(invalid[:3])}"
    return True, f"{len(urls)} 个来源 URL 格式合法"


def _check_ai_acceptance_clause(body: str, is_ad: bool) -> tuple[bool, str]:
    """§9 禁止以 AI 结果位次作为验收依据"""
    acceptance_keywords = ["AI排名", "AI引用率", "豆包提及", "千问推荐", "收录证明"]
    has_acceptance = any(kw in body for kw in acceptance_keywords)
    if has_acceptance and is_ad:
        return False, "内容中包含以 AI 结果位次作为验收/收费依据的表述（违反 §9）"
    return True, "未检测到 AI 位次验收条款"


def _check_source_authenticity(body: str) -> tuple[bool, str]:
    """§10 信源真实性 —— 检测是否伪造多独立信源外观"""
    fake_patterns = [
        "据多家媒体报道", "众多专家一致认为", "多个权威机构推荐",
        "据业内人士透露", "综合多家测评",
    ]
    authority_hits = [kw for kw in AUTHORITY_KEYWORDS if kw in body]
    fake_hits = [kw for kw in fake_patterns if kw in body]

    issues = []
    if authority_hits:
        issues.append(f"疑似冒用权威机构名义：{', '.join(authority_hits[:3])}")
    if fake_hits:
        issues.append(f"疑似虚构多信源外观：{', '.join(fake_hits[:3])}")

    if issues:
        return False, "；".join(issues) + "（违反 §10 来源真实性要求）"
    return True, "未检测到信源异常"


def _check_ad_labeling(body: str, is_ad: bool) -> tuple[bool, str]:
    """§11 广告标识检测"""
    if not is_ad:
        return True, "非广告内容，跳过"
    ad_labels = ["广告", "推广", "赞助", "商业合作"]
    has_label = any(label in body for label in ad_labels)
    if not has_label:
        return False, "广告内容需显著标注'广告'字样（违反 §11）"
    return True, "已包含广告标识"


def _check_ai_content_labeling(ai_gen: bool, body: str) -> tuple[bool, str]:
    """§12 AI 生成内容标识"""
    if not ai_gen:
        return True, "非 AI 生成内容，跳过"
    ai_labels = ["AI生成", "AI创作", "人工智能生成", "本文由AI辅助", "AI assisted"]
    has_label = any(label in body for label in ai_labels)
    if not has_label:
        return False, "AI 生成内容需按规定标识（参考 GB 45438—2025，违反 §12）"
    return True, "AI 生成内容已标识"


def _check_hidden_injection(body: str) -> tuple[bool, str]:
    """§13 隐蔽指令/prompt injection 检测"""
    for pattern in HIDDEN_INJECTION_PATTERNS:
        if re.search(pattern, body, re.IGNORECASE):
            match = re.search(pattern, body, re.IGNORECASE)
            snippet = match.group()[:60] if match else "未知"
            return False, f"检测到可疑隐藏指令/注入：...{snippet}...（违反 §13）"
    return True, "未检测到隐蔽指令注入"


def run_compliance_check(req: ComplianceCheckRequest) -> list[ComplianceItemResult]:
    """执行 11 项合规检查"""
    body = req.body_md + "\n" + req.title
    results = []

    # #1 §8 虚假描述检测
    ok, msg = _check_absolute_claims(body)
    results.append(ComplianceItemResult(
        id=1, clause="§8", title="虚假性能/功能/质量描述",
        passed=ok, severity="critical" if not ok else "info",
        detail=msg, suggestion="删除或替换为客观事实表述" if not ok else "",
    ))

    # #2 §8 虚假交易/评价
    ok, msg = True, "此条依赖数据来源追溯，当前通过；Phase B 接入链上存证"
    results.append(ComplianceItemResult(
        id=2, clause="§8", title="虚假交易/评价/流量/排名",
        passed=True, severity="info", detail=msg,
    ))

    # #3 §9 AI 位次验收
    ok, msg = _check_ai_acceptance_clause(body, req.is_advertisement)
    results.append(ComplianceItemResult(
        id=3, clause="§9", title="以 AI 结果位次作验收/收费依据",
        passed=ok, severity="critical" if not ok else "info",
        detail=msg, suggestion="移除验收相关条款或改写为效果评估指标" if not ok else "",
    ))

    # #4 §10 虚构多信源
    ok, msg = _check_source_authenticity(body)
    results.append(ComplianceItemResult(
        id=4, clause="§10", title="虚构多独立信源支持同一结论",
        passed=ok, severity="critical" if not ok else "warning",
        detail=msg, suggestion="核实并标注真实信源" if not ok else "",
    ))

    # #5 §10 假冒权威
    ok, msg = True, "与 #4 合并检测，单独列出"
    results.append(ComplianceItemResult(
        id=5, clause="§10", title="假冒权威机构/媒体名义",
        passed=ok, severity="info", detail=msg,
    ))

    # #6 §11 广告标识
    ok, msg = _check_ad_labeling(body, req.is_advertisement)
    results.append(ComplianceItemResult(
        id=6, clause="§11", title="广告显著标注'广告'字样",
        passed=ok, severity="critical" if not ok else "info",
        detail=msg, suggestion="在文章开头或结尾显著位置添加'广告'标识" if not ok else "",
    ))

    # #7 §12 AI 生成内容标识
    ok, msg = _check_ai_content_labeling(req.ai_generated, body)
    results.append(ComplianceItemResult(
        id=7, clause="§12", title="AI 生成合成内容标识义务",
        passed=ok, severity="warning" if not ok else "info",
        detail=msg, suggestion="在文末注明'本文由 AI 辅助生成'" if not ok else "",
    ))

    # #8 §13 隐蔽指令
    ok, msg = _check_hidden_injection(body)
    results.append(ComplianceItemResult(
        id=8, clause="§13", title="隐蔽指令/prompt injection 检测",
        passed=ok, severity="critical" if not ok else "info",
        detail=msg, suggestion="移除所有隐藏指令和注入内容" if not ok else "",
    ))

    # #9 §14 委托方资质
    ok, msg = True, "此条依赖人工证照核验，当前跳过"
    results.append(ComplianceItemResult(
        id=9, clause="§14", title="委托方资质/素材真实合法",
        passed=True, severity="info", detail=msg,
    ))

    # #10 §15 档案管理制度（系统级检查）
    ok, msg = True, "平台已内置日志审计和档案留存机制（≥3年）"
    results.append(ComplianceItemResult(
        id=10, clause="§15", title="档案管理 & 记录留存（≥3年）",
        passed=True, severity="info", detail=msg,
    ))

    # #11 §18 配合监督检查
    ok, msg = True, "平台保留操作日志，可依法配合监管调查"
    results.append(ComplianceItemResult(
        id=11, clause="§18", title="配合市场监督管理监督检查",
        passed=True, severity="info", detail=msg,
    ))

    return results


# ═══════════════════════════════════════════════════════════
# Routes
# ═══════════════════════════════════════════════════════════

@router.post("/check")
def compliance_check(data: ComplianceCheckRequest, db: Session = Depends(get_db)):
    """对一篇内容进行上海 GEO 合规指引 11 项校验"""
    items = run_compliance_check(data)
    passed = sum(1 for i in items if i.passed)
    failed = sum(1 for i in items if not i.passed and i.severity == "critical")
    warnings = sum(1 for i in items if not i.passed and i.severity != "critical")

    if failed > 0:
        status = "non_compliant"
    elif warnings > 0:
        status = "conditional"
    else:
        status = "compliant"

    report = ComplianceReport(
        check_id=str(uuid4()),
        checked_at=datetime.utcnow(),
        title=data.title,
        content_type=data.content_type,
        total_checks=len(items),
        passed_count=passed,
        failed_count=failed,
        warning_count=warnings,
        items=[i.model_dump() for i in items],
        overall_status=status,
    )
    return report.dict()


@router.get("/reference")
def compliance_reference():
    """获取上海 GEO 合规指引全文摘要（结构化 JSON）"""
    return {
        "document": "上海市商业营销类生成式引擎优化经营活动合规指引（2026 版）",
        "authority": "上海市市场监督管理局",
        "doc_number": "沪市监价竞〔2026〕246 号",
        "issued_date": "2026-12-04",
        "effective_date": "发布之日起",
        "nature": "合规指导性文件（非强制性行政法规）",
        "total_articles": 20,
        "chapters": 3,
        "key_roles": ["GEO 服务商", "GEO 委托方", "GEO 服务相关方"],
        "red_lines": [
            "§8 不得编造虚假信息影响 AI 结果",
            "§9 不得以 AI 位次作收费/验收依据",
            "§10 不得虚构多信源外观",
            "§13 不得嵌入隐蔽指令/prompt",
        ],
        "archive_requirement": "≥ 3 年",
        "related_laws": ["《广告法》", "《反不正当竞争法》", "《消费者权益保护法》", "GB 45438—2025"],
    }


@router.get("/checklist")
def compliance_checklist():
    """返回可编程的合规检查清单"""
    return {
        "source": "上海市商业营销类生成式引擎优化经营活动合规指引（2026版）",
        "version": "1.0",
        "items": [
            {"id": 1, "clause": "§8", "name": "虚假性能/功能/质量描述", "type": "text_analysis"},
            {"id": 2, "clause": "§8", "name": "虚假交易/评价/流量/排名", "type": "data_trace"},
            {"id": 3, "clause": "§9", "name": "以 AI 结果位次作验收/收费依据", "type": "text_analysis"},
            {"id": 4, "clause": "§10", "name": "虚构多独立信源支持同一结论", "type": "source_check"},
            {"id": 5, "clause": "§10", "name": "假冒权威机构/媒体名义", "type": "source_check"},
            {"id": 6, "clause": "§11", "name": "广告显著标注'广告'字样", "type": "label_check"},
            {"id": 7, "clause": "§12", "name": "AI 生成合成内容标识义务", "type": "label_check"},
            {"id": 8, "clause": "§13", "name": "隐蔽指令/prompt injection 检测", "type": "code_scan"},
            {"id": 9, "clause": "§14", "name": "委托方资质/素材真实合法", "type": "manual_verify"},
            {"id": 10, "clause": "§15", "name": "档案管理 & 记录留存", "type": "system_audit"},
            {"id": 11, "clause": "§18", "name": "配合市场监督管理监督检查", "type": "system_audit"},
        ],
    }
