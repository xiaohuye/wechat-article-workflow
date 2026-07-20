# 快速开始指南

本指南帮助你在 30 分钟内运行第一篇文章的完整流程。

## 前置准备

### 1. 环境要求

- **Python 3.8+**
- **Git**（可选，用于版本管理）
- **Claude Code / Claude API**（推荐）或其他 LLM

### 2. 安装依赖

```bash
# 进入项目目录
cd wechat-article-workflow-template

# 安装 Python 依赖
pip install -r requirements.txt
```

**requirements.txt 包含：**
- `markdown` - Markdown 解析
- `beautifulsoup4` - HTML 验证
- `jieba` - 中文分词（AI 味检测用）
- `requests` - 可选，用于新闻源抓取

## 第一步：配置你的风格档案

在开始第一篇文章前，必须完成以下配置：

### 1.1 定义账号定位

编辑 `docs/style-guide.md`：

```markdown
## 你的账号定位

- **内容方向**: [填写，如：AI 工具评测 / 产品设计方法 / 前端技术深度]
- **目标读者**: [填写，如：产品经理 / 独立开发者 / 设计师]
- **差异化角度**: [填写，如：机制解读 / 实战教程 / 反常识观察]
- **更新频率**: [填写，如：每周 1-2 篇]

## 固定签名

每篇文章结尾使用相同的一句话介绍：

```
[你的名字/昵称]，[你的身份]，[你的特点]。
```

**示例：**
- 我是张三，独立开发者，每天写一个小工具。
- 我是李四，前端架构师，专注性能优化。
```

### 1.2 选择写作风格

在 `docs/style-guide.md` 中填写：

```markdown
## 你的默认写作风格

- **开篇方式**: [数据先行 / 场景切入 / 问题引导]
- **作者在场度**: [强个人叙事 / 客观分析 / 混合]
- **句式节奏**: [短句密集 / 长短交错 / 偏长句]
- **专业度**: [偏技术术语 / 平衡 / 偏通俗解释]
```

### 1.3 定义禁用词表

根据你的领域和读者，定义你自己的 AI 味禁用词：

```markdown
## 你的禁用词表（AI 味黑名单）

**通用禁用：**
- "在这个时代"
- "赋能"
- "值得我们深思"
- "底层逻辑"（除非真的展示机制）

**你的领域特定禁用：**
- [根据你的领域添加]
- [例如技术类："优雅的解决方案"（过度使用时）]
- [例如商业类："降维打击"（滥用时）]
```

### 1.4 配置新闻源（可选）

如果你使用 `news-discovery` 模式，需要配置新闻源。

**选项 A：使用 AI HOT（中文 AI 资讯）**

如果你的内容方向是 AI/LLM，可以直接使用已集成的 AI HOT：

```markdown
# 在 CLAUDE.md 中已配置
intake mode: news-discovery
news source: AI HOT (aihot.virxact.com)
command: /aihot
```

**选项 B：配置 RSS 订阅**

见 `docs/integration-guides/rss-integration.md`

**选项 C：手动提供素材（source-led 模式）**

跳过自动抓取，每次开始时手动提供链接/PDF/笔记：

```markdown
# 在 CLAUDE.md 中配置
intake mode: source-led
reason: 内容主要来自用户推荐和垂直社群，无通用抓取源
```

## 第二步：理解流程节点

在开始前，快速浏览 `examples/sample-article/` 理解每个节点的产物：

```bash
examples/sample-article/
├── topic-candidate.md          # 选题评分 + HKR + 饱和度检索
├── article-package.md          # trigger + 作者路径 + 具体对象
├── draft.md                    # 草稿（带边写边检）
├── review.md                   # 8 维评审 + 冻结声明
├── title-strategy.md           # 标题策略包
├── title-acceptance.md         # 独立验收
├── final-article-package.md    # 终稿包
└── upload-ready/               # 发布交付文件
    ├── README.md
    ├── final-article.md
    ├── final-article-wechat.html
    └── [封面图片]
```

**关键理解：**
- 每个 `.md` 文件是一个节点的产物
- 产物格式在 `templates/` 中定义
- 通过标准在 `docs/quality-gates.md` 中定义

## 第三步：运行第一篇文章

### 3.1 创建文章目录

