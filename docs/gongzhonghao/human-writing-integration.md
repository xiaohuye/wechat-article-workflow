# human-writing（活人感写作）接入记录

- 来源：[KKKKhazix/human-writing](https://github.com/KKKKhazix/human-writing) v1.1.0，MIT 协议，2026-08-05 裁剪引入。
- 原文存档：`docs/gongzhonghao/human-writing-source/`（SKILL.md、forum-prose.md、reality.md、revision.md、check_prose.py、LICENSE）。check_prose.py 仅作参考实现留档，线上检测统一走 `scripts/check_ai_flavor.py`。
- 定位：这是一个"写作流程" Skill（材料门槛 → 说话位置 → 句子韵律 → 改稿遍），与 Humanizer（纯检测器）互补。**不安装为独立 Skill**，规则吸收进本项目的 workflow 文档，避免与节点契约双轨。
- 维护规则同 ai-flavor-patterns.md：改规则先改文档，再同步脚本；连续 2 篇误报即降级并记录。

## 冲突裁决（先读）

1. **翻案腔「不是A而是B」**：human-writing 按修辞动作全禁（含"你以为…其实""回头才发现"等变形）。本账号裁决：**正文收紧到 ≤2 处**（2026-07-09 校准值为 ≤4，依据已发布 4/7 篇在用；human-writing 的动作级论证成立，下调但不归零），优先正面下判断；**标题与 share-quote 金句豁免**——style-guide 的标题公式（"你以为是A，其实是B"）和 share-quote 卡片依赖此结构，且标题不进 draft 检测。变形句式（你以为…其实／回头才发现／A不重要重要的是B）进 B 类 WARN 人工裁决，不按字面硬杀。
2. **冒号**：human-writing 只允许冒号引出直接原话。本账号裁决：**只管行文正文**；固定模块（CTA"评论区聊聊："、"**数据来源**："、签名）和标题（允许 1 个冒号）豁免。脚本不查冒号，归 C 类人工。
3. **金句与「」**：human-writing 警告 `「」` 自造短语过密。沿用 Humanizer 裁决 1：保留恰好 1 句设计金句（blockquote 豁免）；正文 `「」` 短语密度进 B 类 WARN。
4. **结尾**：human-writing 禁末段总结与时代大词。裁决：固定 CTA+签名模块豁免；"删最后两段再读"测试和结尾大词检查进改稿遍（review 模板）与 C 类人工。

## 采纳去向一览

| human-writing 内容 | 落点 |
|---|---|
| 材料计数门槛（≥1200 字需 ≥5 件带出处材料） | `quality-gates.md` → Before Drafting |
| 新闻/产品状态分级（已开放/邀请测试/宣布即将/愿景/猜测） | `quality-gates.md` → Fact Check |
| 先后≠因果≠动机 | `quality-gates.md` → Fact Check |
| 句子级韵律（主干先出现、连词减半、名词化还原、长短句高低差、该重复就重复） | `style-guide.md` → Sentence-Level Rhythm |
| 读者问题推进引擎（五种自然推进关系、不用路标 bridging、分类不能代替文章） | `style-guide.md` → Reader-Question Advancement（2026-08-05 第二轮补入） |
| 改稿遍（换模型测试、压缩试验、逐段材料出处、结尾测试、冷读五问） | `templates/review-package.md` → Prose revision pass（冷读五问第二轮补入） |
| "换一个模型也能原样写出来"测试 | `quality-gates.md` → Human Originality Check + review 模板（第二轮补入） |
| 材料五类身份（直接证明/自述/旁人回忆/推断/未知） | `quality-gates.md` → Fact Check（第二轮补入） |
| 硬停词（说白了/说穿了/先说结论）、黑话清单 | `ai-flavor-patterns.md` A1 + `check_ai_flavor.py` |
| 翻案变形、名词化、连词密度、句长变异系数、重定语句、借喻混场、段首重复、「」密度、同构排比、抒情词 | `ai-flavor-patterns.md` B 类 + `check_ai_flavor.py`（排比与抒情词第二轮补入） |
| 冒号行文限制、结尾大词、材料出处逐段标注 | `ai-flavor-patterns.md` C 类人工 |

## 不引入（记录原因）

| 内容 | 原因 |
|---|---|
| fiction.md（虚构写作规则） | 账号不写虚构 |
| formats.md（口播/演讲/诗歌） | 无此交付形态 |
| "追问用户三个问题／交短答"流程 | 与 source-led intake + research package 节点重叠 |
| 安装为 Skill（.codex/.claude skills） | 与节点契约双轨会打架；规则已吸收 |
| check_prose.py 直接上线 | 与 check_ai_flavor.py 输出格式（id/count 供 final_score.py 复用）不兼容，检测项已移植 |
| 短句排队 / 单句段占比检测（check_prose short_streak、≥75% 单句段报警） | 与账号 Opening Rhythm 基准冲突——新闻驱动稿开头就是 1-2 句短段堆叠，会系统性误报 |
| 说话位置五问整体照搬 | 第 1-4 问与 Author Presence（trigger / author path / concrete objects / judgment）重叠；第 5 问"读者下一段会追问什么"单独采纳为 Reader-Question Advancement |
| 论坛服装与假细节规则（烟头、啤酒、凌晨三点式装饰细节） | 被 Human Originality Rule 的禁编造亲历 + A3 模糊归因覆盖，账号不写论坛体小说 |
| 顺势接话、白话古意、幽默降格、三种默认走法 | forum-prose.md 的进阶文体层；账号已有固定开头节奏与 CTA 模块，先观察前两项规则收益，暂不引入避免规则过载 |
