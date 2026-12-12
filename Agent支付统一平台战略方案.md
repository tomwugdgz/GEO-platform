# MTO + UCP + Agent-to-Agent 支付：统一平台战略方案

**版本**：v1.1  
**日期**：2026-12-12  
**website**:https://mtosw.pinme.dev/
**修订记录**：2026-12-12 — v1.0 → v1.1，增量补充：第 4 章扩展出独立「agent 互通实现专章」（互通三要件、五步跨 Agent 流转含第 5 张 Mermaid 时序图、微软零新增 Adapter 验证案例、边界声明）；第 6 章「三厂」扩为「四方」（增微软）。依据《补充事实底稿：微软布局与 agent 互通》补充，第 3 节 15 条冻结接口契约与既有 4 张图不变。  
**文档性质**：战略决策参考 · 内部战略方案（P0 核心交付物之一）  
**事实基准日期**：2026-12-12（所有事实与数据截至该日，未在本文联网改写）  
**产出**：requirement-architect（文构间）  
**上游依据**：共享事实底稿、`01-市场调研报告.md`、content-strategist 转达的 5 点要点  
**证据分级**：A = 官方规范 / 一手页面；B = 权威媒体 / 开发者社区具名文章；C = 平台自述 / 第三方转述（须标注待核）；凡本文独立判断一律显式标注「战略推演」

> **阅读须知（红线，务必先读）**
>
> 1. **术语**：MTO = **Machine Trust Optimization（机器信任优化）**，绝不是 Make To Order（按单生产）。本文全篇按此定义。〔底稿·术语校准〕
> 2. **关系**：GEO 与 MTO 是**递进双层**——GEO = 入场资格（被 AI 推荐），MTO = 成交资格（被机器直接购买）；**不是版本升级、不是相互替代**。〔B〕
> 3. **用词红线**：MTO 仅作**内部方法论底座**，不写成国际标准、不写成 Google 官方协议、不对客做商业承诺。对客只讲「**可核验的证据与互认能力**」。〔B/C〕
> 4. **立场披露**：MTO 白皮书整理者 duckwolf（Tom）与框架存在直接关联，凡涉及 MTO 价值判断按「立场陈述 / 框架推演」阅读，不作独立第三方结论。〔B〕
> 5. 本文所有接口契约为**冻结版本**，字段名、类型、必填、错误码一次定死，前后端与多协议适配按此同一份施工。

---

## 一、项目定位与目标

### 1.1 为什么现在做（时机判断）

调研已给出清晰定性：**2026 年是「协议密集发布期」，但处于「协议先行、互认滞后、规模化成交尚未发生」的早期阶段**。〔B/C〕三组事实构成时机窗口：

- **协议多而不通**：一年内可盘点的 AI 支付 / 商务协议约 12 份，分法币派 / 加密原生派 / 全栈派三条路线，互不兼容；五段链路中「约定缺失」（①②）与「互认缺失」（③④）未解，「格式缺失」（⑤）存证不统一。〔B/C〕
- **三厂各据一方、无一贯通**：阿里强在交易协议与闭环（UTP / Accio Work / 千问），腾讯强在入口与合规清晰度（微信 AI 生态 / AI 专属卡），字节强在流量与交互但缺自有支付协议层。尚无一家贯通「发现—沟通—交易—授权—存证」五段链路。〔B/C〕
- **稀缺资源已转移**：真正稀缺的不是「又一个协议」，而是**把已有协议串起来、让机器敢下单的信任与互认中间层**。〔B〕

> 战略推演：统一平台的窗口恰在「中间地带」。但必须清醒——该窗口建立在 MTO 框架推演之上，MTO 本身未经真实交易验证，属**待验证的战略假设**，不是已确认市场事实。〔B/C〕〔战略推演〕

### 1.2 做成什么（项目目标）

**一句话定位**：做一个**协议中立的智能体商务统一平台**，把公司内部分散的 Agent 采购能力收敛到单一接口，以信源治理（MTO L1/L2）为信任底座，向上以统一内部模型抽象多协议，向下按地区与生态选择性接入，最终让采购方 Agent 能「发现—核验—协商—授权—下单—存证」全链路可验证地完成采购。

**三层目标（递进）**：

| 目标层  | 目标                             | 可衡量产出                     | 证据等级              |
| ---- | ------------------------------ | ------------------------- | ----------------- |
| 业务目标 | 收敛分散 Agent 采购为统一接口，降低多生态重复对接成本 | 统一接口数、接入 Agent 数、试点采购闭环笔数 | 〔战略推演，目标设定〕       |
| 能力目标 | 建立可核验的证据链与协议适配能力，形成差异化信任底座     | 证据台账覆盖率、七态核验通过率、适配协议数     | 〔B，MTO L1/L2「可做」〕 |
| 验证目标 | 用试点验证「证据链能否提升机器采信与成交」          | 采信提升对照、策略哈希可回溯率           | 〔B/C，MTO 未验证〕     |

**核心转化动作（唯一）**：采购方 Agent 通过统一接口完成**一笔可核验、可授权、可存证的采购下单**。所有页面、接口、模块均服务这一个动作；不服务的，本文不排入首发。

---

## 二、平台总体架构

### 2.1 分层设计（六层）

按 content-strategist 转达的「五段链路缺口映射平台模块」建议，设六层：〔B〕〔战略推演，模块划分〕

