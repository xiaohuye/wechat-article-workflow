# 如何定制这套流程

本文档说明如何将这套通用流程适配到你自己的场景。

## 核心定制点

### 1. 定义你的账号声音

**必须填写**: `docs/style-guide.md`

```markdown
## 你的账号定位
- 内容方向: [AI工具 / 产品设计 / 前端技术 / ...]
- 目标读者: [产品经理 / 独立开发者 / ...]
- 差异化角度: [机制解读 / 实战教程 / ...]

## 固定签名
[你的名字]，[你的身份]，[你的特点]。

## 你的禁用词表
- [你的领域特定陈词滥调]
```

### 2. 配置新闻源

**必须选择**: intake 模式

**选项 A: news-discovery 模式**

如果你的内容方向有明确的信息源：

- AI 领域：使用已集成的 AI HOT（`/aihot`）
- 其他领域：配置 RSS / API / 手动筛选

见 `docs/source-ingestion.md` 详细步骤。

**选项 B: source-led 模式**

如果你的内容主要来自用户推荐、社群讨论：

```markdown
# 在 CLAUDE.md 中声明
intake mode: source-led
reason: 内容来自私域推荐，无通用抓取源
```

### 3. 调整饱和度检索通道

**必须配置 3 个检索通道**

默认（中文公众号）：
1. 微信搜一搜（必选）
2. 知乎
3. 36氪/钛媒体

**你的通道（根据领域修改）：**

| 领域 | 通道 1 | 通道 2 | 通道 3 |
|---|---|---|---|
| 设计 | 微信搜一搜 | 站酷 | 优设 |
| 技术 | 微信搜一搜 | 掘金 | V2EX |
| 产品 | 微信搜一搜 | 知乎 | 人人都是产品经理 |
| 教育 | 微信搜一搜 | 知乎 | 芥末堆 |

### 4. 调整 HKR 权重

**默认权重**：
- Hook (钩子): 30%
- Knowledge (知识增量): 40%
- Resonance (共鸣): 30%

**如何调整**：

根据你的内容类型：

```python
# 科技新闻类
WEIGHTS = {
    'hook': 0.40,      # 时效性更重要
    'knowledge': 0.35,
    'resonance': 0.25
}

# 深度教程类
WEIGHTS = {
    'hook': 0.20,
    'knowledge': 0.50,  # 知识密度最重要
    'resonance': 0.30
}

# 观点评论类
WEIGHTS = {
    'hook': 0.35,
    'knowledge': 0.25,
    'resonance': 0.40   # 共鸣最重要
}
```

**测试方法**：
- 前 10 篇用默认权重
- 运行 `python scripts/publish_stats.py --hkr-analysis`
- 看哪个维度和实际阅读量相关性最强
- 调整权重

### 5. 自定义 AI 味检测规则

**文件**: `scripts/check_ai_flavor.py`

```python
# 1. 添加你的领域禁用词
FORBIDDEN_PHRASES = [
    "在这个时代",
    "赋能",
    # 添加你的：
    "降维打击",  # 商业领域滥用
    "优雅的解决方案",  # 技术领域滥用
]

# 2. 调整长句阈值
LONG_SENTENCE_THRESHOLD = 40  # 字
# 学术风格：改为 50
# 短句风格：改为 30

# 3. 调整严格度
MAX_LONG_SENTENCES = 25  # 全文
# 更严格：15
# 更宽松：35
```

### 6. 修改标题长度限制

**默认**: 30 字（移动端单行）

**如果你想修改**：

在 `docs/style-guide.md` 和 `docs/quality-gates.md` 中同步修改：

```markdown
## 标题长度
- 默认上限: 30 字
- 原因: 移动端单行显示
- 例外: [如果你有数据支持更长标题，在这里记录]
```

**测试你的长度**：
- 前 10 篇严格执行 30 字
- 分析不同长度的打开率
- 根据数据决定是否调整

### 7. 简化质量门（可选）

**最小可行质量门**：

```text
研究 → 草稿 → 内容评审（冻结声明）→ 标题验收 → 发布 → 数据回填
```

**可省略**（风险自负）：
- 边写边检 AI 味 → 改为全文检查一次
- 独立标题验收 → 改为同会话自查（会偏软）
- 饱和度三通道 → 改为单通道快速检索

**不建议省略**：
- ❌ 冻结 Approved Claims（否则标题脱离正文）
- ❌ 数据回填（否则无法验证规则）
- ❌ upload-ready/ 文件夹（否则交付混乱）

