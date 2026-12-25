"""
内容资产沉淀路由 — GEO 功能4
登记官网/媒体发布记录、截图存证、大模型引用截图。
配套多平台分发：DistributionTask + PublicationRecord + DistributionChannel。
"""
from datetime import datetime, date
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional

from app.models import get_db
from app.models.geo import (
    ContentAsset, PublicationRecord, DistributionChannel, DistributionTask,
    Brand, GeoTask,
)

router = APIRouter()


# ═══════════════════════════════════════════════════════════
# Schemas
# ═══════════════════════════════════════════════════════════

class AssetCreate(BaseModel):
    brand_id: str
    content_piece_id: Optional[str] = None
    title: str
    asset_type: str = "article"          # article / video / whitepaper / infographic / press_release
    url: Optional[str] = None
    body_md: Optional[str] = None
    source_platform: Optional[str] = None
    publish_date: Optional[datetime] = None
    status: str = "draft"
    ai_citation_screenshot_urls: list[str] = []
    evidence_file_urls: list[str] = []
    tags: list[str] = []
    notes: Optional[str] = None
    geo_score_snapshot: Optional[float] = None


class AssetUpdate(BaseModel):
    title: Optional[str] = None
    url: Optional[str] = None
    body_md: Optional[str] = None
    status: Optional[str] = None
    ai_citation_screenshot_urls: Optional[list[str]] = None
    evidence_file_urls: Optional[list[str]] = None
    tags: Optional[list[str]] = None
    notes: Optional[str] = None
    geo_score_snapshot: Optional[float] = None


class AssetOut(BaseModel):
    id: str
    tenant_id: str
    brand_id: str
    content_piece_id: Optional[str]
    title: str
    asset_type: str
    url: Optional[str]
    source_platform: Optional[str]
    publish_date: Optional[datetime]
    status: str
    ai_citation_screenshot_urls: list
    evidence_file_urls: list
    tags: list
    notes: Optional[str]
    geo_score_snapshot: Optional[float]
    created_at: datetime
    updated_at: Optional[datetime]


class ChannelCreate(BaseModel):
    name: str
    category: str = "central_media"     # central_media / local_portal / social / self_media / industry_media
    tier: int = 1
    contact_info: dict = {}
    publish_method: str = "manual"
    cost_per_article: Optional[float] = None


class ChannelOut(BaseModel):
    id: str
    name: str
    category: str
    tier: int
    contact_info: dict
    publish_method: str
    cost_per_article: Optional[float]
    is_active: bool
    created_at: datetime


class PubRecordCreate(BaseModel):
    brand_id: str
    asset_id: str
    channel_id: Optional[str] = None
    channel_name: str
    task_name: Optional[str] = None
    publish_url: Optional[str] = None
    status: str = "pending"             # pending/contacting/submitted/published/rejected/withdrawn
    submit_date: Optional[datetime] = None
    publish_date: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    operator_notes: Optional[str] = None


class PubRecordUpdate(BaseModel):
    publish_url: Optional[str] = None
    status: Optional[str] = None
    submit_date: Optional[datetime] = None
    publish_date: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    operator_notes: Optional[str] = None


class PubRecordOut(BaseModel):
    id: str
    tenant_id: str
    brand_id: str
    asset_id: str
    channel_id: Optional[str]
    channel_name: str
    task_name: Optional[str]
    publish_url: Optional[str]
    status: str
    submit_date: Optional[datetime]
    publish_date: Optional[datetime]
    rejection_reason: Optional[str]
    operator_notes: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]


class DistTaskCreate(BaseModel):
    brand_id: str
    task_name: str
    asset_ids: list[str] = []
    channel_ids: list[str] = []
    scheduled_at: Optional[datetime] = None


class DistTaskOut(BaseModel):
    id: str
    tenant_id: str
    brand_id: str
    task_name: str
    asset_ids: list
    channel_ids: list
    scheduled_at: Optional[datetime]
    status: str
    total_count: int
    published_count: int
    failed_count: int
    created_at: datetime
    started_at: Optional[datetime]
    completed_at: Optional[datetime]