| 层 | 名称        | 职责                        | 关键组件                                                 | 对应链路段 / MTO 层   | 证据等级             |
| - | --------- | ------------------------- | ---------------------------------------------------- | --------------- | ---------------- |
| ① | 信源治理层     | 把每条主张追到原始证据，唯一事实锚点        | 证据台账、签发方 + 有效期、溯源规则、**七态状态机**、策略哈希                   | 第①段 / MTO L1    | 〔B/C，框架自述〕       |
| ② | 机器可读层     | 让机器无歧义读取，统一字段与语义          | 字段标准、JSON-LD、`llms.txt`、语义一致性校验、Agent Card 规范        | 第①段 / MTO L2    | 〔B/C〕            |
| ③ | Agent 协同层 | 智能体间发现 / 委派 / 交换，解析采购意图   | Agent Card 注册中心、发现服务、采购意图解析、能力协商                     | 第②段 / A2A       | 〔A，A2A 1.0.0〕    |
| ④ | 协议适配层     | 抽象多协议为统一内部模型（UIM），防止碎片化返工 | UIM Schema、协议 Adapter 注册表、双向映射引擎、能力交集协商              | 第③④段 / 防碎片化核心   | 〔B〕〔战略推演，UIM 设计〕 |
| ⑤ | 授权支付层     | 授权与委托，不做支付通道              | 三层 Mandate（Intent/Cart/Payment）、隔离 Token、授权可撤回、角色最小化 | 第④段 / AP2 / ACT | 〔A/B〕            |
| ⑥ | 存证审计层     | 统一存证格式，多方共管可独立验证          | 统一存证格式、摘要锚点、策略哈希、争议追溯、监管报送字段                         | 第⑤段 / MTO L4    | 〔B〕              |

> 关键判断：③④段「有标准但不通」是适配层存在的核心理由；⑤段「有存证但不统一」是存证审计层存在的理由。**设协议适配层兼容多协议，是防碎片化返工的唯一结构性手段**。〔B〕〔战略推演〕

### 2.2 总体架构图

```mermaid
flowchart TB
    subgraph EXT["外部生态（选择性接入）"]
        BA["采购方 Agent"]
        SA["商家 / Merchant of Record"]
        NW["A2A 网络 / MCP 客户端"]
    end

    subgraph P["统一平台（本次建设）"]
        L6["⑥ 存证审计层<br/>统一存证格式 · 摘要锚点 · 策略哈希 · 争议追溯"]
        L5["⑤ 授权支付层<br/>三层 Mandate · 隔离 Token · 授权可撤回 · 角色最小化"]
        L4["④ 协议适配层<br/>UIM 统一内部模型 · UCP/ACP/ACT/AP2/A2A/MCP Adapter · 能力协商"]
        L3["③ Agent 协同层<br/>Agent Card 注册 · 发现委派 · 采购意图解析 · 能力协商"]
        L2["② 机器可读层<br/>字段标准 · JSON-LD · llms.txt · 语义一致性校验"]
        L1["① 信源治理层<br/>证据台账 · 七态状态机 · 溯源规则 · 策略哈希"]
    end

    BA --> NW
    NW --> L3
    L3 --> L2
    L2 --> L1
    L3 --> L4
    L4 --> L5
    L5 --> SA
    SA --> L6
    L1 -.证据与哈希.-> L4
    L6 -.统一存证回执.-> BA
```

### 2.3 主数据流（采购闭环时序）

```mermaid
sequenceDiagram
    participant BA as 采购方 Agent
    participant GW as 统一接口网关
    participant EV as 信源治理 / 机器可读
    participant AD as 协议适配层(UIM)
    participant AU as 授权支付层
    participant MR as 商家(Merchant of Record)
    participant AT as 存证审计层

    BA->>GW: POST /intents 提交采购意图
    GW->>EV: verify claim（七态核验）
    EV-->>GW: verified + policy_hash
    GW->>AD: negotiate 能力协商 → 转 UIM
    AD-->>GW: 目标协议能力交集 + Adapter
    GW->>AU: 创建 Intent/Cart Mandate（隔离 Token）
    AU-->>BA: 授权待确认（须可信 UI 最终确认）
    BA->>MR: 订单确认（人在可信 UI 完成）
    MR-->>GW: 订单状态回传
    GW->>AT: 写入统一存证（七态 + 策略哈希）
    AT-->>BA: 存证回执
```

> 合规锚点：UCP 规范明确 **Merchant of Record 始终是商家、Agent 只有准备权无决定权、最终确认须在可信 UI 完成**；AP2 把 agentic 角色视为潜在攻击者。〔A/B〕故授权支付层只做授权委托，**绝不自建支付通道、绝不代客做最终决定**。

---

## 三、接口契约表（冻结版本 · 前后端与多协议对接唯一事实来源）

> **冻结声明**：以下 15 个接口为首发契约基线。字段名、类型、必填、出参、错误码一次定死，**任何成员不得自行增删改**；变更须走版本升级（`/api/v1/` → `/api/v2/`）。  
> |  |  |  
> | --- | --- |  
> **入参格式**：`字段:类型:必填|选填`。**证据等级列**指该接口能力所依据事实的证据等级，非接口本身成熟度。  
> **统一错误码表**（各接口在末列标注适用子集）：`400` 参数错误 / `401` 未授权 / `403` 越权 / `404` 不存在 / `409` 状态冲突 / `422` 语义校验失败（含七态 `unsupported`/`missing_input`）/ `429` 过频 / `500` 服务异常。前端须为每个错误码准备可读提示。

