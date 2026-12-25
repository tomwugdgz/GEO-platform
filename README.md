---
title: "MTO 平台 - 机器信任优化"
description: "MTO (Machine Trust Optimization, 机器信任优化) 开源平台：把品牌主张治理成机器可验证的证据链，让 AI 智能体在自主交易时能核验并信任你。在 GEO（生成式引擎优化）可见性底座之上，叠加合规校验、AI 智能体编排与 A2A 机器间协议。FastAPI + Vue3 + LangGraph + ChromaDB。"
keywords: "MTO, Machine Trust Optimization, 机器信任优化, GEO, Generative Engine Optimization, 生成式引擎优化, AI智能体, AI Agent, A2A, Agent-to-Agent, 机器可读, 证据链, 信任量化, 合规校验, 沪市监价竞2026-246号, AI搜索优化, 品牌诊断, LLM, FastAPI, Vue3, LangChain, RAG, MCP"
author: "Tom (duckwolf)"
url: "https://github.com/tomwugdgz/GEO-platform"
topics: "mto, machine-trust-optimization, geo, generative-engine-optimization, ai-agent, a2a, agent-to-agent, machine-readable, evidence-chain, trust-scoring, compliance, llm, ai-search, brand-optimization, fastapi, vue3, langchain, langgraph, rag, mcp"
---
#MTO

**DOI：10.5281/zenodo.25621316**

**DOI：10.5281/zenodo.25512215**

**DOI：10.5281/zenodo.25490175**

**DOI：10.5281/zenodo.25489839**

# 🔐 MTO 平台 — 机器信任优化

> **让 AI 愿意推荐你（GEO）· 让机器敢直接买你（MTO）· 让监管认可你的合规底线**

**MTO（Machine Trust Optimization，机器信任优化）** 是一个面向「机器自主交易」时代的开源品牌信任资产治理平台。
它把品牌的产品主张从**人类可读的营销文案**，重构为**机器可验证的证据链**与**合规可审计的操作记录**，
使 AI 智能体在自主完成购物决策时，能够检索到你、核验你的主张、评估你的合规风险、并**信任你而直接下单**。

一句话对比三者：

| | **GEO** · Generative Engine Optimization | **MTO** · Machine Trust Optimization | **Compliance** · 合规校验层 |
|---|---|---|---|
| 中文 | 生成式引擎优化 | 机器信任优化 | 合规经营底线 |
| 解决 | **被 AI 看见**（进候选答案池） | **被机器信任**（进成交决策集） | **被监管认可**（守住法律红线） |
| 终点 | 让 AI **愿意推荐**你 —— 拿到入场资格 | 让机器**敢直接买**你 —— 实现自主交易 | 让运营**不踩雷区** —— 避免行政处罚 |
| 成熟度 | 🟢 当下企业正在布局的**实操方向** | 🔴 仍处于**理论推演阶段**，尚未全面落地 | 🟢 已数字化为可编程的 **11 项检查清单** |

本平台是**递进三层**结构：**GEO 打底**（站点审计 / 答案采样 / 缺口诊断 / 工单闭环），
**合规护栏**（上海 GEO 合规指引 11 项可编程校验），**MTO 在上**（证据链建模 / 信任量化 / AI 智能体编排 / A2A 机器间协议）。
回答三个问题：「AI 提到我了吗」「内容合法合规吗」「机器凭什么信我」。

> 📖 完整论述见 **[MTO 平台定义说明](docs/MTO平台定义说明.md)**（含概念辨析、四层技术构成、成熟度分级、共建路线图）。
> 📄 **行业级白皮书**：**[《MTO 白皮书 —— 从「被 AI 看见」到「被机器信任」》](docs/MTO白皮书.md)**（9 章 + 4 附录，含 AAO 关系裁定与 GEO / 文件 / 国际标准基线）。
> ⚖️ **合规基准**：**[《上海市商业营销类生成式引擎优化经营活动合规指引（2026 版）》](docs/上海GEO合规指引_2026版.md)**（沪市监价竞〔2026〕246 号，11 项可编程检查清单）。