```bash
# 在 articles/ 下创建新文章目录
mkdir -p articles/my-first-article
```

### 3.2 选题阶段

**如果使用 news-discovery 模式：**

在 Claude Code 中运行：
```
/aihot  # 或你配置的其他新闻源命令
```

查看返回的资讯列表，选择一个感兴趣的话题。

**如果使用 source-led 模式：**

直接告诉 Claude：
```
我想写一篇关于 [话题] 的文章，素材来源：
- [链接 1]
- [PDF / 笔记 / 录音稿]

intake 模式：source-led
跳过 AI HOT 原因：素材已由用户提供
```

### 3.3 创建选题候选

使用模板 `templates/article-package.md`，填写：

```markdown
Topic: [你的话题]

Intake mode: news-discovery / source-led

Source cluster:
- title: [来源标题]
- url: [链接]
- date: [日期]

HKR score:
- Hook (钩子/吸引力): [1-10]
- Knowledge (知识增量): [1-10]  
- Resonance (共鸣): [1-10]

Saturation evidence: 
- 微信搜一搜: [N] 条 (检索日期: 2026-XX-XX)
- 知乎: [N] 条
- 36氪/垂直媒体: [N] 条

Suggested action: write / watch / reject
```

**重要：饱和度检索必须执行**

运行三通道检索，记录结果和日期。如果某个通道不可用，记录原因：

```markdown
Saturation evidence:
- 微信搜一搜: 3 条 (2026-07-20)
- 知乎: 0 条（已验证通道可用，确实无讨论）
- 36氪: 1 条
```

### 3.4 研究和起草

告诉 Claude：
```
基于这个选题，帮我：
1. 创建 research package（包含不确定性标注）
2. 创建 article package（必须包含：trigger / 作者路径 / 具体对象 / 来源摩擦 / 反面论点）
3. 开始起草

注意：
- 每写完一节运行 `python scripts/check_ai_flavor.py <section> --strict`
- A 类 FAIL 必须立即修复才能继续下一节
```

### 3.5 内容评审（关键门）

**重要：必须在新的 Claude 会话中执行**

打开新的 Claude Code 会话，提供：
- 草稿文件路径
- 原始素材全文（用于事实核查）
- `docs/quality-gates.md` 的评审标准

让 Claude 执行 8 维评审并生成 `review.md`：

```markdown
Gate decision: pass / revise / reject
Overall score: [分数]/100
Claim status: frozen
Approved Claims:
- [声明 1 + 来源]
- [声明 2 + 来源]
Do-not-overclaim:
- [不可过度声称的边界]
Must fix:
- [必须修复的问题]
```

**通过标准：**
- Overall ≥ 85
- 所有 Must fix 已解决
- Claim status: frozen

### 3.6 标题策略和验收

**生成标题策略：**
```
基于冻结的 Approved Claims，生成 title-strategy.md：
- 4 个稳健准确型
- 4 个点击导向型
- 3 个专业权威型
- 3 个数据关键词型（仅当有证据时）
- 2 个长效型

推荐标题必须通过硬要求：
- 命名主体（公司/产品/人物）
- 具体数字（如果故事有）
- 冲突/反转/悬念
```

**独立验收（新会话）：**

再打开一个新的 Claude 会话，让它评审推荐的标题：

```
阅读 title-strategy.md 和 review.md，验证推荐标题：
- 是否匹配 Approved Claims
- 是否违反 Do-not-overclaim
- 是否通过硬要求（主体/数字/冲突）
- 长度是否 ≤30 字

输出 title-acceptance.md，决策：pass / fail
```

### 3.7 创建终稿包和交付文件

通过标题验收后：

```bash
# 创建终稿包
# 复制验收通过的标题到 final-article-package.md

# 创建交付目录
mkdir articles/my-first-article/upload-ready

# 生成富文本布局（默认 HTML）
python scripts/gzh-tools/generate_html.py articles/my-first-article/final-article.md

# 验证 HTML
python scripts/gzh-tools/validate_gzh_html.py articles/my-first-article/upload-ready/final-article-wechat.html

# 生成预览页
python scripts/gzh-tools/wrap_preview.py articles/my-first-article/upload-ready/final-article-wechat.html
```

### 3.8 视觉设计