| # | 方法 + 路径 | 入参（字段:类型:必填|选填） | 出参 | 对应协议映射 | 证据等级 | 错误码 |  
|---|---|---|---|---|---|--- | --- |  
| 1 | `POST /api/v1/claims` | `subject_id:string:必填, predicate:string:必填, object:string:必填, unit:string:选填, issuer:string:必填, issued_at:ISO8601:必填, valid_until:ISO8601:选填, source_uri:string:必填, evidence_refs:string[]:选填` | `{claim_id:string, state:七态, policy_hash:string, created_at:ISO8601}` | MCP Resource、A2A（元数据） | 〔B/C，MTO L1〕 | 400/401/422/500 |  
| 2 | `GET /api/v1/claims/{claim_id}/verify` | `claim_id:string:必填（路径）, policy_version:string:选填` | `{claim_id:string, state:七态, confidence:number\|null, policy_hash:string, checked_at:ISO8601, reasons:string[]}` | MCP Tool、内部核验 | 〔B，七态纪律〕 | 401/404/422/500 |  
| 3 | `GET /api/v1/evidence/{evidence_id}` | `evidence_id:string:必填（路径）` | `{evidence_id:string, source_uri:string, issuer:string, issued_at:ISO8601, digest:string, state:七态}` | MCP Resource | 〔B/C，MTO L1〕 | 401/404/500 |  
| 4 | `GET /api/v1/policy/{policy_hash}` | `policy_hash:string:必填（路径）` | `{policy_hash:string, version:string, rules:object, frozen_at:ISO8601}` | 内部策略快照 | 〔B，策略哈希可回溯〕 | 404/500 |  
| 5 | `POST /api/v1/agent-cards` | `agent_id:string:必填, name:string:必填, version:string:必填, capabilities:string[]:必填, endpoint:string:必填, auth_schemes:string[]:必填, protocol_bindings:object:选填` | `{agent_id:string, card_uri:string, registered_at:ISO8601}` | A2A（Agent Card 1.0.0）、UCP（Profile） | 〔A，A2A〕 | 400/401/409/422/500 |  
| 6 | `GET /api/v1/agent-cards/{agent_id}` | `agent_id:string:必填（路径）` | `{agent_id:string, name:string, version:string, capabilities:string[], endpoint:string, auth_schemes:string[], card_uri:string}` | A2A、UCP `/.well-known/ucp` | 〔A〕 | 401/404/500 |  
| 7 | `POST /api/v1/intents` | `buyer_agent_id:string:必填, items:object[]:必填, constraints:object:选填, budget:number:选填, currency:string:选填, expires_at:ISO8601:选填` | `{intent_id:string, state:七态, policy_hash:string, created_at:ISO8601}` | A2A（Task）、AP2（Intent Mandate）、ACT（委托授权域） | 〔A/B〕 | 400/401/422/429/500 |  
| 8 | `POST /api/v1/negotiation` | `intent_id:string:必填, target_agent_id:string:必填, required_capabilities:string[]:必填, protocol_pref:string:选填` | `{session_id:string, capability_intersection:string[], chosen_protocol:string, adapter_id:string, state:七态}` | UCP（能力协商 server-selects）、A2A | 〔A，UCP〕 | 400/401/404/422/500 |  
| 9 | `GET /api/v1/protocols` | `region:string:选填, capability:string:选填` | `{protocols:object[], capability_matrix:object, region_availability:object}` | UCP/ACP/ACT/AP2/A2A/MCP | 〔A/B/C，按协议各异〕 | 401/500 |  
| 10 | `POST /api/v1/protocol/translate` | `source_protocol:string:必填, target_protocol:string:必填, uim_object:object:必填, direction:枚举{in2uim,uim2out}:必填` | `{translated:object, adapter_id:string, unmapped_fields:string[], state:七态}` | 全部六协议（Adapter） | 〔B〕〔战略推演，UIM〕 | 400/401/422/500 |  
| 11 | `POST /api/v1/mandates` | `intent_id:string:必填, mandate_type:枚举{intent,cart,payment}:必填, scope:object:必填, expires_at:ISO8601:必填, principal:string:必填, agent_id:string:必填` | `{mandate_id:string, token:string, token_scope:string, state:七态, created_at:ISO8601}` | AP2（三层 Mandate）、ACT（隔离 Token）、APOP | 〔A/B〕 | 400/401/403/422/500 |  
| 12 | `POST /api/v1/orders` | `negotiation_session_id:string:必填, mandate_id:string:必填, lines:object[]:必填, total:number:必填, currency:string:必填, merchant_of_record:string:必填` | `{order_id:string, state:七态, merchant_of_record:string, policy_hash:string, created_at:ISO8601}` | UCP（order）、ACP（checkout） | 〔A/B〕 | 400/401/403/409/422/500 |  
| 13 | `GET /api/v1/orders/{order_id}` | `order_id:string:必填（路径）` | `{order_id:string, state:七态, lines:object[], total:number, currency:string, merchant_of_record:string, updated_at:ISO8601}` | UCP、ACP | 〔A/B〕 | 401/404/500 |  
| 14 | `POST /api/v1/attestations` | `order_id:string:必填, evidence_refs:string[]:必填, policy_hash:string:必填, state:七态:必填, regulator_fields:object:选填` | `{attestation_id:string, digest:string, state:七态, anchored_at:ISO8601}` | AP2（Mandate 链）、ACT（IIFAA 追溯）、A2P2（存证链） | 〔B〕 | 400/401/422/500 |  
| 15 | `GET /api/v1/attestations/{attestation_id}` | `attestation_id:string:必填（路径）` | `{attestation_id:string, order_id:string, digest:string, state:七态, policy_hash:string, chain_ref:string\|null, anchored_at:ISO8601}` | AP2、IIFAA、A2P2 | 〔B〕 | 401/404/500 |

### 3.1 七态状态机（工程纪律，必须实现）

`verified` / `observed` / `estimated` / `unknown` / `missing_input` / `unsupported` / `proved_zero`〔B〕：

- **不知道不伪装成零**：缺失输入返回 `null` 而非 `0`；`confidence` 字段允许为 `null`。
- **任何分数带策略哈希**：每个核验结果绑定 `policy_hash`，可回溯到冻结的 `policy_version`。
- **状态驱动行为**：仅 `verified` 可进入下单；`missing_input` / `unsupported` 返回 `422` 并要求补齐或降级；`unknown` / `estimated` 不得对外声称「已核验」。

### 3.2 冻结约束

字段命名采用 `snake_case`；时间统一 `ISO8601`；数组字段为空传 `[]` 不传 `null`；金额用 `number` + 独立 `currency` 字段，不做字符串拼接。所有入参出参在主表已定死，实现端不得「开发时再定」。

---

## 四、多协议适配策略（协议中立性）


### 4.1 统一内部模型 UIM

设**统一内部模型（Unified Internal Model, UIM）**作为协议与业务之间的「普通话」，七类核心实体：〔B〕〔战略推演，UIM 设计〕