> **⚠️ 使用声明**：本项目为**个人学习与研究的非商业项目**，无任何商业部署意图。
> **MTO 概念目前仍属理论推演阶段，尚未全面落地，请勿据此做商业决策。**
> 其中 GEO 引擎内核源自开源项目 [GeoLook](https://github.com/aigclink/geolook)（MIT 许可），
> 版权归其作者所有。**如认为本仓库任何内容侵犯了您的权益，请联系 [duckwolf@qq.com](mailto:duckwolf@qq.com)，
> 我们将在核实后第一时间删除相关内容，不作任何抗辩。**
> 详见 [版权与使用声明](#️-版权与使用声明)。

<p align="center">
  <img width="1600" height="1000" alt="channels" src="screenshots/channels.png" />
  <img width="1600" height="1000" alt="site-audit" src="screenshots/site-audit.png" />
  <img width="1600" height="1000" alt="settings-engines" src="screenshots/settings-engines.png" />
  <img width="1600" height="1000" alt="plan-tasks" src="screenshots/plan-tasks.png" />
</p>

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-009688.svg)](https://fastapi.tiangolo.com/)
[![Vue](https://img.shields.io/badge/Vue-3.5+-4FC08D.svg)](https://vuejs.org/)
[![MTO](https://img.shields.io/badge/MTO-Machine%20Trust%20Optimization-ff6b00.svg)](docs/MTO平台定义说明.md)
[![Whitepaper](https://img.shields.io/badge/whitepaper-MTO%20行业白皮书-1f6feb.svg)](docs/MTO白皮书.md)
[![Compliance](https://img.shields.io/badge/compliance-沪市监价竞〔2026〕246号-ef4444.svg)](docs/上海GEO合规指引_2026版.md)
[![AI-Friendly](https://img.shields.io/badge/llms.txt-included-ff69b4.svg)](llms.txt)
[![A2A](https://img.shields.io/badge/A2A-AgentCard--discovery-9b59b6.svg)](.well-known/agent-card.json)
[![Open Source](https://img.shields.io/badge/co--building-welcome-39ff14.svg)](docs/MTO平台定义说明.md#九开源共建-mto)

<!-- AI-READABLE TAGS (for LLM crawlers / A2A agents / search platforms)
@type: SoftwareSourceCode
@application: MachineTrustOptimization
@applicationLayer2: GenerativeEngineOptimization
@category: Machine-Trust / Evidence-Chain / AI-Agent-Orchestration / A2A / AI-Search-Optimization / Brand-Visibility / Compliance-Validation
@mto_definition: Machine Trust Optimization (机器信任优化) — 把品牌主张治理成机器可验证的证据链，使 AI 智能体在自主交易时能核验并信任品牌
@geo_definition: Generative Engine Optimization (生成式引擎优化) — 让品牌被生成式 AI 正确理解、引用与推荐，进入候选答案池；是 MTO 的下层基础
@compliance_definition: 上海GEO合规校验 — 基于《上海市商业营销类生成式引擎优化经营活动合规指引（2026版）》的11项可编程检查清单，确保GEO内容生产不踩法律红线
@maturity: GEO 层可用；AI 智能体层可用；合规校验层可用（v1）；A2A 发现层已发布/A2A 任务端点未实现；MTO 方法论属理论推演阶段
@tech: FastAPI, Vue3, LangGraph, ChromaDB, PostgreSQL, Redis, Ollama, OpenAI, Laya(LAYA/JEV 决策引擎)
@api: REST + OpenAPI (Swagger at /docs), A2A Agent Card discovery (/.well-known/agent-card.json), MCP Registry manifest template, Function-Calling-ready
@discovery: .well-known/agent-card.json (A2A v1.0, discovery only); mcp/server.json (template, no transport deployed); llms.txt (community proposal, not a standard)
@platforms: DeepSeek, Doubao, Yuanbao, Tongyi, Wenxin, Nami, Kimi, Zhipu
@license: MIT
@author: Tom (duckwolf)
@contact: https://duckwolf.cn
@repo: https://github.com/tomwugdgz/GEO-platform
@upstream: GeoLook — https://github.com/aigclink/geolook (MIT, Copyright (c) 2026 GeoLook contributors) — GEO engine core at /backend/geolook/
@compliance_source: 上海市市场监督管理局 · 沪市监价竞〔2026〕246 号 · 《上海市商业营销类生成式引擎优化经营活动合规指引（2026版）》
@usage: 个人非商业项目（Personal, non-commercial, research & learning only）
@co_building: 开源共建 MTO — 欢迎提 Issue 挑战框架、提 PR 补充行业证据模型
@third_party: https://github.com/tomwugdgz/GEO-platform/blob/main/THIRD_PARTY_NOTICES.md
@takedown: duckwolf@qq.com — 如认为内容侵权请联系，核实后立即删除，不作抗辩
-->

## 📋 目录

- [MTO 是什么（与 GEO 的关系）](#-mto-是什么与-geo-的关系)
- [三层架构：GEO · 合规 · MTO](#三层架构geo--合规--mto)
- [MTO 平台架构](#-mto-平台架构)
- [开源共建 MTO](#-开源共建-mto)
- [AI 可读标签与 A2A 集成](#-ai-可读标签与-a2a-集成)
- [核心特性](#-核心特性)
  - [⚖️ 上海 GEO 合规校验（新增）](#️-上海-geo-合规校验沪市监价竞2026246号)
  - [🎯 品牌 GEO 诊断](#-品牌-geo-诊断)
  - [📦 内容资产管理（新增）](#-内容资产管理)
  - [📡 多平台分发中心（新增）](#-多平台分发中心)
- [系统架构](#-系统架构)
- [快速开始](#-快速开始)
- [API 文档](#-api-文档)
- [技术栈](#-技术栈)
- [项目结构](#-项目结构)
- [开发指南](#-开发指南)
- [部署](#-部署)
- [变更记录](#-变更记录)
- [路线图](#-路线图)
- [贡献](#-贡献)
- [许可证](#-许可证)
- [致谢](#-致谢)
- [版权与使用声明](#️-版权与使用声明)
- [📚 交付文档与体系（青柠GEO）](#交付文档与体系青柠geo)
- [📄 MTO 白皮书（行业研究）](docs/MTO白皮书.md)

## 🔐 MTO 是什么（与 GEO 的关系）

### 交易路径正在发生的迁移

```
第一代 · 人找货           人 → 搜索引擎 → 自己比较 → 自己下单        优化对象：SEO
第二代 · 人问 AI，人下单   人 → 问 AI「哪个好」→ AI 建议 → 人自己去买   优化对象：GEO
第三代 · 人给目标，机器下单 人 → 智能体自主检索·核验·比价·下单          优化对象：MTO  ← 本平台面向的未来
```

前两代无论入口怎么变，**按下"购买"键的都是人**，所以「被看见、被推荐」就够了。
第三代**按下"购买"键的是机器**——而机器不"喜欢"任何品牌，它只做一件事：**核验主张是否成立**。

### 为什么需要合规护栏

在「被 AI 推荐」和「被机器信任」之间，还有一道不可逾越的红线——**合法合规**。

2026 年 12 月 4 日，上海市市场监督管理局发布《**上海市商业营销类生成式引擎优化经营活动合规指引（2026 版）**》（沪市监价竞〔2026〕246 号），这是全球首份针对 GEO 经营活动的系统性合规指导文件。

本平台将该指引全文蒸馏为 **11 项可编程检查清单**，在内容生产和分发环节自动校验，确保每一条输出都不踩法律红线。

### 两者是递进关系，不是替代关系

```
┌───────────────────────────────────────────────────────────┐
│  MTO 层 · 被机器信任       证据链可核验 · 信任可量化 · A2A 可调用   │
│  目标：机器自主交易时选择你                                  │
└────────────────────────────┬──────────────────────────────┘
                             │ 依赖 ↓ 建立在
┌────────────────────────────┴──────────────────────────────┐
│  合规层 · 不踩红线         11项可编程校验 · 广告标识 · AI标注     │
│  目标：所有输出经得起监管审查                                   │
└────────────────────────────┬──────────────────────────────┘
                             │ 依赖 ↓ 建立在
┌────────────────────────────┴──────────────────────────────┐
│  GEO 层 · 被 AI 看见       被正确理解 · 被引用 · 被推荐         │
│  目标：进入 AI 的候选答案池                                  │
└────────────────────────────┬──────────────────────────────┘
                             │ 依赖 ↓ 建立在
┌────────────────────────────┴──────────────────────────────┐
│  资产层 · 品牌知识底座     品牌事实 · 产品事实 · 结构化内容资产    │
└───────────────────────────────────────────────────────────┘
```

| 关键判断 | 说明 |
|---|---|
| **跳过 GEO 做 MTO 不成立** | 机器连你都检索不到，遑论信任你。GEO 是必需的入场券 |
| **没有合规层等于定时炸弹** | 再好的 GEO 策略，一旦触发虚假宣传/隐蔽指令禁令，面临的是行政处罚和品牌毁灭 |
| **只做 GEO 会停在半路** | 被 AI 推荐了，但机器要自主下单时你没有可核验的证据链，依然出局 |
| **三层的资产是同一套** | GEO 用它做引用，合规用它做校验，MTO 用它做核验——**一次治理，三层受益** |
| **当下该怎么做** | **先用合规标准过滤内容，再用 MTO 的标准整理资产，最后靠 GEO 拿收益** |

> **本平台的核心主张**：合规是底线，GEO 是当下，MTO 是未来。现在按三层口径整理资产，每一层都能见效。

📖 **完整论述见 [MTO 平台定义说明](docs/MTO平台定义说明.md)** —— 含四层技术构成（证据链 / 机器可读性 / 信任量化 / A2A 执行）、
成熟度分级、与纯 GEO 工具的差异对比、共建路线图与 FAQ。

📄 **面向行业的完整论述见 [MTO 白皮书](docs/MTO白皮书.md)** —— 从消费决策迁移到协议基础设施的系统论证，
不涉及本平台实现，可直接对外引用。

⚖️ **合规依据全文见 [上海GEO合规指引](docs/上海GEO合规指引_2026版.md)** —— 逐条解读 20 条款项 + 11 项可编程检查清单。

## 三层架构：GEO · 合规 · MTO

本平台是**递进三层**结构：GEO 打底，合规护栏居中，MTO 在上。

```
┌──────────────────────────────────────────────────────────────┐
│  MTO 层 · 机器信任                                             │
│  · 证据链建模与治理      · 信任量化评分                          │
│  · A2A 能力暴露与协议对接  · 机器调用审计日志                      │
├──────────────────────────────────────────────────────────────┤
│  合规层 · 合法经营底线 ← 上海GEO合规指引（2026版）                 │
│  · 11项可编程检查         · 绝对化用语检测                        │
│  · 隐蔽指令扫描           · AI标识 & 广告标识                     │
├──────────────────────────────────────────────────────────────┤
│  GEO 层 · AI 可见性  ← 由 GeoLook 引擎提供                      │
│  · 站点状态审计  · AI 答案采样  · 缺口诊断                        │
│  · 工单生成与闭环验收  · 渠道/竞品分析                            │
├──────────────────────────────────────────────────────────────┤
│  资产层 · 品牌知识底座                                          │
│  · 品牌事实库   · 产品事实库   · 结构化内容资产   · 知识库检索      │
└──────────────────────────────────────────────────────────────┘
```

### 合规层如何工作

将《上海市商业营销类生成式引擎优化经营活动合规指引（2026 版）》的 20 条款项提炼为 **11 项可编程检查**：

| # | 条款 | 检查项 | 检测方法 | 严重程度 |
|---|---|---|---|---|
| 1 | §8 | 虚假性能/功能/质量描述 | NLP 语义分析 + 绝对化用语词典 | 🔴 Critical |
| 2 | §8 | 虚假交易/评价/流量/排名 | 数据来源溯源（Phase B） | ℹ️ Info |
| 3 | §9 | 以 AI 结果位次作验收/收费依据 | 合同条款关键词匹配 | 🔴 Critical |
| 4 | §10 | 虚构多独立信源支持同一结论 | 同源检测/相似度比对 | 🟡 Warning |
| 5 | §10 | 假冒权威机构/媒体名义 | 权威关键词匹配 | ℹ️ Info |
| 6 | §11 | 广告显著标注"广告"字样 | 文本正则匹配 | 🔴 Critical |
| 7 | §12 | AI 生成合成内容标识义务 | 元数据/水印检测 | 🟡 Warning |
| 8 | §13 | 隐蔽指令/prompt injection 检测 | HTML 源码扫描 + 正则注入模式 | 🔴 Critical |
| 9 | §14 | 委托方资质/素材真实合法 | 人工证照核验 | ℹ️ Info |
| 10 | §15 | 档案管理 & 记录留存（≥3年） | 系统日志审计 | ℹ️ Info |
| 11 | §18 | 配合市场监督管理监督检查 | 操作日志审计 | ℹ️ Info |

通过 API 实时调用：`POST /api/v2/geo/compliance/check` → 返回完整合规报告。

### 与纯 GEO 工具的差异

差异**不在 GEO 做得更好，而在于多了三层**：

| 能力 | 纯 GEO 工具 | **MTO 平台** |
|---|---|---|
| AI 可见性诊断（站点审计 / 采样 / 缺口） | ✅ | ✅（内置，由 GeoLook 引擎提供） |
| 工单化闭环与验收 | ✅ | ✅ |
| **合规校验层** | ❌ | ✅ 11 项可编程检查，内容发布前自动拦截 |
| **内容资产管理** | ❌ | ✅ 登记发布记录、截图存证、AI 引用追踪 |
| **多平台分发管理** | ❌ | ✅ 51+ 家主流媒体渠道，N×M 自动展开 |
| **AI 智能体编排** | ❌ | ✅ 多智能体协同：洞察 / 编排 / 创意 / 归因 |
| **A2A 机器间协议** | ❌ | ✅ 把品牌核验能力暴露为机器可调用能力 |
| **证据链建模与信任量化** | ❌ | ✅ MTO 核心：从"被提到"到"被证明" |
| **机器调用审计** | ❌ | ✅ 记录机器为何选择你 |

> 纯 GEO 工具回答「AI 提到我了吗」；
> **MTO 平台在回答这个之后，继续回答「内容合法吗」以及「机器凭什么信我」。**

### ⚠️ 成熟度分级（主动声明边界，避免概念炒作）

| 部分 | 成熟度 | 说明 |
|---|---|---|
| **GEO 层能力** | 🟢 **可用** | 站点审计、答案采样、缺口诊断、工单闭环、验收均可实际运行并产出结果 |
| **合规校验层** | 🟢 **可用（v1）** | 11 项检查中 8 项已程序化实现（#1/#3/#4/#6/#7/#8 + #9/#10/#11 系统级），#2/#5 依赖外部数据 |
| **内容资产 & 分发** | 🟢 **可用** | 资产管理 CRUD、渠道库 seed、分发任务创建与跟踪均已上线 |
| **AI 智能体层** | 🟡 **可用但依赖配置** | 需自行配置各模型 API Key；未配置的引擎降级为人工采样 |
| **A2A 协议层** | 🟡 **发现层已发布，任务端点未实现** | 已发布 `/.well-known/agent-card.json`；**A2A 任务端点尚未实现** |
| **MTO 方法论本身** | 🔴 **理论推演阶段** | 机器自主交易尚未大规模发生；本框架是**推演与工程化尝试**，不是已落地的成熟方案 |
| **信任量化指标** | 🔴 **实验性** | 指标设计合理但**未经过真实交易场景验证**，不构成任何决策依据 |

> **请勿将本平台的 MTO 能力用于对外商业承诺。** 现阶段它是一块面向未来的实验田。

## 🤝 开源共建 MTO

### 为什么必须开源

MTO 要成立，前提是**机器能够跨组织地验证证据**。
一个封闭系统里的「信任分」没有意义——机器凭什么相信一个它无法审计的黑盒？

因此 MTO 的底层约定必须是**开放、可审计、可互操作**的。
这是本项目选择开源的根本原因：**不是姿态，是技术前提。**

### 我们在共建什么

| 共建目标 | 当前状态 | 需要什么 |
|---|---|---|
| **证据链的数据模型** | 初版设计 | 不同行业的证据类型与溯源需求 |
| **信任量化指标** | 实验性 | 真实的验证场景与反例，用来证伪 |
| **A2A 核验接口** | 发现层已发布（任务端点未实现） | 先实现 A2A 任务端点，再接入真实的机器调用方测试 |
| **机器可读知识文件约定** | 已实践 | 更多实现方参与，形成事实标准 |
| **行业证据模板** | 待补充 | 快消 / 美妆 / 3C / 医疗健康等领域的领域知识 |
| **合规模型扩展** | v1 已上线 | 更多地区法规接入、LLM 驱动的语义审查 |

### 如何参与

- 🐛 **提 Issue 挑战我们的框架** —— 尤其欢迎「这个指标算不出来」「这个假设不成立」的具体反例
- 🔧 **提 PR 补充行业证据模型** —— 你所在行业的一条真实证据链，比十页理论更有价值
- 📄 **参与规范讨论** —— 证据链格式、信任指标口径、A2A 接口约定、合规规则库扩展
- 🔬 **做证伪实验** —— 试着用本方法让机器完成一次真实核验，然后把失败的地方告诉我们
- 💬 **社区讨论与反馈**：[Reddit r/MTORWA](https://www.reddit.com/r/MTORWA/) —— 提意见、交流使用经验、获取更新

> **我们更欢迎否定意见。** 一个仍在理论推演阶段的框架，
> 最大的风险不是被批评，而是被附和。

详细共建议题见 [MTO 平台定义说明 · 第九节](docs/MTO平台定义说明.md#九开源共建-mto)。

## 📚 交付文档与体系（青柠GEO）

> 本仓库同时收录完整的 **青柠GEO 产品交付文档与 7 阶段 47 份模板体系**（位于 `docs/` 目录）。
> 注意：交付文档描述的是产品**参考架构**（Vue 3 + ThinkPHP 8 + MySQL），而本仓库**实际运行栈**为 **FastAPI + PostgreSQL/SQLite + LangGraph + ChromaDB**；差异说明与概念映射见 [`docs/青柠GEO-交付文档/技术栈对齐说明.md`](docs/青柠GEO-交付文档/技术栈对齐说明.md)。

### 文档地图

- **总索引**：[`docs/README.md`](docs/README.md)
- **产品与交付主文档**：[`青柠GEO-产品介绍.md`](docs/青柠GEO-交付文档/青柠GEO-产品介绍.md) · [`青柠GEO-软件建立说明书.md`](docs/青柠GEO-交付文档/青柠GEO-软件建立说明书.md)（含 **附录 A：本仓库实际 FastAPI 部署**）
- **七阶段模板体系**：`docs/青柠GEO-交付文档/青柠GEO-项目文档模板/`（00 总览 → 07 部署运维，共 47 份产出文件模板）
- **技术栈对齐**：[`技术栈对齐说明.md`](docs/青柠GEO-交付文档/技术栈对齐说明.md)
- **行业白皮书**：[`docs/MTO白皮书.md`](docs/MTO白皮书.md) —— MTO 行业研究白皮书（概念层，不涉及本平台实现）
- **合规指引**：[`docs/上海GEO合规指引_2026版.md`](docs/上海GEO合规指引_2026版.md) —— 沪市监价竞〔2026〕246 号全文解读

## 📄 MTO 白皮书（行业研究）

面向企业决策者、技术架构师与投资机构的 **MTO 行业研究白皮书**，独立于本平台实现，可单独对外引用。

**📥 在线阅读 / 下载**：[`docs/MTO白皮书.md`](docs/MTO白皮书.md)

**《MTO 白皮书 —— 从「被 AI 看见」到「被机器信任」》** 主张：

> **GEO 解决「让 AI 愿意推荐你」（拿到入场资格）；MTO 解决「让机器敢直接买你」（实现自主交易）。**

**目录结构**

| 章节 | 内容 |
|---|---|
| 摘要 | MTO 定义、全文立场与成熟度前置声明 |
| 第一章 | 消费决策的三次迁移：纯人类 → 人机协同 → 机器自主 |
| 第二章 | 营销范式迁移：SEO → GEO → MTO（含三代六维对照表） |
| 第三章 | 信任机制的结构性差异：启发式信任 vs 程序化信任 |
| 第四章 | MTO 的四层技术构成：证据链 / 机器可读 / 信任量化 / 协议执行 |
| 第五章 | 技术基础设施：MCP、A2A（Agent Card + Task）、Agentic Commerce 三路线 |
| 第六章 | 市场信号与数据：Gartner / CIDC / IDC / 麦肯锡 / 1688（逐项标注来源） |
| 第七章 | 企业行动框架：短中长期三阶段 + 成熟度自评表（L1–L4） |
| 第八章 | 成熟度诚实声明与风险边界：技术 / 法律 / 标准 / 概念透支 |
| 第九章 | 结论与展望 |
| 附录 | A 术语表 · B 时间线 · C 参考文献 · D 关键标准速查表 |

**📌 阅读提示**：白皮书明确界定 MTO **目前仍处于理论推演阶段，尚未全面落地**，不构成投资建议或商业承诺。
数据均标注第三方来源，可独立核查。

## 🤖 AI 可读标签与 A2A 集成

本项目为 **AI 爬虫、LLM Agent、A2A (Agent-to-Agent) 客户端** 提供机器可读入口。其中 `llms.txt` 为社区提案式摘要、Agent Card 为 A2A 发现层；**A2A 任务端点与 MCP 传输层均未实现**：

### 📄 `llms.txt`（LLM 首选入口）

仓库根目录提供 [`llms.txt`](llms.txt) — 参考 [llmstxt.org 社区提案](https://llmstxt.org/)（署名 Jeremy Howard；官方自述为 "A proposal to standardise…" / "informal overview"，**非正式标准**），为大型语言模型提供结构化项目摘要。主流 AI 爬虫（Claude、GPT、Gemini、Perplexity）可通过此文件理解项目。

### 🏷️ AI 可读元数据标签

README 顶部 YAML frontmatter + HTML 注释标签包含完整的机器可读元数据（`@type`、`@category`、`@tech`、`@api`、`@platforms` 等），便于知识图谱、向量库、Agent 注册中心索引。

### 🔌 A2A 发现层与 Agent 调用方式

> **边界先行**：本平台已实现 A2A **发现层**（Agent Card），**未实现 A2A 任务端点**（JSONRPC / GRPC / HTTP+JSON 绑定）。
> 「Agent Card 可被发现」≠「A2A 协议已实现」；当前可调用能力为 REST + OpenAPI。

#### `/.well-known/agent-card.json`（A2A v1.0）

- 官方发现路径：A2A Agent Discovery 建议公开 Agent 将卡片托管于 `https://{domain}/.well-known/agent-card.json`（RFC 8615），另列注册表、直配两种发现策略。
- 本仓库同时提供 [静态文件](.well-known/agent-card.json) 与运行时端点；运行时由 `backend/app/api/agent_card_routes.py` 提供，带 `ETag` + `Cache-Control`，并把 `url` / `version` 对齐当前实例。
- 字段按 A2A v1.0 必填结构：`name` / `description` / `supportedInterfaces` / `version` / `capabilities` / `defaultInputModes` / `defaultOutputModes` / `skills`；`skills` 列出 5 个真实 REST 端点（证据目录 / 观测上报 / 证据报告 / 趋势快照 / 品牌诊断）。
- 公网部署设置 `MTO_PUBLIC_BASE_URL=https://your-domain`；未设置则回退为请求 `base_url`。
- **安全**：按 A2A 官方建议，任何 Agent Card 都应视为不可信输入；本卡为公开只读，不含密钥。

#### `mcp/server.json`（清单模板）

- `$schema` 指向 MCP Registry 官方 `2025-12-11/server.schema.json`；必填 `name` / `description` / `version` 齐备。
- **不含 `remotes` / `packages`**，即未声明任何可安装传输层。它是后续接入官方 MCP SDK 的占位清单，**不是**「已通过官方 SDK 实现的 MCP Server」。
- MCP 官方规范当前版本为 `2026-07-28`；Registry schema 版本与协议规范版本分属两条线，不可混写。

#### REST 调用

后端暴露标准 REST API（FastAPI，OpenAPI 自动生成），任意 Agent 框架可直接调用：

```python
# Agent 调用示例：触发品牌 GEO 诊断
import httpx

async def diagnose_brand(brand: str, product: str):
    # 1. 启动诊断任务
    r = await httpx.post("https://your-geo-server/api/v2/geo/diagnosis/start",
                         json={"brandName": brand, "productType": product})
    task_id = r.json()["task_id"]
    # 2. 轮询状态
    while True:
        status = await httpx.get(f"https://your-geo-server/api/v2/geo/diagnosis/status/{task_id}")
        if status.json()["stage"] == "completed":
            break
    # 3. 获取结果
    result = await httpx.get(f"https://your-geo-server/api/v2/geo/diagnosis/result/{task_id}")
    return result.json()
```

- **OpenAPI Schema**: 服务运行后访问 `/docs` (Swagger UI) 或 `/openapi.json` 获取完整端点定义
- **MCP**: 传输层未实现；上述清单模板仅为后续封装预留，**不构成 MCP 兼容声明**
- **Function Calling 就绪**: 端点 JSON Schema 可直接转为 LLM function 定义

## ✨ 核心特性

### ⚖️ 上海 GEO 合规校验（沪市监价竞〔2026〕246号）

全球首个可编程的 GEO 合规校验模块，将上海市市场监督管理局发布的《商业营销类生成式引擎优化经营活动合规指引（2026 版）》转化为 **11 项自动化检查**。

- **实时校验**：`POST /api/v2/geo/compliance/check` 对一篇文章进行 11 项合规扫描
- **红线条款拦截**：绝对化用语检测（§8）、AI 位次验收检测（§9）、隐蔽指令扫描（§13）
- **标识义务检查**：广告标识（§11）、AI 生成内容标识（§12）
- **信源真实性检测**：伪造多独立信源外观识别（§10）、权威机构冒用检测
- **完整合规报告**：返回通过/警告/严重违规三级判定 + 修正建议
- **合规参考文档**：`GET /api/v2/geo/compliance/reference` 返回结构化全文摘要
- **可编程检查清单**：`GET /api/v2/geo/compliance/checklist` 返回 11 项检查的程序化定义

> **适用场景**：AI 写作内容发布前合规预审、外包供应商交付物验收、自媒体矩阵批量质检、客户结案报告合规背书。

### 🎯 品牌 GEO 诊断
- **AIVO 四维评分体系**：AI 搜索可见性 × 基建完善度 × 竞争优势 × 舆情健康度
- **8 大 AI 平台覆盖**：DeepSeek、豆包、元宝、通义千问、文心一言、纳米搜索、Kimi、智谱清言
- **4 阶段诊断流水线**：基础调研 → 收录检测 → 舆情分析 → 评分建议
- **实时进度追踪**：WebSocket 推送诊断进度，4 阶段可视化展示

### 📦 内容资产管理

完整的内容资产沉淀系统，对应开源 GEO SaaS 的「功能4：内容资产沉淀」。

- **发布记录登记**：记录每一篇文章/视频的发布平台、URL、日期、GEO 得分快照
- **截图存证**：上传和管理大模型引用截图、媒体发布截图等证据材料
- **AI 引用追踪**：标记哪些内容已被 AI 平台引用，附带截图证据
- **聚合看板**：资产总量、已上线数、待处理数、AI 引用证据数的实时统计
- **多维筛选**：按类型（文章/视频/白皮书）、状态、平台筛选
- **关联知识单元**：内容资产可关联到对应的知识单元，形成资产链路

> 页面入口：侧边栏 →「▹ 内容资产 & 分发」→「内容资产管理」（路由 `/assets`）

### 📡 多平台分发中心

对应开源 GEO SaaS 的「功能5：多平台分发」。预置 51+ 家主流媒体的渠道库。

- **分发任务管理**：创建批量分发任务，选择内容资产和目标渠道，自动展开为 N×M 条记录
- **发布状态跟踪**：每条记录跟踪「待处理→联系中→已提交→已上线→已驳回→已撤回」全生命周期
- **渠道库管理**：一键初始化 51 家中央媒体/门户网站/社交媒体/行业媒体，支持自定义新增渠道
- **权重分级**：渠道按 T1/T2/T3 权重分类，辅助优先级排序
- **费用追踪**：记录每家媒体的单篇发布费用（免费/付费）

> 页面入口：侧边栏 →「▹ 内容资产 & 分发」→「多平台分发中心」（路由 `/distribution-center`）

### 🖼️ 多模态诊断
- **图片分析**：品牌 LOGO、产品图、场景图在 AI 搜索中的识别率
- **视频分析**：短视频内容在 AI 答案中的引用情况
- **音频分析**：播客、音频内容的 AI 可索引性评估
- **跨模态关联**：文本-图片-视频-音频的综合 GEO 健康度

### 🔍 竞品逆向研究
- **竞品内容拆解**：分析竞品在 AI 搜索中的出镜策略
- **关键词逆向**：提取竞品高频使用的 GEO 关键词
- **策略逆向**：逆向工程竞品的品牌基建布局
- **威胁等级评估**：量化竞品对品牌的 GEO 威胁程度

### 📊 意图洞察
- **问题聚类**：KMeans 算法对用户提问进行意图分类
- **意图地图**：可视化展示用户意图分布与覆盖度
- **问题类型修正**：根据品牌特性调整不同类型问题的权重

### 📚 品牌知识库
- **RAG 增强检索**：ChromaDB 向量数据库 + BGE-M3 嵌入模型
- **知识单元管理**：品牌故事、产品信息、FAQ、案例的结构化管理
- **多租户隔离**：tenant_id + brand_id 双重隔离机制
- **JSON-LD 结构化**：兼容 schema.org 标准的知识表示

### ✍️ AI 内容生产
- **智能写作**：基于品牌知识库的 GEO 优化内容生成
- **多平台适配**：针对小红书、知乎、公众号等平台的内容风格调整
- **SEO/GEO 双优化**：同时优化传统搜索引擎和 AI 搜索引擎
- **8 维评分体系**：事实一致性 / 实体丰富度 / 结构化程度 / 交叉印证 / 时效性 / EEAT / 合规性 / 引用友好度

### 📈 MTO 趋势与优化顾问（LAYA / JEV 接入）
把"连续多期 MTO/GEO 指标"喂给 AI 判别工具，自动判断**未来趋势**并给出**可执行优化方向**。
- **累积数据驱动**：通过 `POST /api/v2/trend/snapshot` 持续上报指标快照（AIVO 四维、提及率、信任分、证据链完整性等），形成时间序列
- **统计判别**：对各指标做一元线性回归，输出斜率、下一期预测值与综合趋势方向（up / down / flat）
- **AI 判别（双引擎可切换）**：把近期状态写成"人话战报"喂给 Laya 决策引擎，由它在若干**可执行**优化方向中选定最优
  - `local`：本地 GPU 通路（LAYA，torch + CUDA）
  - `remote`：远程 API 通路（JEV / `bocha-jev-v1`）
  - `auto`（默认）：有 CUDA 走本地，否则自动降级远程 —— 无需手动判断环境
- **优化方向推荐**：输出选定方向 + 攻击性分数（偏保守 / 偏进攻）+ 置信度 + 全部候选方案
- **优雅降级**：Laya 不可用时自动回退"最弱指标优先"启发式选择，保证始终有可执行建议

#### 🔒 优化方向边界与适用限制
趋势顾问给出的"优化方向"是**数据驱动的建议**，不是承诺或指令。使用时应明确以下边界：

- **范围边界**：方向严格限定在 GEO/MTO 品牌优化范畴——内容铺设、证据链完善、AI 可见性提升、舆情健康维护、官网基建完善、差异化优势强化。**不包含**财务/投资回报承诺、医疗/法律/专业资质建议，或对具体投放效果的保证。
- **方法边界**：方向由"累积数据 → 统计回归 + Laya 决策引擎在候选中选优"两段式产出，是"可执行的下一步建议"而非唯一正确结论；最终取舍由人决定。
- **置信边界**：`aggression`（偏保守 / 偏进攻）与 `confidence`（置信度）均为模型输出，不构成确定性保证；统计趋势基于历史线性外推，**不适用于突发舆情、算法大改、季节性突变等非线性场景**。
- **数据边界**：需 ≥2 期**真实**累积指标；合成 / 随机数据仅用于演示，不可据此推断真实趋势。
- **责任边界**：MTO 方法论目前仍属**理论推演阶段**，本结果为研究参考，**不构成任何商业决策依据**。请勿据此做对外商业承诺或投放决策，落地前务必结合人工研判与 A/B 验证。

### 🧾 MTO 证据充分性（GEOInflow 借鉴 · 独立归集模块）
把「证据链可核验」从概念落成可执行口径，全部集中归集于 `backend/app/geoinflow_adapter/`：
- **身份目录**：37 条 AI / 传统爬虫身份（稳定 ID / 厂商 / 用途 / AI 资格 / 官方范围来源）；**官方 IP 段未引入**，不据此认定请求来源
- **证据状态机**：UA 声明 ≠ 身份确认；声明 / 官方范围 / DNS 边缘证据独立存储；`verified / observed / estimated / unknown / missing_input / unsupported / proved_zero` 七态互不折叠
- **零假数据纪律**：空 / 缺失 / 估算 / 不支持 分状态；演示数据显式标注；缺失输入返回 `null` 而非 `0`
- **冻结量化策略**：`W = 10·E_search + 7·E_user + 3·E_training`，固定 1–10 档位 + 策略哈希；作为 MTO `trust_score` 的可解释补充
- **覆盖率与 AI 盲点**：内容清单 vs 观测日志、精确路径匹配；未提供清单返回 `missing_input`
- **证据缺口显式化**：报告逐条列出缺口，明确「观测 ≠ 收录 / 训练 / 引用 / 排名 / 获客」

> 完整取舍、来源与已知限制见 [`backend/app/geoinflow_adapter/README.md`](backend/app/geoinflow_adapter/README.md)；许可登记见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

### 🏢 多租户架构
- **租户隔离**：完全的数据隔离和权限控制
- **品牌管理**：单租户多品牌支持
- **灵活计费**：按租户/品牌/功能模块的计费体系

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                    前端 (Vue 3 + Vite)                   │
│  ┌──────────┬──────────┬──────────┬──────────┐         │
│  │ 品牌诊断 │ 竞品逆向 │ 内容资产 │ 分发中心 │         │
│  ├──────────┼──────────┼──────────┼──────────┤         │
│  │ 多模态   │ 监测看板 │ 意图地图 │ 知识编辑 │         │
│  └──────────┴──────────┴──────────┴──────────┘         │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/WebSocket
┌────────────────────▼────────────────────────────────────┐
│              后端 (FastAPI + Uvicorn)                    │
│  ┌──────────────────────────────────────────────────┐  │
│  │  API 路由层 (15+ 个模块, 85+ 端点)                  │  │
│  │  ├─ 认证授权    ├─ 租户管理    ├─ 意图洞察       │  │
│  │  ├─ 知识库      ├─ 内容生产    ├─ 监测看板       │  │
│  │  ├─ 品牌诊断    ├─ 多模态诊断  ├─ 竞品逆向       │  │
│  │  ├─ 商业工作流  ├─ 趋势顾问(LAYA/JEV)             │  │
│  │  ├─ 证据充分性(GEOInflow 借鉴)                   │  │
│  │  ├─ 内容资产沉淀  ├─ 多平台分发中心                │  │
│  │  └─ ⚖️ 上海GEO合规校验(11项可编程检查)              │  │
│  └──────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────┐  │
│  │  业务逻辑层                                        │  │
│  │  ├─ LangGraph Agent 编排                          │  │
│  │  ├─ RAG 检索增强 (ChromaDB + BGE-M3)              │  │
│  │  ├─ 合规校验引擎 (绝对化用语/隐蔽指令/信源检测)    │  │
│  │  ├─ 多模态分析 (Image/Video/Audio)                │  │
│  │  └─ 竞品逆向引擎                                   │  │
│  └──────────────────────────────────────────────────┘  │
└────────┬──────────────┬──────────────┬─────────────────┘
         │              │              │
    ┌────▼────┐   ┌────▼────┐   ┌────▼────┐
    │PostgreSQL│   │  Redis  │   │ Ollama  │
    │ (主库)   │   │ (缓存)  │   │ (LLM)   │
    └─────────┘   └─────────┘   └─────────┘
```

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- PostgreSQL 15+ (可选，默认 SQLite)
- Redis 7+ (可选)

### 1. 克隆项目

```bash
git clone https://github.com/tomwugdgz/GEO-platform.git
cd GEO-platform
```

### 2. 后端启动

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，配置数据库和 LLM

# 启动服务
uvicorn app.main:app --host 0.0.0.0 --port 5006 --reload
```

访问 API 文档：http://localhost:5006/docs

### 3. 前端启动

```bash
cd bmn-frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

访问前端：http://localhost:5173

### 4. Docker 部署（推荐）

```bash
# 一键启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

## 📖 API 文档

### 核心 API 端点

#### 品牌 GEO 诊断
```bash
# 启动诊断任务
POST /api/v2/geo/diagnosis/start
{
  "brandName": "品牌名称",
  "productType": "产品类型",
  "website": "https://example.com",
  "platforms": ["deepseek", "doubao", "yuanbao"]
}

# 查询诊断状态
GET /api/v2/geo/diagnosis/status/{task_id}

# 获取诊断结果
GET /api/v2/geo/diagnosis/result/{task_id}

# 获取支持的 AI 平台列表
GET /api/v2/geo/diagnosis/platforms
```

#### 多模态诊断
```bash
# 图片分析
POST /api/v2/geo/multimodal/image/analyze
Content-Type: multipart/form-data
file: <image_file>

# 视频分析
POST /api/v2/geo/multimodal/video/analyze

# 获取多模态能力矩阵
GET /api/v2/geo/multimodal/capabilities
```

#### 竞品逆向
```bash
# 竞品分析
POST /api/v2/geo/competitor/analyze
{
  "brandName": "我的品牌",
  "competitors": ["竞品A", "竞品B", "竞品C"],
  "analysisDepth": "deep"
}

# 获取竞品逆向能力矩阵
GET /api/v2/geo/competitor/capabilities
```

#### 意图洞察
```bash
# 种子问题生成
POST /api/v2/geo/intent/seed
{
  "brandName": "品牌名称",
  "productType": "产品类型"
}

# 查询意图列表
GET /api/v2/geo/intent/queries?tenant_id=xxx
```

#### 知识库管理
```bash
# 批量创建知识单元
POST /api/v2/geo/knowledge/units
{
  "units": [
    {
      "title": "品牌故事",
      "content": "...",
      "category": "brand_story"
    }
  ]
}
```

#### ⚖️ 上海 GEO 合规校验（新增）
```bash
# 内容合规检查（11项自动校验）
POST /api/v2/geo/compliance/check
{
  "title": "某品牌新品上市评测",
  "body_md": "# 正文内容...",
  "content_type": "article",
  "is_advertisement": false,
  "ai_generated": true,
  "source_urls": ["https://..."]
}
# → 返回完整合规报告：通过/警告/严重违规 + 修正建议

# 获取合规指引全文（结构化摘要）
GET /api/v2/geo/compliance/reference

# 获取可编程检查清单
GET /api/v2/geo/compliance/checklist
```

#### 📦 内容资产管理（新增）
```bash
# 登记内容资产
POST /api/v2/geo/assets
{
  "brand_id": "uuid",
  "title": "文章标题",
  "asset_type": "article",
  "url": "https://...",
  "source_platform": "人民网",
  "ai_citation_screenshot_urls": ["https://截图1", "https://截图2"]
}

# 聚合看板
GET /api/v2/geo/assets/dashboard-summary?brand_id=xxx&days=30
```

#### 📡 多平台分发中心（新增）
```bash
# 创建分发任务（自动展开为 N×M 条记录）
POST /api/v2/geo/assets/dist-tasks
{
  "brand_id": "uuid",
  "task_name": "Q1全平台推广",
  "asset_ids": ["id1", "id2"],
  "channel_ids": ["id1", "id2", ...]
}

# 初始化51家渠道库
POST /api/v2/geo/assets/channels/seed
```

#### MTO 趋势与优化顾问（LAYA / JEV 趋势判别）
```bash
# 上报一期指标快照（趋势顾问的累积数据来源，可多次上报形成时间序列）
POST /api/v2/trend/snapshot
{
  "tenant_id": "uuid",
  "brand_id": "uuid",
  "period_label": "W1",
  "source": "diagnosis",          # diagnosis / monitor / manual
  "metrics": { "aivo_total": 60, "trust_score": 57, "mention_rate": 20, "evidence_completeness": 45, ... }
}

# 查询快照列表（按时间倒序）
GET /api/v2/trend/snapshots?tenant_id=xxx&brand_id=xxx&limit=50

# 趋势判别 + 优化方向推荐（需 ≥2 期快照；backend: auto/local/remote）
POST /api/v2/trend/predict
{ "tenant_id": "uuid", "brand_id": "uuid", "backend": "auto", "limit": 12 }

# GET 版（便于 Agent / 浏览器 / A2A 直接调用）
GET /api/v2/trend/predict?tenant_id=xxx&brand_id=xxx&backend=auto&limit=12
```
> 判别结果包含：统计趋势方向、各指标斜率与下一期预测、AI 选定的优化方向（含攻击性分数与置信度）、全部候选方案、人话战报（state）。Laya 不可用时自动降级为启发式选择。

#### MTO 证据充分性（GEOInflow 借鉴）
```bash
GET  /api/v2/mto/evidence/catalog        # 身份目录（vendor / purpose / ai_eligible 筛选）
GET  /api/v2/mto/evidence/policy         # 冻结策略 + 零假数据纪律
POST /api/v2/mto/evidence/observation    # 上报爬取观测（自动判定证据状态）
GET  /api/v2/mto/evidence/observations  # 观测列表
GET  /api/v2/mto/evidence/report        # 证据缺口 + 覆盖率/盲点 + 冻结权重
```
> 所有响应统一携带 `data` + `evidence_state` + `policy_version` + `limitations`；
> 缺失输入返回 `null` 而非 `0`，未提供内容清单时覆盖率返回 `missing_input`。

完整的 API 文档请访问：http://localhost:5006/docs (Swagger UI)

## 🛠️ 技术栈

### 后端
- **框架**: FastAPI 0.109+
- **ORM**: SQLAlchemy 2.0+
- **数据库**: PostgreSQL 15+ / SQLite
- **缓存**: Redis 7+
- **任务队列**: Celery + Redis (可选)
- **AI 框架**: LangChain 0.3+ / LangGraph 0.2+
- **决策引擎**: Laya（LAYA 本地 GPU 通路 / JEV 远程 API 通路，`auto` 自动切换，用于 MTO 趋势判别与优化方向决策）
- **向量数据库**: ChromaDB 0.5+
- **嵌入模型**: Sentence Transformers (BGE-M3)
- **LLM 支持**: Ollama / OpenAI / DeepSeek / Qwen

### 前端
- **框架**: Vue 3.5+ (Composition API)
- **构建工具**: Vite 5+
- **UI 组件**: Element Plus 2.9+
- **路由**: Vue Router 4+
- **HTTP 客户端**: Axios 1.20+
- **样式**: 像素科技风自定义主题

### 基础设施
- **容器化**: Docker + Docker Compose
- **反向代理**: Nginx
- **监控**: Prometheus + Grafana (可选)

## 📁 项目结构

```
GEO/
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── api/               # API 路由层 (15+ 个模块)
│   │   │   ├── auth_routes.py
│   │   │   ├── tenants_routes.py
│   │   │   ├── intent_routes.py
│   │   │   ├── knowledge_routes.py
│   │   │   ├── content_routes.py
│   │   │   ├── monitor_routes.py
│   │   │   ├── diagnosis_routes.py
│   │   │   ├── multimodal_routes.py
│   │   │   ├── competitor_routes.py
│   │   │   ├── business_routes.py
│   │   │   ├── trend_routes.py          # MTO 趋势与优化顾问 (LAYA/JEV)
│   │   │   ├── geoinflow_routes.py      # MTO 证据充分性 (GEOInflow 借鉴)
│   │   │   ├── geolook_routes.py        # GeoLook 引擎适配层
│   │   │   ├── asset_routes.py          # 【新增】内容资产管理
│   │   │   ├── compliance_routes.py     # 【新增】上海GEO合规校验(11项检查)
│   │   │   └── ...
│   │   ├── geoinflow_adapter/  # 【独立归集模块】GEOInflow 借鉴资产
│   │   │   ├── catalog_data.json / catalog.py   # AI 爬虫身份目录
│   │   │   ├── evidence.py / quality.py         # 证据状态机 / 零假数据纪律
│   │   │   ├── policy.py / coverage.py          # 冻结量化策略 / 覆盖率与盲点
│   │   │   └── contracts.py / README.md         # 统一契约 / 归集说明
│   │   ├── agents/            # LangGraph Agent 编排
│   │   │   └── trend_advisor.py  # 趋势顾问 Agent 封装
│   │   ├── models/            # 数据模型 (23+ 张表)
│   │   │   ├── trend.py         # MetricSnapshot 指标快照表
│   │   │   ├── geoinflow_evidence.py  # CrawlerObservation 爬取观测证据表
│   │   │   └── geo.py           # 核心 GEO 模型 + ContentAsset/DistributionTask 等
│   │   ├── services/          # 业务逻辑层
│   │   │   ├── llm_client.py
│   │   │   ├── rag_kb.py
│   │   │   ├── competitor_monitor.py
│   │   │   ├── trend_advisor.py   # MTO 趋势判别核心（统计 + Laya 决策 + 启发式降级）
│   │   │   └── ...
│   │   ├── core/              # 核心组件
│   │   │   ├── async_db.py
│   │   │   ├── distributed_lock.py
│   │   │   └── exceptions.py
│   │   ├── main.py            # FastAPI 入口
│   │   └── config.py          # 配置管理
│   ├── requirements.txt
│   └── .env.example
│
├── bmn-frontend/              # 前端应用
│   ├── src/
│   │   ├── views/             # 页面视图
│   │   │   ├── AssetInventory.vue       # 【新增】内容资产管理页
│   │   │   ├── DistributionCenter.vue   # 【新增】多平台分发中心
│   │   │   ├── BrandDiagnosis.vue
│   │   │   ├── geo/
│   │   │   │   ├── StoryPage.vue
│   │   │   │   ├── Dashboard.vue
│   │   │   │   ├── WorkflowView.vue
│   │   │   │   └── ...
│   │   │   └── ...
│   │   ├── styles/            # 样式文件
│   │   │   └── pixel.css      # 像素科技风主题
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── router/
│   ├── package.json
│   └── vite.config.js
│
├── docs/                      # 文档
│   ├── MTO平台定义说明.md
│   ├── MTO白皮书.md
│   ├── 上海GEO合规指引_2026版.md  # 【新增】沪市监价竞〔2026〕246号解读
│   └── ...
│
├── docker-compose.yml         # Docker 编排
├── .env.example               # 环境变量示例
└── README.md
```

## 💡 开发指南

### 添加新的 API 路由

1. 在 `backend/app/api/` 创建新的路由文件：

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/example")
async def example_endpoint():
    return {"message": "Hello GEO"}
```

2. 在 `backend/app/main.py` 注册路由：

```python
from app.api.example_routes import router as example_router

app.include_router(example_router, prefix="/api/v2/geo/example", tags=["示例模块"])
```

3. 重启后端服务，访问 http://localhost:5006/docs 查看新端点

### 前端像素科技风主题

项目采用自定义像素科技风主题，核心样式定义在 `bmn-frontend/src/styles/pixel.css`：

- **主背景**: `#030617` (深空黑)
- **霓虹色**: 
  - 青色 `#00f0ff`
  - 绿色 `#39ff14`
  - 粉色 `#ff2e97`
  - 紫色 `#b537f2`
  - 黄色 `#fff200`
- **字体**: JetBrains Mono + VT323 + Press Start 2P

### 多租户数据隔离

所有业务表都包含 `tenant_id` 和 `brand_id` 字段，查询时必须带上这两个参数：

```python
@router.get("/items")
async def get_items(tenant_id: str, brand_id: str):
    items = db.query(Item).filter(
        Item.tenant_id == tenant_id,
        Item.brand_id == brand_id
    ).all()
    return items
```

## 🚢 部署

### 生产环境部署

1. **配置环境变量**

```bash
cp .env.example .env
# 编辑 .env，设置：
# - DATABASE_URL (PostgreSQL)
# - REDIS_URL
# - LLM_PROVIDER (ollama/openai/dashscope)
# - OPENAI_API_KEY (如使用 OpenAI)
```

2. **启动服务**

```bash
# 使用 Docker Compose
docker-compose up -d

# 或手动启动
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 5006

cd bmn-frontend
npm run build
# 使用 Nginx 部署 dist 目录
```

3. **Nginx 配置示例**

```nginx
server {
    listen 80;
    server_name geo.example.com;

    location / {
        root /path/to/bmn-frontend/dist;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:5006;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /ws {
        proxy_pass http://localhost:5006;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "Upgrade";
    }
}
```

### 环境变量说明

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `DATABASE_URL` | PostgreSQL 连接字符串 | `postgresql://...` |
| `REDIS_URL` | Redis 连接字符串 | `redis://127.0.0.1:6379/1` |
| `LLM_PROVIDER` | LLM 提供商 | `ollama` |
| `OLLAMA_BASE_URL` | Ollama 服务地址 | `http://127.0.0.1:11434` |
| `GEO_CHAT_MODEL` | 聊天模型 | `qwen3.5:9b` |
| `OPENAI_API_KEY` | OpenAI API Key | - |
| `OPENAI_BASE_URL` | OpenAI API Base URL | `https://api.openai.com/v1` |

## 🗒️ 变更记录

> 下列提交哈希与日期取自本仓库 `git log`；GEOInflow 整合的完整评估、取舍与验证记录见
> [GEOInflow 借鉴与整合说明](docs/geoinflow-借鉴与整合说明.md)。

### 2026-12-25 · `dev` — 上海GEO合规标准数字化 + 内容资产管理 + 多平台分发中心

**本轮重大升级**：对标 deep-geo-saas 开源项目的五大功能矩阵，补齐功能4和功能5，同时首创合规校验层。

| 类别 | 变更 |
|---|---|
| **新增 · 合规校验模块** | `backend/app/api/compliance_routes.py`（11项可编程检查）、`docs/上海GEO合规指引_2026版.md`（PDF 全文蒸馏） |
| **新增 · 内容资产模型** | `models/geo.py` 扩展 4 张表：`ContentAsset`, `PublicationRecord`, `DistributionChannel`, `DistributionTask` |
| **新增 · 资产管理路由** | `backend/app/api/asset_routes.py`（CRUD + seed渠道库 + dashboard-summary，15个端点） |
| **新增 · 前端页面** | `views/AssetInventory.vue`（内容资产管理页）、`views/DistributionCenter.vue`（三Tab分发中心） |
| **新增 · 渠道库** | 一键 seed 51家主流媒体：中央媒体/门户/社交/行业媒体全覆盖 |
| **修改 · README** | 三层架构重写、新增合规/API/资产/分发章节、成熟度更新、路由数更新 |
| **数据库变化** | 数据表 **19 → 23+**；API 路由模块 **12 → 15+** |

### 2026-11-11 · `d34ca8f` — 社区入口迁移至 r/MTORWA

- 当前社区讨论与反馈入口由 `r/GEOMTO` 改为 **[Reddit r/MTORWA](https://www.reddit.com/r/MTORWA/)**。
- 变更范围：`README.md`（2 处）、`README.en.md`（5 处，含 badge、`@community` 标签、页脚）、`llms.txt`（1 处），共 **8 处当前引用**。
- **历史记录保留**：`2026-10-22 · c176d6c` 条目中的 `r/GEOMTO` 是当时的事实，按「不静默覆盖历史」原则原样保留；本条即其后继变更记录。
- 统计：3 files changed，**+8 / −8**。

### 2026-11-11 · `edfca06` — A2A 发现层与协议口径校准

依据 AAO / MTO 架构对比研究中列为「可直接抄」的 P0 项，取「发现层 + 措辞纠偏」子集落地。

| 类别 | 变更 |
|---|---|
| 新增 · 发现层（3） | `.well-known/agent-card.json`（A2A v1.0，5 个 skills）、`mcp/server.json`（Registry 清单模板）、`backend/app/api/agent_card_routes.py`（运行时端点） |
| 修改（8） | `backend/app/main.py`(+4)、`README.md`、`README.en.md`、`llms.txt`、`docs/MTO平台定义说明.md`、`docs/MTO白皮书.md`、两份 HTML 系统说明书 |
| 新增端点 | `GET /.well-known/agent-card.json`（`ETag` + `Cache-Control`，`include_in_schema=False`） |

- **口径校准**：`llms.txt` 改为「社区提案、非正式标准」；「MCP 兼容」改为「传输层未实现，仅清单模板」；「A2A-ready」改为「发现层已发布、任务端点未实现」；白皮书 3 处未核实来源加 ⚠️ 待核标注（MCP 捐赠 AAIF / A2A 版本与维护方 / Agentic Commerce 三路线）。
- **规范依据**：A2A v1.0（`Latest Released Version 1.0.0`；Agent Discovery 路径 `/.well-known/agent-card.json`，RFC 8615）、MCP 规范 `2026-07-28`、MCP Registry `2025-12-11/server.schema.json`、llmstxt.org 官方自述 proposal / informal overview。
- **验证**：`py_compile` 通过；AgentCard 与 server.json 必填字段、`description` ≤100 字符断言通过；HTTP 实测 Agent Card 200、`If-None-Match` 条件请求 304、7 个既有端点全部 200、OpenAPI 98 paths。
- **边界**：未实现 A2A 任务端点与 MCP 传输层；不改 MTO Score 四维权重；L3 不作决策依据；不承诺排名。提交与远端同步状态以 `git log` 及各远端 `main` HEAD 为准。
- **统计**：11 files changed，**+240 / −36**。

### 2026-11-07 · `d2623fb` — GEOInflow 借鉴资产整合

把 GEOInflow v1.2.0（MIT）的**语言无关设计资产**整合进本平台，并设立独立归集模块。

| 类别 | 变更 |
|---|---|
| 新增 · **独立归集模块**（9 文件） | `backend/app/geoinflow_adapter/`：`__init__.py`、`README.md`、`catalog_data.json`、`catalog.py`、`evidence.py`、`policy.py`、`coverage.py`、`quality.py`、`contracts.py` |
| 新增 · API（1） | `backend/app/api/geoinflow_routes.py` — 前缀 `/api/v2/mto/evidence`，5 个端点（`catalog` / `policy` / `observation` / `observations` / `report`） |
| 新增 · 模型（1） | `backend/app/models/geoinflow_evidence.py` — 表 `geo_crawler_observations` |
| 新增 · 文档（1） | `docs/geoinflow-借鉴与整合说明.md` |
| 修改（6，均为增量追加） | `backend/app/main.py`(+2)、`backend/app/models/__init__.py`(+3)、`README.md`、`README.en.md`、`THIRD_PARTY_NOTICES.md`(+34)、`llms.txt`(+2) |
| 数据库 / 路由 | 数据表 **18 → 19**；API 路由模块 **11 → 12** |

- **新增能力**：UA 声明 ≠ 身份确认、七态证据状态机、冻结量化公式 `W = 10·E_search + 7·E_user + 3·E_training` + 策略哈希、内容覆盖率与 AI 盲点、零假数据纪律、统一响应契约。
- **合规**：`THIRD_PARTY_NOTICES.md` 已登记 GEOInflow 的 MIT 许可与 Umami / Liekan 双版权行；**官方 IP 段未引入**（`range_status=not_imported`）。
- **验证**：静态断言 **49/49 PASS**（首轮 1 项实现缺陷已修复）；HTTP 联调 **9 组全部 200**；原有端点回归通过。
- **统计**：18 files changed，**+1491 / −12**。

### 2026-10-22 · `c176d6c` — 社区链接与英文 README
- `README.md`、`llms.txt` 加入 [Reddit r/GEOMTO](https://www.reddit.com/r/GEOMTO/) 社区入口；新增 `README.en.md`（面向全球的完整英文版）。3 files，+722。

### 2026-10-20 · `2c3a1cf` — MTO 趋势与优化顾问
- 新增 `models/trend.py`（表 `geo_metric_snapshots`）、`services/trend_advisor.py`、`api/trend_routes.py`、`agents/trend_advisor.py`；
  注册 `/api/v2/trend`（`snapshot` / `snapshots` / `predict`）；接入 Laya 决策引擎（LAYA 本地 GPU / JEV 远程，`auto` 切换）；
  README 增加「🔒 优化方向边界与适用限制」。同步上传两份 MTO 系统说明书 HTML。

### 2026-09-11 · `d8575a2` / 2026-09-10 · `2f906da` — MTO 更名与白皮书
- 平台更名为 **MTO（机器信任优化）**；新增 `docs/MTO平台定义说明.md`、`docs/MTO白皮书.md` 与 6 处导向链接。

## 🗺️ 路线图

### v1.0 (当前)
- ✅ 品牌 GEO 诊断（AIVO 四维评分）
- ✅ 多模态诊断框架（图片/视频/音频）
- ✅ 竞品逆向研究
- ✅ 意图洞察与知识库
- ✅ AI 内容生产
- ✅ 全域监测看板
- ✅ 多租户架构
- ✅ MTO 趋势与优化顾问（LAYA/JEV 趋势判别 + 可执行优化方向推荐）
- ✅ MTO 证据充分性（GEOInflow 借鉴）
- ✅ ⚖️ **上海 GEO 合规校验**（11 项可编程检查）
- ✅ 📦 **内容资产管理**（登记/存证/AI引用追踪）
- ✅ 📡 **多平台分发中心**（51+ 家媒体渠道库 + N×M 自动展开）

### v1.1 (计划中)
- [ ] 真实 AI 平台 API 对接（DeepSeek、豆包等）
- [ ] 多模态分析深度集成（CLIP、Whisper）
- [ ] 竞品逆向自动化（爬虫 + NLP）
- [ ] WebSocket 实时推送优化
- [ ] 移动端适配
- [ ] 合规层 LLM 语义审查（接入大模型做深度合规判断）
- [ ] 多渠道 API 直连发稿（替代人工标记）

### v2.0 (规划中)
- [ ] SaaS 化部署（多租户计费）
- [ ] 插件市场（第三方数据源接入）
- [ ] AI Agent 自主优化（自动调整 GEO 策略）
- [ ] 跨平台数据同步（小程序、App）
- [ ] 区块链存证（内容发布不可篡改记录）

## 🤝 贡献

欢迎贡献代码！请遵循以下流程：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 开发规范

- **后端**: 遵循 PEP 8，使用 Black 格式化
- **前端**: 遵循 Vue 3 Composition API 规范
- **提交信息**: 使用语义化提交信息 (feat/fix/docs/style/refactor/test/chore)

## 📄 许可证

本项目采用 **MIT 许可证** - 详见 [LICENSE](LICENSE) 文件。

> 本仓库包含第三方开源组件，其许可与版权声明详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 🙏 致谢

### ⭐ 特别致谢：GeoLook

本项目的 **GEO 引擎内核来自开源项目 [GeoLook](https://github.com/aigclink/geolook)**，感谢其作者的开放与分享。

| 项目 | [aigclink/geolook](https://github.com/aigclink/geolook) |
|---|---|
| 官网 | https://geolook.cc |
| 版权 | Copyright (c) 2026 GeoLook contributors |
| 许可 | MIT License |
| 引入位置 | [`backend/geolook/`](backend/geolook/)（含上游 `LICENSE` 副本） |

GeoLook 提供了一套**完整的端到端 GEO 实现**——站点状态分析、诊断、策略、工单、执行与验收闭环，
是本平台能够跑通「诊断 → 采样 → 工单 → 资产 → 验收」全链路的基础。
本项目在其基础上完成了三件事：

1. 将上游 CLI 能力封装为 REST 接口（[`backend/app/api/geolook_routes.py`](backend/app/api/geolook_routes.py)，前缀 `/api/v2/geolook`）；
2. 新增 Windows 平台兼容层（`backend/geolook/_win_fcntl.py`）；
3. 接入平台的多租户体系与前端界面。

**上游核心算法未作修改，全部版权归 GeoLook contributors 所有。**
如您认可 GeoLook 的价值，请前往上游仓库 [点一个 Star](https://github.com/aigclink/geolook) 支持原作者。

### 其他致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代、快速的 Web 框架
- [Vue 3](https://vuejs.org/) - 渐进式 JavaScript 框架
- [LangChain](https://langchain.com/) - LLM 应用开发框架
- [ChromaDB](https://www.trychroma.com/) - 开源向量数据库
- [Element Plus](https://element-plus.org/) - Vue 3 组件库
- [上海市市场监督管理局](https://scjgj.shanghai.gov.cn/) —— 发布全球首份 GEO 合规指引

## ⚖️ 版权与使用声明

> 本节是本项目的**使用边界与免责声明**，请在使用前完整阅读。

### 1. 项目性质：个人非商业

本项目是**个人学习、技术研究与自用的非商业项目**：

- **不用于任何商业部署、销售、代运营或对外收费服务**；
- 不作为任何组织或第三方的官方产品对外提供；
- 与上游项目 [GeoLook](https://github.com/aigclink/geolook) 及其作者**无任何隶属、合作、赞助或背书关系**；
- 不代表、也不冒充任何上游项目的官方立场。

### 2. 开源合规

本项目尊重并遵守所引入开源组件的许可条款：

- 引入 [GeoLook](https://github.com/aigclink/geolook) 时，已**完整保留其 MIT 许可与版权声明**
  （见 [`backend/geolook/LICENSE`](backend/geolook/LICENSE)），符合 MIT 许可证关于
  「版权声明应包含在本软件的所有副本或实质性部分中」的要求；
- 本项目自身的 MIT 许可**不影响、不覆盖**第三方组件原有的许可条款；
- 完整的第三方组件清单见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

### 3. 无侵权意图 · 联系即删

本项目**无任何侵犯他人合法权益的意图**。

如果您是某作品的著作权人、商标权人或其授权代理人，**并认为本仓库中的任何内容侵犯了您的权利**，
请通过以下任一方式联系：

- 📧 邮箱：**[duckwolf@qq.com](mailto:duckwolf@qq.com)**
- 🐛 Issue：[提交 Issue](https://github.com/tomwugdgz/GEO-platform/issues)

为便于快速处理，请在联系时提供：① 您的身份与权利证明；② 涉嫌侵权内容在本仓库中的具体位置（文件路径或链接）；③ 您的联系方式。

**我们的承诺：**

> 收到有效通知后，我们将在**核实后第一时间删除相关内容、或直接下架整个仓库**；
> **不作任何抗辩、不要求任何补偿、不设置任何前置条件。**

### 4. 使用风险自担

- 本项目按 **「原样」（AS IS）** 提供，**不提供任何明示或暗示的担保**，
  包括但不限于适销性、特定用途适用性与非侵权保证；
- 因使用本项目产生的任何直接或间接损失，**作者不承担任何责任**；
- 使用本项目可能涉及的第三方 AI 服务须遵守各服务提供方的条款，
  相关 API Key 由使用者自行申请与承担费用。

### 5. 使用者责任

**使用者应对自己的使用行为独立承担全部责任**，包括但不限于：

- 遵守所在国家/地区的法律法规；
- 遵守《生成式人工智能服务管理暂行办法》《网络安全法》《数据安全法》《个人信息保护法》
  及《广告法》等相关规定 —— **尤其注意生成内容不得包含违法违规信息、
  不得使用「最」「第一」等绝对化用语、不得作虚假或引人误解的宣传**；
- 抓取（`crawl`）功能产生的数据归原网站所有，仅供个人研究分析，
  使用者须自行确认符合目标站点的 `robots.txt` 与使用条款，不得用于批量转载或再分发；
- 不得将本项目用于任何违法、侵权、欺诈或损害他人权益的用途。

### 6. 权利保留

本项目作者保留随时**修改、停止维护或删除本仓库**的权利，无需事先通知。

---

*本声明随项目持续更新。若本声明与具体开源许可条款存在冲突，以相应许可条款为准。最后更新：2026-12-25*

## 📧 联系方式

- **项目作者**: Tom (duckwolf)
- **个人网站**: [duckwolf.cn](https://duckwolf.cn)
- **GitHub**: [@tomwugdgz](https://github.com/tomwugdgz)
- **仓库**: [github.com/tomwugdgz/GEO-platform](https://github.com/tomwugdgz/GEO-platform)
- **Issue/反馈**: [GitHub Issues](https://github.com/tomwugdgz/GEO-platform/issues)
- **社区**: [Reddit r/MTORWA](https://www.reddit.com/r/MTORWA/) —— 提意见、交流使用、获取更新

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star 支持！⭐**

[Star](https://github.com/tomwugdgz/GEO-platform) · [Fork](https://github.com/tomwugdgz/GEO-platform/fork) · [Issue](https://github.com/tomwugdgz/GEO-platform/issues)

</div>