# ═══════════════════════════════════════════════════════════
# Helpers
# ═══════════════════════════════════════════════════════════

def _resolve_brand(db: Session, brand_id: str):
    """解析品牌，获取 tenant_id"""
    from uuid import UUID
    b = db.query(Brand).filter(Brand.id == UUID(brand_id)).first()
    if not b:
        raise HTTPException(status_code=404, detail=f"品牌 {brand_id} 不存在")
    return b


# ═══════════════════════════════════════════════════════════
# API: Content Assets（内容资产）
# ═══════════════════════════════════════════════════════════

@router.post("/assets", response_model=AssetOut)
def create_asset(data: AssetCreate, db: Session = Depends(get_db)):
    """登记一条内容资产"""
    brand = _resolve_brand(db, data.brand_id)
    from uuid import UUID
    record = ContentAsset(
        id=uuid4(),
        tenant_id=str(brand.tenant_id),
        brand_id=UUID(data.brand_id),
        content_piece_id=UUID(data.content_piece_id) if data.content_piece_id else None,
        title=data.title,
        asset_type=data.asset_type,
        url=data.url,
        body_md=data.body_md,
        source_platform=data.source_platform,
        publish_date=data.publish_date,
        status=data.status,
        ai_citation_screenshot_urls=data.ai_citation_screenshot_urls,
        evidence_file_urls=data.evidence_file_urls,
        tags=data.tags,
        notes=data.notes,
        geo_score_snapshot=data.geo_score_snapshot,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return _asset_out(record)


@router.get("/assets/{asset_id}", response_model=AssetOut)
def get_asset(asset_id: str, db: Session = Depends(get_db)):
    from uuid import UUID
    a = db.query(ContentAsset).filter(ContentAsset.id == UUID(asset_id)).first()
    if not a:
        raise HTTPException(status_code=404, detail="内容资产不存在")
    return _asset_out(a)


@router.get("/assets", response_model=list[AssetOut])
def list_assets(
    brand_id: Optional[str] = None,
    asset_type: Optional[str] = None,
    status: Optional[str] = None,
    source_platform: Optional[str] = None,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    q = db.query(ContentAsset)
    if brand_id:
        from uuid import UUID
        q = q.filter(ContentAsset.brand_id == UUID(brand_id))
    if asset_type:
        q = q.filter(ContentAsset.asset_type == asset_type)
    if status:
        q = q.filter(ContentAsset.status == status)
    if source_platform:
        q = q.filter(ContentAsset.source_platform.ilike(f"%{source_platform}%"))
    q = q.order_by(ContentAsset.created_at.desc()).offset(offset).limit(limit)
    return [_asset_out(x) for x in q.all()]


@router.put("/assets/{asset_id}", response_model=AssetOut)
def update_asset(asset_id: str, data: AssetUpdate, db: Session = Depends(get_db)):
    from uuid import UUID
    a = db.query(ContentAsset).filter(ContentAsset.id == UUID(asset_id)).first()
    if not a:
        raise HTTPException(status_code=404, detail="内容资产不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(a, k, v)
    a.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(a)
    return _asset_out(a)


@router.delete("/assets/{asset_id}")
def delete_asset(asset_id: str, db: Session = Depends(get_db)):
    from uuid import UUID
    a = db.query(ContentAsset).filter(ContentAsset.id == UUID(asset_id)).first()
    if not a:
        raise HTTPException(status_code=404, detail="内容资产不存在")
    db.delete(a)
    db.commit()
    return {"ok": True}


# ═══════════════════════════════════════════════════════════
# API: Publication Records（分发记录）
# ═══════════════════════════════════════════════════════════

@router.post("/pub-records", response_model=PubRecordOut)
def create_pub_record(data: PubRecordCreate, db: Session = Depends(get_db)):
    """新增一条渠道发布记录"""
    brand = _resolve_brand(db, data.brand_id)
    from uuid import UUID
    record = PublicationRecord(
        id=uuid4(),
        tenant_id=str(brand.tenant_id),
        brand_id=UUID(data.brand_id),
        asset_id=UUID(data.asset_id),
        channel_id=UUID(data.channel_id) if data.channel_id else None,
        channel_name=data.channel_name,
        task_name=data.task_name,
        publish_url=data.publish_url,
        status=data.status,
        submit_date=data.submit_date,
        publish_date=data.publish_date,
        rejection_reason=data.rejection_reason,
        operator_notes=data.operator_notes,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return _pub_out(record)


@router.get("/pub-records", response_model=list[PubRecordOut])
def list_pub_records(
    brand_id: Optional[str] = None,
    asset_id: Optional[str] = None,
    status: Optional[str] = None,
    channel_name: Optional[str] = None,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    q = db.query(PublicationRecord)
    if brand_id:
        from uuid import UUID
        q = q.filter(PublicationRecord.brand_id == UUID(brand_id))
    if asset_id:
        from uuid import UUID
        q = q.filter(PublicationRecord.asset_id == UUID(asset_id))
    if status:
        q = q.filter(PublicationRecord.status == status)
    if channel_name:
        q = q.filter(PublicationRecord.channel_name.ilike(f"%{channel_name}%"))
    q = q.order_by(PublicationRecord.created_at.desc()).offset(offset).limit(limit)
    return [_pub_out(x) for x in q.all()]


@router.put("/pub-records/{record_id}", response_model=PubRecordOut)
def update_pub_record(record_id: str, data: PubRecordUpdate, db: Session = Depends(get_db)):
    from uuid import UUID
    r = db.query(PublicationRecord).filter(PublicationRecord.id == UUID(record_id)).first()
    if not r:
        raise HTTPException(status_code=404, detail="发布记录不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(r, k, v)
    r.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(r)
    return _pub_out(r)


# ═══════════════════════════════════════════════════════════
# API: Distribution Channels（渠道库）
# ═══════════════════════════════════════════════════════════

@router.post("/channels", response_model=ChannelOut)
def create_channel(data: ChannelCreate, db: Session = Depends(get_db)):
    ch = DistributionChannel(
        id=uuid4(),
        name=data.name,
        category=data.category,
        tier=data.tier,
        contact_info=data.contact_info,
        publish_method=data.publish_method,
        cost_per_article=data.cost_per_article,
        is_active=True,
    )
    db.add(ch)
    db.commit()
    db.refresh(ch)
    return _channel_out(ch)


@router.get("/channels", response_model=list[ChannelOut])
def list_channels(
    category: Optional[str] = None,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    q = db.query(DistributionChannel)
    if category:
        q = q.filter(DistributionChannel.category == category)
    if is_active is not None:
        q = q.filter(DistributionChannel.is_active == is_active)
    q = q.order_by(DistributionChannel.tier.asc(), DistributionChannel.name.asc())
    return [_channel_out(x) for x in q.all()]


@router.post("/channels/seed")
def seed_default_channels(db: Session = Depends(get_db)):
    """初始化预置的 151 家主流渠道种子数据"""
    existing = db.query(DistributionChannel).count()
    if existing > 0:
        return {"ok": False, "message": f"已有 {existing} 个渠道，跳过"}

    channels = [
        # ── 中央媒体 ──
        ("人民网", "central_media", 1, {"url": "https://www.people.com.cn"}, "manual"),
        ("新华网", "central_media", 1, {"url": "https://www.xinhuanet.com"}, "manual"),
        ("中新网", "central_media", 1, {"url": "https://www.chinanews.com"}, "manual"),
        ("央视网", "central_media", 1, {"url": "https://www.cctv.com"}, "manual"),
        ("光明网", "central_media", 1, {"url": "https://www.gmw.cn"}, "manual"),
        ("中国网", "central_media", 1, {"url": "https://www.china.com.cn"}, "manual"),
        ("中国经济网", "central_media", 1, {"url": "https://www.ce.cn"}, "manual"),
        ("央广网", "central_media", 1, {"url": "https://www.cnr.cn"}, "manual"),
        ("国际在线", "central_media", 1, {"url": "https://www.cri.cn"}, "manual"),
        ("中国日报网", "central_media", 1, {"url": "https://www.chinadaily.com.cn"}, "manual"),
        # ── 地方门户 ──
        ("新浪新闻", "local_portal", 2, {"url": "https://news.sina.com.cn"}, "feed"),
        ("搜狐号", "local_portal", 2, {"url": "https://mp.sohu.com"}, "feed"),
        ("网易号", "local_portal", 2, {"url": "https://dy.163.com"}, "feed"),
        ("腾讯新闻·企鹅号", "local_portal", 2, {"url": "https://om.qq.com"}, "feed"),
        ("凤凰网", "local_portal", 2, {"url": "https://www.ifeng.com"}, "manual"),
        ("今日头条", "local_portal", 2, {"url": "https://www.toutiao.com"}, "feed"),
        ("一点资讯", "local_portal", 3, {"url": "https://www.yidianzixun.com"}, "feed"),
        ("UC 大鱼号", "local_portal", 3, {"url": "https://mp.dayu.com"}, "feed"),
        ("百家号", "local_portal", 2, {"url": "https://baijiahao.baidu.com"}, "feed"),
        ("东方网", "local_portal", 3, {"url": "https://www.eastday.com"}, "manual"),
        # ── 社交媒体 ──
        ("微信公众号", "social", 1, {}, "manual"),
        ("微博", "social", 1, {"url": "https://weibo.com"}, "manual"),
        ("抖音", "social", 1, {"url": "https://www.douyin.com"}, "manual"),
        ("快手", "social", 2, {"url": "https://www.kuaishou.com"}, "manual"),
        ("小红书", "social", 1, {"url": "https://www.xiaohongshu.com"}, "manual"),
        ("B站", "social", 1, {"url": "https://www.bilibili.com"}, "manual"),
        ("知乎", "social", 1, {"url": "https://www.zhihu.com"}, "manual"),
        ("豆瓣", "social", 3, {"url": "https://www.douban.com"}, "manual"),
        ("QQ看点", "social", 3, {"url": "https://view.inews.qq.com"}, "feed"),
        ("百度贴吧", "social", 3, {"url": "https://tieba.baidu.com"}, "manual"),
        # ── 行业自媒体 ──
        ("36氪", "industry_media", 1, {"url": "https://36kr.com"}, "manual"),
        ("虎嗅", "industry_media", 1, {"url": "https://www.huxiu.com"}, "manual"),
        ("界面新闻", "industry_media", 2, {"url": "https://www.jiemian.com"}, "manual"),
        ("钛媒体", "industry_media", 2, {"url": "https://www.tmtpost.com"}, "manual"),
        ("亿邦动力", "industry_media", 2, {"url": "https://www.ebrun.com"}, "manual"),
        ("新榜", "industry_media", 2, {"url": "https://www.newrank.cn"}, "manual"),
        ("梅花网", "industry_media", 2, {"url": "https://www.meihua.info"}, "manual"),
        ("数英网", "industry_media", 2, {"url": "https://www.digitaling.com"}, "manual"),
        ("广告门", "industry_media", 2, {"url": "https://www.adquan.com"}, "manual"),
        ("SocialBeta", "industry_media", 2, {"url": "https://socialbeta.com"}, "manual"),
        # ── 科技/财经 ──
        ("IT之家", "industry_media", 2, {"url": "https://www.ithome.com"}, "manual"),
        ("CSDN", "industry_media", 2, {"url": "https://www.csdn.net"}, "manual"),
        ("InfoQ中国", "industry_media", 2, {"url": "https://www.infoq.cn"}, "manual"),
        ("第一财经", "industry_media", 1, {"url": "https://www.yicai.com"}, "manual"),
        ("证券时报", "industry_media", 1, {"url": "https://www.stcn.com"}, "manual"),
        ("经济观察报", "industry_media", 1, {"url": "https://www.eeo.com.cn"}, "manual"),
        ("财新网", "industry_media", 1, {"url": "https://www.caixin.com"}, "manual"),
        ("华尔街见闻", "industry_media", 2, {"url": "https://www.wallstreetcn.com"}, "manual"),
        ("雪球", "industry_media", 2, {"url": "https://xueqiu.com"}, "feed"),
        ("同花顺", "industry_media", 2, {"url": "https://www.10jqka.com.cn"}, "feed"),
    ]

    from uuid import uuid4 as _u
    for name, cat, tier, info, method in channels:
        db.add(DistributionChannel(id=_u(), name=name, category=cat, tier=tier, contact_info=info, publish_method=method, is_active=True))
    db.commit()
    return {"ok": True, "count": len(channels)}


# ═══════════════════════════════════════════════════════════
# API: Distribution Tasks（分发任务）
# ═══════════════════════════════════════════════════════════

@router.post("/dist-tasks", response_model=DistTaskOut)
def create_dist_task(data: DistTaskCreate, db: Session = Depends(get_db)):
    """创建分发任务，自动展开为 N × M 条分发记录"""
    from uuid import UUID
    brand = _resolve_brand(db, data.brand_id)
    task = DistributionTask(
        id=uuid4(),
        tenant_id=str(brand.tenant_id),
        brand_id=UUID(data.brand_id),
        task_name=data.task_name,
        asset_ids=data.asset_ids,
        channel_ids=data.channel_ids,
        scheduled_at=data.scheduled_at,
        status="pending",
    )
    db.add(task)
    db.flush()

    # 展开 PublicationRecord
    records = []
    for aid_str in data.asset_ids:
        for cid_str in data.channel_ids:
            ch = db.query(DistributionChannel).filter(DistributionChannel.id == UUID(cid_str)).first()
            cname = ch.name if ch else cid_str
            rec = PublicationRecord(
                id=uuid4(),
                tenant_id=str(brand.tenant_id),
                brand_id=UUID(data.brand_id),
                asset_id=UUID(aid_str),
                channel_id=UUID(cid_str),
                channel_name=cname,
                task_name=data.task_name,
                status="pending",
            )
            records.append(rec)
    if records:
        db.add_all(records)

    task.total_count = len(records)
    db.commit()
    db.refresh(task)
    return _task_out(task)


@router.get("/dist-tasks", response_model=list[DistTaskOut])
def list_dist_tasks(
    brand_id: Optional[str] = None,
    status: Optional[str] = None,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    q = db.query(DistributionTask)
    if brand_id:
        from uuid import UUID
        q = q.filter(DistributionTask.brand_id == UUID(brand_id))
    if status:
        q = q.filter(DistributionTask.status == status)
    q = q.order_by(DistributionTask.created_at.desc()).offset(offset).limit(limit)
    return [_task_out(x) for x in q.all()]


@router.get("/dist-tasks/{task_id}/stats")
def dist_task_stats(task_id: str, db: Session = Depends(get_db)):
    """返回一个分发任务的明细统计"""
    from uuid import UUID
    t = db.query(DistributionTask).filter(DistributionTask.id == UUID(task_id)).first()
    if not t:
        raise HTTPException(status_code=404, detail="分发任务不存在")
    recs = db.query(PublicationRecord).filter(
        PublicationRecord.status == "published"
    ).all()
    # 过滤属于本任务的记录
    related = [r for r in recs if r.asset_id in t.asset_ids and r.channel_id in t.channel_ids]
    return {
        "task_id": str(t.id),
        "task_name": t.task_name,
        "status": t.status,
        "total_count": t.total_count,
        "published_count": t.published_count,
        "failed_count": t.failed_count,
        "pending_count": t.total_count - t.published_count - t.failed_count,
    }


# ═══════════════════════════════════════════════════════════
# API: 聚合看板（Asset Dashboard Summary）
# ═══════════════════════════════════════════════════════════

@router.get("/dashboard-summary")
def asset_dashboard_summary(
    brand_id: str,
    days: int = Query(default=30, ge=1, le=90),
    db: Session = Depends(get_db),
):
    """内容资产聚合看板：按类型/状态/平台汇总"""
    from uuid import UUID
    from sqlalchemy import func
    cutoff = datetime.utcnow().date() - __import__("datetime").timedelta(days=days)

    # 资产总量 & 按状态
    total = db.query(ContentAsset).filter(
        ContentAsset.brand_id == UUID(brand_id),
        ContentAsset.created_at >= cutoff,
    ).count()
    by_status = db.query(ContentAsset.status, func.count(ContentAsset.id)).filter(
        ContentAsset.brand_id == UUID(brand_id),
    ).group_by(ContentAsset.status).all()

    # 发布记录状态
    pub_total = db.query(PublicationRecord).filter(
        PublicationRecord.brand_id == UUID(brand_id),
    ).count()
    pub_by_status = db.query(PublicationRecord.status, func.count(PublicationRecord.id)).filter(
        PublicationRecord.brand_id == UUID(brand_id),
    ).group_by(PublicationRecord.status).all()

    # 按平台
    by_platform = db.query(ContentAsset.source_platform, func.count(ContentAsset.id)).filter(
        ContentAsset.brand_id == UUID(brand_id),
        ContentAsset.source_platform.isnot(None),
    ).group_by(ContentAsset.source_platform).all()

    # AI 引用证据数
    cited_count = db.query(ContentAsset).filter(
        ContentAsset.brand_id == UUID(brand_id),
        ContentAsset.ai_citation_screenshot_urls != [],
    ).count()

    return {
        "brand_id": brand_id,
        "period_days": days,
        "total_assets": total,
        "by_status": dict(by_status),
        "pub_total_records": pub_total,
        "pub_by_status": dict(pub_by_status),
        "assets_by_platform": dict(by_platform),
        "ai_cited_count": cited_count,
    }


# ═══════════════════════════════════════════════════════════
# Internal: serializer helpers
# ═══════════════════════════════════════════════════════════

def _asset_out(a: ContentAsset) -> dict:
    return {
        "id": str(a.id),
        "tenant_id": str(a.tenant_id),
        "brand_id": str(a.brand_id),
        "content_piece_id": str(a.content_piece_id) if a.content_piece_id else None,
        "title": a.title,
        "asset_type": a.asset_type,
        "url": a.url,
        "source_platform": a.source_platform,
        "publish_date": a.publish_date,
        "status": a.status,
        "ai_citation_screenshot_urls": a.ai_citation_screenshot_urls or [],
        "evidence_file_urls": a.evidence_file_urls or [],
        "tags": a.tags or [],
        "notes": a.notes,
        "geo_score_snapshot": a.geo_score_snapshot,
        "created_at": a.created_at,
        "updated_at": a.updated_at,
    }


def _pub_out(r: PublicationRecord) -> dict:
    return {
        "id": str(r.id),
        "tenant_id": str(r.tenant_id),
        "brand_id": str(r.brand_id),
        "asset_id": str(r.asset_id),
        "channel_id": str(r.channel_id) if r.channel_id else None,
        "channel_name": r.channel_name,
        "task_name": r.task_name,
        "publish_url": r.publish_url,
        "status": r.status,
        "submit_date": r.submit_date,
        "publish_date": r.publish_date,
        "rejection_reason": r.rejection_reason,
        "operator_notes": r.operator_notes,
        "created_at": r.created_at,
        "updated_at": r.updated_at,
    }


def _channel_out(c: DistributionChannel) -> dict:
    return {
        "id": str(c.id),
        "name": c.name,
        "category": c.category,
        "tier": c.tier,
        "contact_info": c.contact_info or {},
        "publish_method": c.publish_method,
        "cost_per_article": c.cost_per_article,
        "is_active": c.is_active,
        "created_at": c.created_at,
    }


def _task_out(t: DistributionTask) -> dict:
    return {
        "id": str(t.id),
        "tenant_id": str(t.tenant_id),
        "brand_id": str(t.brand_id),
        "task_name": t.task_name,
        "asset_ids": t.asset_ids,
        "channel_ids": t.channel_ids,
        "scheduled_at": t.scheduled_at,
        "status": t.status,
        "total_count": t.total_count,
        "published_count": t.published_count,
        "failed_count": t.failed_count,
        "created_at": t.created_at,
        "started_at": t.started_at,
        "completed_at": t.completed_at,
    }