| UIM 实体 | 含义 | 主要映射来源 |
|---|---|---|
| Party | 参与方（采购方 Agent / 商家 Agent / Merchant of Record） | A2A Agent Card、UCP Profile |
| Claim / Evidence | 主张与证据（含七态、策略哈希） | MCP Resource、MTO L1/L2 |
| Capability | 能力（catalog/cart/checkout/order/refund） | UCP Capability、A2A skill |
| Intent | 采购意图 | AP2 Intent Mandate、ACT 委托授权域、A2A Task |
| Mandate | 三层授权（Intent/Cart/Payment） | AP2、ACT（隔离 Token）、APOP |
| Order | 订单 | UCP order、ACP checkout |
| Attestation | 存证 | AP2 Mandate 链、ACT IIFAA、A2P2 存证链 |

### 4.2 适配架构（星型收敛，避免两两互转）

```mermaid
flowchart TB
    UCP[UCP] --> A1[Adapter]
    ACP[ACP] --> A2[Adapter]
    ACT[ACT] --> A3[Adapter]
    AP2[AP2] --> A4[Adapter]
    A2A[A2A] --> A5[Adapter]
    MCP[MCP] --> A6[Adapter]
    A1 & A2 & A3 & A4 & A5 & A6 --> UIM["UIM 统一内部模型<br/>Party · Claim/Evidence · Capability · Intent · Mandate · Order · Attestation"]
    UIM --> SVC["统一接口层<br/>evidence / negotiation / order / attestation"]
```

> 战略推演：采用「协议 ↔ UIM」双向 Adapter 的星型结构，新增协议只写一个 Adapter，**不做 N×N 两两映射**，这是避免碎片化返工的关键。每个 Adapter 声明 `unmapped_fields`（接口 10 出参），无法映射的字段显式暴露而非静默丢弃。

### 4.3 协议能力映射矩阵

| 协议 | 定位 / 层 | 接入侧重点 | UIM 主映射 | 中立性处理 | 证据等级 |
|---|---|---|---|---|---|
| UCP | 交易层，全生命周期 | 发现 `/.well-known/ucp` Profile、能力协商、REST/MCP/A2A 传输 | Capability / Order | 仅按地区开放 Adapter；不当作全球通用 | 〔A〕 |
| ACP | 结账握手 | Instant Checkout 结账会话 | Order（checkout） | 中心化 feed，商家自主性受限，列为可替换 Adapter | 〔A/B〕 |
| ACT | 国内商业信任 | 四域、隔离 Token、IIFAA 追溯 | Mandate / Attestation | 国内生态，2.0 扩展 A2A 清结算 | 〔B〕 |
| AP2 | 授权层（非支付通道） | 三层 Mandate + 可验证凭证 | Mandate | 移交 FIDO Alliance，角色视为潜在攻击者 | 〔A/B〕 |
| A2A | 沟通层 | Agent Card + Task 发现委派 | Party / Intent | 1.0.0 规范，作为协同层默认协议 | 〔A〕 |
| MCP | 工具暴露层 | 把目录/库存/报价/核验暴露为工具 | Claim/Evidence、工具能力 | 「捐赠 AAIF」一说待核，不据此做架构假设 | 〔A 发布 / C 捐赠说待核〕 |

### 4.4 协议中立性三条硬规则

1. **UIM 不引用任何协议的私有字段语义**；协议特性只能落在 Adapter 内。
2. **能力协商返回交集**（接口 8 `capability_intersection`），对齐 UCP `server-selects` 机制，避免假设双方全量支持。〔A〕
3. **地区 / 生态开关化**：Adapter 注册表按 `region` 与 `capability` 动态启停（接口 9），UCP 等受限协议默认关闭，防止一上来绑定地区受限协议。〔B/A〕

---

### 4.5 agent 互通实现专章（4.5–4.8）：协议存在 ≠ 互通成立

> **专章定位**：4.1–4.4 解决「平台内部如何中立适配多协议」，本节起回答一个更根本的问题——**两个分属不同平台、不同协议的 Agent，凭什么彼此识别、彼此授权、彼此成交**。结论先行：协议存在 ≠ 互通成立；互通是三要件同时到位的结果，只接协议不等于互通。〔B，工程判断〕

#### 4.5.1 互通三要件（缺一不可）

| 要件 | 回答什么 | 本平台对应实现 | 缺位后果 | 证据 |
|---|---|---|---|---|
| 共同语言 | 双方对同一实体的理解是否一致 | **UIM 七类实体**（4.1：Party / Claim-Evidence / Capability / Intent / Mandate / Order / Attestation），作为协议字段归一的中间表示 | 字段各说各话，能力无法比对 | 〔B，框架 / 方案层抽象〕 |
| 共同发现机制 | 我怎么找到你、知道你能做什么 | A2A **Agent Card**；UCP `/.well-known/ucp` **Profile**（接口 5 注册、接口 6 读取） | 找不到对象，或读不到能力清单 | 〔A，A2A 1.0.0 / UCP Profile〕 |
| 共同授权边界 | 你能替用户做到哪一步、钱能花到哪 | AP2 **三层 Mandate**（Intent / Cart / Payment）+ 可信 UI 最终确认（接口 11） | 越权执行，责任无法归属 | 〔A/B〕 |

> 三要件是「**与**」不是「或」。缺共同语言则协商无共同基准，缺发现机制则连接无从建立，缺授权边界则成交不可追责——三者任一缺位，得到的是「能连通、不能成交」。〔B，工程判断〕

### 4.6 五步跨 Agent 流转：发现 → 协商 → 委派 → 授权 → 执行

每一步均复用第 3 节冻结接口编号与既有字段，**不新造字段**。〔B〕〔战略推演，步骤编排〕