让 Claude 提案 2 个封面设计方向，你选择后生成：

```
文章核心冲突：[你的冲突]

请提案 2 个封面设计方向：
- 方案 A：[最直观的可视化]
- 方案 B：[最贴合标题结构的]

我选择方案 [A/B]，请生成：
- 主封面：1890x810px (21:9)
- 分享封面：1080x1080px (1:1)
- 金句分享卡：1080x1080px (1:1)
```

### 3.9 最终检查

```bash
# 运行完整检查
python scripts/check_article_package.ps1 -Slug my-first-article

# 检查 upload-ready/ 文件清单
ls articles/my-first-article/upload-ready/

# 必须包含：
# - README.md（含朋友圈文案）
# - final-article.md
# - final-article-wechat.html + 预览页
# - 01-cover-main-upload-21x9.png
# - 02-cover-share-upload-1x1.png
# - 03-share-quote-card-1x1.png
```

### 3.10 发布

1. 打开 `final-article-wechat_预览.html`
2. 点击右上角「复制到公众号」
3. 到公众号编辑器 Ctrl+V
4. 上传封面图片
5. 发布（建议时间：11:00）

### 3.11 数据回填

**D+1（发布后第一天）：**

```bash
python scripts/backfill_publish_log.py my-first-article \
  --reads 150 \
  --likes 8 \
  --shares 3 \
  --source 会话 \
  --recommend 1
```

**D+7（发布后第七天）：**

```bash
python scripts/backfill_publish_log.py my-first-article \
  --reads 203 \
  --update-only
```

## 第四步：复盘和调整

完成第一篇后，回答以下问题：

### 哪些环节耗时最长？
- [ ] 选题和研究
- [ ] 起草
- [ ] 内容评审
- [ ] 标题策略
- [ ] 视觉设计
- [ ] 排版和检查

### 哪些检查点感觉繁琐？
- [ ] 饱和度三通道检索
- [ ] 边写边检 AI 味
- [ ] 新会话做内容评审
- [ ] 独立标题验收
- [ ] HTML 验证

### 调整建议

**如果"起草"耗时长：**
- 在 article package 阶段多花时间理清思路
- 增加"作者路径"的具体观察

**如果"内容评审"反复不通过：**
- 检查是否真的收集了 trigger/作者路径/具体对象
- 检查是否标注了来源摩擦和不确定性

**如果"标题验收"总是 fail：**
- 回到 style-guide.md，重新理解硬要求
- 对比 examples/sample-article/ 看合格标题的特征

**如果觉得流程太重：**
- 可以简化，但不要跳过关键门：
  - 冻结声明（防止标题脱离正文）
  - 独立评审（防止自我欺骗）
  - 数据回填（防止感觉良好）

## 常见第一次错误

### ❌ 错误 1：跳过饱和度检索
**后果：**写完才发现这个话题已经被 10 篇文章覆盖

**正确做法：**选题阶段必须完成三通道检索，记录证据

### ❌ 错误 2：在同一会话中写作和评审
**后果：**评审系统性偏软，发布后才发现逻辑漏洞

**正确做法：**新会话或 Agent 工具执行评审

### ❌ 错误 3：标题策略时编造数字
**后果：**标题验收 fail，且损害可信度

**正确做法：**如果正文没有数字，就不要在标题中创造数字

### ❌ 错误 4：把草稿文件放进 upload-ready/
**后果：**交付包混乱，后续难以维护

**正确做法：**upload-ready/ 只放发布文件，过程文件留在上级目录

### ❌ 错误 5：发布后忘记回填数据
**后果：**无法用真实反馈迭代规则

**正确做法：**在日历上设置 D+1 和 D+7 提醒

## 下一步

完成第一篇后：

1. **阅读** [CUSTOMIZATION.md](CUSTOMIZATION.md) - 学习如何适配到你的场景
2. **执行** 第 2-5 篇文章 - 在实践中调整流程
3. **分析** 前 5 篇的数据 - 运行 `python scripts/publish_stats.py`
4. **迭代** 你的规则 - 根据数据更新 style-guide.md

## 需要帮助？

- **GitHub Issues**: 报告 bug 或提问
- **Discussions**: 分享你的适配经验
- **FAQ**: 查看 [FAQ.md](FAQ.md)