### 8. 定制交付文件命名

**当前命名**：
```
01-cover-main-upload-21x9.png
02-cover-share-upload-1x1.png
```

**如果你想改**：
1. 修改 `docs/workflow.md` → upload-ready 文件清单
2. 修改 `templates/upload-ready-readme.md` → 文件用途表
3. 修改 `scripts/check_article_package.ps1` → 检查逻辑

**建议**：保持自解释性（看文件名就知道用途）

## 高级定制

### 9. 接入你的设计系统

如果你有自己的视觉风格：

**文件**: `templates/wechat-components.md`

修改：
- 颜色变量（主色、背景色、文字色）
- 字体（字号、字重、行高）
- 间距（标题、段落、组件）
- 组件样式（引用块、代码块、分割线）

### 10. 集成你的工具链

**Notion 集成**：
```python
# scripts/notion_sync.py
# 将选题池同步到 Notion Database
```

**飞书集成**：
```python
# scripts/feishu_notify.py
# 文章发布后自动通知飞书群
```

**自动发布**：
```python
# scripts/auto_publish.py
# 调用公众号 API 自动发布（需要企业账号）
```

### 11. 团队协作定制

**角色分工**：

在 `docs/workflow.md` 中定义：

```markdown
## 我们的团队分工

| 角色 | 负责节点 |
|---|---|
| 选题编辑（张三）| topic_discovery → research_ready |
| 写作者（李四）| draft_ready |
| 评审编辑（王五）| content_review_required |
| 标题策划（赵六）| title_strategy_required |
| 终审（主编）| title_acceptance_required + 发布决策 |
```

**协作流程**：

```bash
# 写作者
git checkout -b article/my-topic
# 完成 draft.md
git push origin article/my-topic

# 评审编辑（新会话）
git checkout article/my-topic
# 生成 review.md
git commit -m "review: passed, claims frozen"

# 终审（独立验收）
# 生成 title-acceptance.md
# 如果 pass → merge 到 main
```

## 测试你的定制

完成定制后，用第一篇文章测试：

### 测试清单

- [ ] 新闻源可用（如果使用 news-discovery）
- [ ] 饱和度三通道可用
- [ ] AI 味检测脚本运行正常
- [ ] 标题长度限制符合你的需求
- [ ] 签名和 CTA 模板已填写
- [ ] upload-ready/ 文件命名清晰

### 迭代优化

**前 5 篇文章**：
- 记录每个环节的耗时
- 标注哪些检查点繁琐
- 收集实际痛点

**第 6-10 篇**：
- 根据痛点简化流程
- 但保留核心质量门
- 开始回填发布数据

**第 11 篇开始**：
- 用数据校准 HKR 权重
- 用数据验证标题规则
- 每 5 篇更新滚动结论

## 常见定制场景

### 场景 1: 纯技术博客（高频更新）

**调整**：
- 简化选题流程（HKR 打分可选）
- 提高知识密度权重
- 允许更长的代码块
- 标题更直接（少用悬念）

### 场景 2: 观点评论类（低频高质）

**调整**：
- 强化作者路径要求
- 提高共鸣权重
- 标题强化冲突/反转
- 增加反面论点检查

### 场景 3: 教程类（系列文章）

**调整**：
- 增加系列文章关联字段
- 标题包含系列编号
- upload-ready/ 包含系列索引
- 跨文章一致性检查

### 场景 4: 团队协作（多人分工）

**调整**：
- 明确角色责任边界
- Git 分支策略
- 评审权限控制
- 发布审批流程

## 记录你的定制

在 `docs/style-guide.md` 末尾添加：

```markdown
## 我的定制记录

### 定制日期: 2026-XX-XX

### 与模板的差异:
- HKR 权重: Hook 40% / Knowledge 35% / Resonance 25%
- 标题长度: 28 字（测试数据支持）
- 饱和度通道: 微信搜一搜 / 掘金 / V2EX
- 简化项: 省略了独立标题验收（同会话自查）

### 待验证:
- 标题长度调整的效果（计划 10 篇后分析）
- HKR 权重是否和实际阅读相关（计划 15 篇后校准）
```

## 需要帮助？

- **GitHub Discussions**: 分享你的定制经验
- **Issues**: 报告定制过程中的问题
- **Wiki**: 查看其他人的定制案例

---

**记住**: 定制的目的是适配你的场景，不是为了定制而定制。先跑通标准流程，再根据实际痛点调整。