| 步骤 | 解决什么 | 复用冻结接口（编号 / 关键字段） | 当前缺口 | 证据 |
|---|---|---|---|---|
| ① 发现 | 彼此定位、识别身份与能力边界 | 接口 **5** `POST /api/v1/agent-cards`（注册，出 `card_uri`）；接口 **6** `GET /api/v1/agent-cards/{agent_id}`（读 `capabilities`/`endpoint`/`auth_schemes`） | 约定缺失（链路①②）：Card / Profile 覆盖率低、未成网络效应 | 〔A〕 |
| ② 能力协商 | 找出双方都能执行的动作交集 | 接口 **8** `POST /api/v1/negotiation`（入 `required_capabilities`，出 `capability_intersection`/`chosen_protocol`/`adapter_id`）；地区可用性查接口 **9** | 跨协议能力描述不一致，交集难自动达成（UCP `server-selects`） | 〔A，UCP〕 |
| ③ 委派 | 交出任务而不暴露内部工具、记忆、定价 | 接口 **7** `POST /api/v1/intents`（入 `buyer_agent_id`/`items`，出 `intent_id`/`state`/`policy_hash`） | 委派凭证与身份绑定口径未统一（A2A Task / AP2 Intent Mandate） | 〔A/B〕 |
| ④ 授权 | 限定能买什么、花多少，最终确认落可信 UI | 接口 **11** `POST /api/v1/mandates`（`mandate_type` 枚举 intent/cart/payment，出 `token`/`token_scope`） | 互认缺失（链路④）：AP2/ACT/APOP/A2P2 多协议并立、彼此不认 | 〔A/B〕 |
| ⑤ 执行 | 完成下单并留下可核验存证 | 接口 **12** `POST /api/v1/orders`（入 `mandate_id`/`merchant_of_record`）+ 接口 **14** `POST /api/v1/attestations`；回查接口 **13**/**15** | 格式缺失（链路⑤）；UCP 仅美/加/澳，国内无对应执行层 | 〔A/B〕 |

**五步跨 Agent 流转时序（第 5 张图，风格同 2.3）**：

```mermaid
sequenceDiagram
    participant BA as 采购方 Agent
    participant GW as 统一接口网关
    participant DR as 发现层(Agent Card·Profile)
    participant AD as 协议适配层(UIM)
    participant AU as 授权支付层
    participant MR as 商家(Merchant of Record)
    participant AT as 存证审计层

    Note over BA,DR: ① 发现（接口 5/6）
    BA->>DR: 读取 Agent Card / UCP Profile
    DR-->>BA: capabilities + endpoint + auth_schemes
    Note over BA,AD: ② 能力协商（接口 8/9）
    BA->>AD: POST /negotiation（required_capabilities）
    AD-->>BA: capability_intersection + adapter_id
    Note over BA,GW: ③ 委派（接口 7）
    BA->>GW: POST /intents（buyer_agent_id + items）
    GW-->>BA: intent_id + state + policy_hash
    Note over BA,AU: ④ 授权（接口 11，可信 UI 最终确认）
    BA->>AU: POST /mandates（intent/cart/payment 三层）
    AU-->>BA: token + token_scope（待可信 UI 确认）
    Note over BA,AT: ⑤ 执行（接口 12/14，回查 13/15）
    BA->>MR: 订单确认（可信 UI，商家为 MoR）
    MR-->>GW: 订单状态回传
    GW->>AT: POST /attestations（统一存证）
    AT-->>BA: 存证回执 + policy_hash
```

> 流转瓶颈：五步中机制相对完备的是①③（A2A / UCP 已有规范），真正卡住规模化的是②④⑤——「能力对不上、授权不互认、存证格式不一」，与五段链路缺口定位吻合。〔B〕

### 4.7 验证案例：微软四动作 → 零新增 Adapter 接入

微软**没有自研协议**，是入口型平台 + 生态站队（采用 ACP/MCP、加入 UCP Tech Council）；其全部动作被 4.2 既有三个 Adapter 覆盖。〔B，行业核实〕

| 微软动作 | 底层协议 | 命中 Adapter | 新增 Adapter | 证据 |
|---|---|---|---|---|
| Copilot Checkout（2026-01，联合 Stripe/PayPal/Shopify） | ACP + Stripe Shared Payment Token〔B〕 | ACP Adapter | 0 | 〔B，行业媒体〕 |
| Dynamics 365 Commerce MCP Server（NRF 2026，Public Preview） | MCP（Anthropic 2024-11 提出，非微软自研）〔A〕 | MCP Adapter | 0 | 〔A，微软官方博客〕 |
| 加入 UCP Tech Council（2026 W17） | UCP〔B〕 | UCP Adapter | 0 | 〔B，行业追踪报告〕 |
| Mastercard Agent Pay 发布合作方（2025 W18） | 支付侧合作，无独立协议适配〔B〕 | 授权支付层既有能力 | 0 | 〔B，行业追踪报告〕 |

> 结论：一个后来加入的超大入口，**零新增 Adapter 即可接入**——这是 4.2「星型收敛、避免 N×N」设计的现成验证案例。〔B，工程判断〕待核项照底稿保留，不升格、不写成既定事实：MCP「2025-12 捐赠 Linux Foundation AAIF」〔C 待核〕；Copilot Checkout「194% 购买可能性提升」〔C 平台口径待核〕，本文不引用该数字。

### 4.8 边界声明：协议互通 ≠ 商业互认

> 1. **互通 ≠ 互认**：技术上能连通，不代表双方承认彼此的授权凭证、证据链与成交结果。互认缺失（五段链路③④）才是当前主要缺口，不是协议数量不足。〔B〕
> 2. **地区边界**：UCP 当前仅美国、加拿大、澳大利亚可用〔A〕；国内走 ACT / APOP / A2P2 各自体系〔B/C〕，**不存在「一次接入、全球通用」**。
> 3. **定位边界**：UIM 属方案层抽象、非行业标准〔B〕；微软是入口型合作方、非协议制定方，不写入协议生态表〔B〕；MTO 仍按框架处理，不作互通标准或对客承诺〔B/C〕。

---

## 五、GEO → MTO 升级路径（递进叠加，不是版本升级）

> **关系再确认**：GEO = 入场资格（被 AI 推荐），MTO = 成交资格（被机器直接购买）。二者是**由「被推荐」到「被成交」的资格叠加**，不是版本升级、不是替代。没有 GEO 推荐位机器看不到你；没有 MTO 证据链机器不敢买你。〔B〕

### 5.1 与 L1–L4 的四层对应

| 阶段 | 时间 | MTO 层 | 主目标 | 可交付里程碑 | 成熟度 / 证据 |
|---|---|---|---|---|---|
| 短期 | 0–12 月 | L1 + L2 | GEO 打底为表、证据链与机器可读为里，同步推进 | ① 证据台账上线（接口 1/3）② 字段标准 + JSON-LD + `llms.txt` ③ 七态状态机 + 策略哈希（接口 2/4）④ Agent Card 规范落地（接口 5/6） | L1/L2「可做」〔B/C〕；GEO 打底〔报告〕 |
| 中期 | 12–36 月 | L3 | 信任量化试点，可控环境验证 | ① 指标定义 + 抽检口径 ② 试点对照：证据链是否提升机器采信 ③ `confidence` 仅在试点内计算，**不对外承诺分数** | L3 实验性、未经真实交易验证〔B/C〕 |
| 长期 | 36 月+ | L4 | 机器可调用执行闭环 | ① 协议适配层多协议齐备 ② 授权支付 + 统一存证 ③ 跨协议互认的执行闭环 | L4「标准碎片化」〔B〕〔战略推演〕 |

### 5.2 升级路径图

```mermaid
flowchart LR
    GEO["GEO 入场资格<br/>被 AI 推荐"] -->|资格叠加| M1["L1 证据链<br/>找到你"]
    M1 --> M2["L2 机器可读<br/>读懂你"]
    M2 --> M3["L3 信任量化<br/>验证你（实验性）"]
    M3 --> M4["L4 协议与执行<br/>安全交易"]
    M4 --> MTO["MTO 成交资格<br/>被机器直接购买"]
```

> 纪律：L1 最重要也最易被跳过，**顺序不可跳**。〔B〕预算建议 40/20/20/20（L1/L2/GEO/其他）为框架建议、非实证，仅作内部参考。〔C〕

---

## 六、四方接入可行性（国内三厂 + 海外入口型玩家微软）

> **口径**：四方 = 国内三厂（阿里 / 腾讯 / 字节）+ 海外入口型玩家微软。微软是**入口型合作方、非协议制定方**——无自研协议，靠采用 ACP/MCP、加入 UCP Tech Council 站队；不写入第三章协议生态表、不作为独立协议。〔B，行业核实〕第七章「三厂对接」特指国内三厂落地样板，微软作为入口验证案例计入本章。判据来自调研报告第四章；效率 / 规模数据多为平台口径、待核，不作事实化引用。〔B/C〕

| 厂 | 可对接点 | 门槛 | 限制 / 风险 | 建议接入位 | 证据等级 |
|---|---|---|---|---|---|
| 阿里 | 千问第三方 Agent/Skill 开放（2026-06，肯德基首接）；Accio Work A2A 智能贸易网络；1688 UTP 六动作；支付宝 ACT | Agent Card 对齐 A2A 1.0.0；入驻千问 Skill 生态；UTP 六动作适配 | 多项效率数据平台口径待核；A2A 网络采购侧 Agent 密度不一；闭环强也意味着平台规则话语权强 | 优先：A2A 网络 + MCP + ACT（交易/授权侧对标样板） | 〔B/C〕 |
| 腾讯 | 微信 AI 生态开放接入（2026-06，京东首批内测）；元宝 + 京东；微信支付「AI 专属卡」 | 第三方接入刚起步，多为内测名额；需按微信生态规则 | 协议层话语权较弱；AI 专属卡仅满足「资金隔离 + 授权可撤回」两条，**意图存证需平台侧补齐** | 次优先：入口 + 授权合规样板；用本平台存证层补其意图存证缺口 | 〔B〕 |
| 字节 | 扣子 Coze 3.0 行业技能包；豆包 / 抖音商城交易链路 | 以 Skill 包 / 流量合作为主 | **缺自有智能体支付协议层**、履约弱、支付需跳转、未闭环；豆包仍停在「辅助支付第一阶段」 | 仅作发现 / 流量入口，**不作为交易执行闭环** | 〔B〕 |
| 微软 | Copilot Checkout（ACP）、Dynamics 365 Commerce MCP Server（MCP）、UCP Tech Council、Mastercard Agent Pay 合作方；入口覆盖 Copilot / Excel / Edge / Dynamics 365 | 作为入口型合作方，走既有 Adapter 即可，**零新增 Adapter**（见 4.7）；无需新建协议适配 | **无自研协议**、协议层话语权外部化，能力依赖对 ACP/MCP/UCP 的适配；Copilot Checkout 为美国场景〔B〕；「194% 提升」〔C 平台口径待核〕、MCP 捐赠 AAIF〔C 待核〕均不写成事实 | 入口验证样板：用于验证星型收敛「后来大入口零新增适配」；**不写入协议生态表、不作协议制定方** | 〔A 微软官方博客 / B 行业媒体、追踪报告〕 |

> 战略推演：国内三厂分别卡住「交易协议」「入口与合规」「流量与交互」，微软则以**入口 + 生态站队**补上「入口极强、协议外部化」一角。统一平台不应站队任何一方，而应以 UIM + Adapter 封装为可插拔接入：**阿里做交易对标、腾讯做合规对标、字节做流量入口、微软做零新增 Adapter 的入口验证**。〔B〕〔战略推演〕

---

## 七、分阶段路线图与 MVP 范围

### 7.1 三阶段路线图

| 阶段 | 周期 | 交付重点 | 退出判据 |
|---|---|---|---|
| 阶段一：底座 | 0–6 月 | L1/L2 + 统一接口 + MCP/A2A 两个 Adapter + 七态状态机 + 策略哈希 | 证据台账可核验、接口 1–8/15 可用、试点数据可回溯 |
| 阶段二：闭环 | 6–18 月 | 授权支付层（Mandate）+ 存证审计层 + UCP/ACT 按地区接入 + 三厂对接 | 完成至少一条端到端可核验采购闭环（试点） |
| 阶段三：扩张 | 18–36 月 | L3 信任量化试点 + ACP/AP2/更多 Adapter + 跨协议互认 | 多协议可选接入、信任量化有对照结论 |

### 7.2 MVP 范围（首发必做）

**MVP 做（P0）**：
- 信源治理层：证据台账、七态状态机、策略哈希（接口 1/2/3/4/15）。
- 机器可读层：字段标准、JSON-LD、`llms.txt`、Agent Card 规范（接口 5/6）。
- Agent 协同层：采购意图 + 能力协商（接口 7/8）。
- 协议适配层：UIM 骨架 + MCP / A2A 两个 Adapter（接口 9/10）。
- 存证审计层最小集：统一存证格式 + 写入/查询（接口 14/15，内部试点）。

**MVP 不做（明确排除）**：
- ❌ L3 信任量化对外评分（未验证，实验性）。
- ❌ 真实资金流与支付通道（授权支付层只建 Mandate 结构，接口 11 出 `token` 但**不接任何支付通道**）。
- ❌ UCP 商务执行全量接入（地区限制美/加/澳，仅保留 Adapter 骨架与地区开关）。
- ❌ 多协议全量适配（首发仅 MCP + A2A）。
- ❌ 对客使用「MTO」品牌名。
- ❌ 存证上链（仅摘要锚点，完整凭证 / 敏感身份 / 业务原文不上链）。〔B〕

### 7.3 范围分层（按预算/时间裁剪）

| 档 | 内容 | 裁剪影响 |
|---|---|---|
| 首发必做 | 上节 MVP 的 P0 全部 | 不可裁，裁则平台不成立 |
| 首发可做（P1） | 授权支付 Mandate 结构（接口 11）、UCP/ACT Adapter 骨架、开发者门户静态页、监管报送六字段预留 | 时间紧可延至阶段二，不影响试点闭环 |
| 上线后迭代（P2） | L3 信任量化、ACP/AP2 全量 Adapter、跨协议互认、三厂深度对接 | 不影响首发上线 |

> **预算或时间不足时**：砍「首发可做（P1）」与「上线后迭代（P2）」，保留 P0 即可上线一个「可核验的采购意图 + 能力协商 + 存证」试点平台。

---


## 八、风险与合规

| 风险 | 说明 | 等级 | 缓解措施 | 证据 |
|---|---|---|---|---|
| 标准碎片化 | 约 12 份协议并立、三路线互不兼容、互认缺失 | 高 | UIM + Adapter 星型收敛，新增协议只写一个 Adapter；能力协商取交集 | 〔C〕 |
| MTO 未验证 | 非标准、L3 未经真实交易验证、白皮书有立场关联 | 高 | 内部按「框架试点」，L3 不对外承诺；做立场披露 | 〔B/C〕 |
| UCP 地区限制 | 仅美/加/澳，限参与商家与商品 | 高 | Adapter 地区开关默认关闭；严禁「接入 UCP 即得全球流量」表述 | 〔A〕 |
| 数据合规 | 完整凭证 / 敏感身份 / 业务原文不应上链；数据多为平台口径 | 中高 | 链上仅摘要与证据引用；对外数据一律标注待核；GEO 350 亿/37 亿并列 | 〔B/C〕 |
| 责任归属 | Agent 越权、错误采购、争议责任不清 | 高 | 坚持 Merchant of Record 归商家、Agent 仅准备权；三层 Mandate 隔离 Token、授权可撤回；监管六字段预留 | 〔A/B〕 |
| 对客用词红线 | 把 MTO 写成标准 / 商业承诺 | 高 | 对客只讲「可核验的证据与互认能力」；MTO 仅内部底座 | 〔B/C〕 |
| MCP 治理待核 | 「捐赠 AAIF」未取得官方页 | 中 | 不据此做架构假设，按发布事实（版本页 2026-07-28）设计 | 〔A/C〕 |

> 监管报送六字段（建议口径）：智能体标识、模型服务商标识、授权类型、交易金额、商户类别码、风控决策结果。〔B〕已在接口 14 `regulator_fields` 预留。

---

## 九、决策点清单（需用户拍板）

**决策点 1：对客是否使用「MTO」品牌名**

- **推荐选项**：❌ 不使用。MTO 仅作**内部方法论底座**，对客统一表述为「**可核验的证据与互认能力**」。
- 理由：MTO 非国际标准、非 Google 官方协议、未经真实交易验证，且白皮书整理者与框架存在立场关联；对外使用会带来承诺风险与背书风险。〔B/C〕
- 备选（不推荐）：对客使用 MTO 品牌名——须额外做免责声明与立场披露，且不得表述为标准或承诺。

**决策点 2：试点选「国内信源治理 + MCP 打底」还是「先接某一家 A2A 网络」**

- **推荐选项**：✅ **先做国内信源治理（MTO L1/L2）+ MCP Server 打底**。
- 理由：该路径不依赖外部协议互认、不触碰地区限制、起量稳，且是其余一切能力的底座（L1 顺序不可跳）；A2A 网络采购侧 Agent 密度不一、约定层仍缺失，过早绑定受生态约束。〔B〕
- 备选（不推荐）：先接某一家 A2A 网络（如 Accio Work）——起量快但受协议生态与对方规则约束，建议作为阶段二能力扩展。

> 补充待用户确认（来自调研报告交付附注）：统一平台**目标地区与行业**（决定按哪一地区协议矩阵接入；若含美/加/澳可评估 UCP，否则优先 ACT/APOP/A2P2 国内协议）。

---

## 十、养护与迭代说明（交付后维护）

| 养护对象 | 触发条件 | 操作 | 责任与纪律 |
|---|---|---|---|
| 协议 Adapter | 协议版本升级（如 UCP 按日期版本、A2A 1.0.x） | 新增/更新 Adapter，登记入接口 9 注册表，跑映射回归 | 不得改 UIM 语义；变更走 v2；标注证据等级 |
| 证据台账 | 证据签发方 / 有效期变更 | 更新 `source_uri`/`valid_until`，重新核验并生成新 `policy_hash` | 保留历史哈希，可回溯 |
| 七态策略 | 核验规则调整 | 冻结新 `policy_version`，接口 4 留快照 | 旧哈希不删除；「不知道不伪装成零」纪律不变 |
| 三厂接入矩阵 | 生态开放政策变化 | 更新第六章接入表与门槛 / 限制 | 平台口径数据持续标注待核 |
| 数据口径表 | 新增对外数据 | 一律标注平台/媒体口径、待核；GEO 350/37 亿并列 | 不作事实化改写 |
| 用词审查 | 新增对客文案 / 原型文案 | 检查是否出现「MTO 标准」「国际协议」等表述 | 对客只用「可核验的证据与互认能力」 |

---

## 十一、技术栈与托管（含选型理由）

| 项 | 选择 | 理由 |
|---|---|---|
| 后端框架 | TypeScript + Node.js（NestJS / Fastify） | JSON 对象映射与多协议 Adapter 开发效率高；MCP/A2A 生态 SDK 多为 TS/JS，接入成本低 |
| UIM Schema | JSON Schema + TypeScript 类型单一来源 | 一次定义、前后端与 Adapter 共用，是接口冻结的技术保障 |
| 存储 | PostgreSQL（证据台账 / 订单 / 存证结构化字段）+ 对象存储（原始凭证） | 结构化查询与审计友好；原始凭证 / 敏感身份单独隔离，满足「不上链」纪律〔B〕 |
| 鉴权与身份 | OAuth 2.0 + RFC 9421 请求签名（UCP 身份规范） | 对齐 UCP 身份层；agentic 角色按潜在攻击者处理〔A/B〕 |
| 开发者门户（对应 HTML 原型） | 静态站 + 文档站结构（左侧多级目录 + 搜索 + 稳定 URL） | 原型的转化动作是「让合作方看懂并调通接口」，文档站形态最贴合 |
| 托管 | CloudBase（云函数 + 数据库 + 静态托管一体）；代码托管 CNB / GitHub | 需后端数据与鉴权，非纯静态；CloudBase 一体降低运维面 |

**目录结构约定（全队照此落文件）**：

```
src/
├── adapters/        # 各协议 Adapter（ucp/acp/act/ap2/a2a/mcp），每个含双向映射
├── uim/             # UIM Schema 与 TypeScript 类型（单一来源）
├── modules/
│   ├── evidence/    # 信源治理层：证据台账、七态状态机、策略哈希
│   ├── readability/ # 机器可读层：字段标准、JSON-LD、llms.txt
│   ├── agent/       # Agent 协同层：Agent Card、意图、协商
│   ├── mandate/     # 授权支付层：三层 Mandate、隔离 Token
│   └── attestation/ # 存证审计层：统一格式、摘要锚点
├── api/             # 接口实现，路径与本文第 3 节一一对应
├── portal/          # 开发者门户静态页（对应 HTML 原型）
├── config/          # 地区 / 协议开关、环境变量名（不写值）
└── lib/             # 工具函数
public/              # robots.txt / sitemap.xml / favicon
```

---

## 十二、转化路径与摩擦点削减

**核心动作**：采购方 Agent 完成一笔可核验、可授权、可存证的采购下单。最短路径：

`发现 Agent Card（接口6）→ 提交采购意图（接口7）→ 证据核验七态（接口2）→ 能力协商（接口8）→ 授权 Mandate（接口11）→ 下单（接口12）→ 存证（接口14）`

| 步骤 | 摩擦点 | 削减建议 |
|---|---|---|
| 发现 | 采购方不知平台有哪些 Agent / 能力 | 接口 9 能力矩阵公开可查；`llms.txt` + JSON-LD 让机器自动发现 |
| 意图提交 | 字段多、格式不符反复失败 | 提供 UIM Schema 示例与校验器；`items`/`constraints` 允许选填渐进补全 |
| 证据核验 | 大量 `unknown`/`missing_input` 卡住流程 | 七态明确提示缺口字段，`422` 返回 `reasons`，引导补齐而非静默拒绝 |
| 能力协商 | 双方能力不匹配导致下单失败 | 接口 8 返回交集 + 可降级 `adapter_id`，支持能力降级不中断 |
| 授权 | 最终确认环节担心越权 | 三层 Mandate + 隔离 Token + 授权可撤回；最终确认在可信 UI 完成〔A〕 |
| 下单 / 存证 | 下单后无法证明过程可信 | 接口 14/15 统一存证 + 策略哈希回执，让「这单为什么可信」可独立验证 |

> 原则：每一步都服务「可核验成交」这一个转化动作；不放与成交无关的营销性页面 / 字段。

---

## 范围建议（砍到哪层能上线）

砍掉「首发可做（P1）」与「上线后迭代（P2）」，仅保留 P0（信源治理 + 机器可读 + MCP/A2A 适配 + 采购意图/协商 + 存证最小集），即可上线一个「可核验的采购试点平台」；授权支付只留 Mandate 结构不接资金、UCP 只留地区开关骨架，均不影响上线。

## 最大风险（一句话）

最大风险是把未经真实交易验证、且存在立场关联的 MTO 框架当成已落地标准对客承诺，或过早绑定地区受限 / 互认未成的协议导致返工——必须以「内部底座 + 协议中立试点」对冲。

## 需要用户拍板的 1–3 个决策

1. **对客是否使用「MTO」品牌名** —— 推荐：不使用，仅内部方法论底座，对客讲「可核验的证据与互认能力」。
2. **试点选「国内信源治理 + MCP 打底」还是「先接某一家 A2A 网络」** —— 推荐：先做国内信源治理（L1/L2）+ MCP 打底，A2A 作为阶段二扩展。
3. **统一平台目标地区与行业** —— 请明确（决定协议矩阵：含美/加/澳可评估 UCP，否则优先 ACT/APOP/A2P2 国内协议）。
