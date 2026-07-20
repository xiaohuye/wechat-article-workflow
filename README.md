# WeChat Official Account Article Production Workflow

一套生产级的公众号内容流程，从选题到发布的完整质量门体系。

## 这套流程适合谁

✅ **适合：**
- 长期运营的知识型/专业型公众号
- 需要保证内容质量和事实准确性
- 有 AI 辅助写作需求，但担心 AI 味过重
- 希望建立可复用、可迭代的生产系统
- 团队协作或需要清晰的交付标准

❌ **不适合：**
- 随笔/日更/短篇情绪输出账号
- 纯转载/搬运内容
- 追求单篇 10w+ 爆款的账号（本流程偏质量稳定性）
- 不愿意投入流程建设时间的个人账号

## 核心理念

### 1. 质量门设计
内容评审通过才能进入视觉制作。每个节点都有明确的通过标准和失败路由。

**为什么需要质量门？**
- AI 生成内容流畅但可能缺乏深度
- 标题和正文分离容易导致标题党
- 没有检查点的流程容易在后期发现致命问题

### 2. 可验证声明
在内容评审阶段冻结 "Approved Claims"，标题策略必须基于这些已验证的声明，不能超越正文事实。

**实际案例：**
- ❌ 正文说 "约 30%"，标题写 "超过三成" ✅
- ❌ 正文说 "可能影响"，标题写 "将颠覆" ❌

### 3. 人类原创性
每篇文章必须有可见的作者路径：观察了什么、尝试了什么、对比了什么、改变了什么判断。

**不是什么：**
- 不是要求完全手写（AI 可以辅助起草）
- 不是要求插入个人故事（观察和判断也是原创性）
- 不是拒绝使用 AI（而是定义 AI 的协作边界）

### 4. 独立评审
写作和评审必须在不同上下文中完成。自己评审自己的内容系统性偏软。

**具体做法：**
- 使用新的 Claude 会话评审草稿
- 或者使用 Agent 工具生成独立评审
- 标题验收必须独立于标题生成

### 5. 数据回流
发布后回填阅读数据（D+1 和 D+7），用真实反馈迭代规则。每 5 篇文章更新一次滚动结论。

**为什么重要？**
- 避免"感觉良好"的自我欺骗
- 让规则有实证基础，而非主观偏好
- 发现真实的读者反馈模式

## 快速开始

### 前置准备

1. **Python 3.8+**（用于运行检查脚本）
2. **Claude Code 或 Claude API**（推荐，也可以用其他 LLM）
3. **基本的 Git 知识**（用于版本管理）

### 五步上手

```bash
# 1. Clone 或下载本项目
git clone https://github.com/[your-repo]/wechat-article-workflow.git
cd wechat-article-workflow

# 2. 安装 Python 依赖
pip install -r requirements.txt

# 3. 配置你的风格档案
# 编辑 docs/style-guide.md，填写你的：
# - 账号定位
# - 写作风格偏好
# - 固定签名
# - 禁用词表

# 4. 选择 intake 模式
# - news-discovery: 配置新闻源（见 docs/integration-guides/）
# - source-led: 跳过自动抓取，手动提供素材

# 5. 运行第一篇文章
# 跟随 docs/GETTING_STARTED.md 的完整示例
```

**建议：**先阅读 `examples/sample-article/` 的完整示例，理解每个节点的产物和通过标准。

## 流程概览

```text
intake mode decision
-> 新闻源抓取 或 用户提供素材
-> 选题评分（HKR: Hook/Knowledge/Resonance）
-> 事实核查（三层验证）+ 饱和度检索（三通道）
-> 研究包（含不确定性标注）
-> 文章包（trigger/作者路径/具体对象/来源摩擦/反面论点）
-> 草稿（边写边检测 AI 味）
-> 内容评审（8 维打分 + Must fix）
-> 冻结 Approved Claims 和 Do-not-overclaim
-> 标题策略（基于冻结声明生成候选）
-> 独立标题验收（新上下文验收）
-> 终稿包（接受的标题 + 最终正文）
-> 视觉设计（封面 + 插图）
-> 富文本排版（HTML 或 CSS）
-> 交付包（upload-ready/ 文件夹）
-> 发布
-> 数据回填（D+1 / D+7）
```

**关键检查点：**
- 没有 `review.md` 的冻结声明 → 不能生成标题策略
- 没有通过的 `title-acceptance.md` → 不能标记 `article_final`
- 没有 `article_final` → 不能开始视觉制作
- 没有 `upload-ready/` → 不算完成

## 目录结构

```
wechat-article-workflow/
├── docs/                    # 流程文档
│   ├── workflow.md         # 完整流程和执行表
│   ├── quality-gates.md    # 每个门的通过标准
│   ├── node-contracts.md   # 每个节点的产物格式
│   ├── style-guide.md      # 写作风格指南（需自定义）
│   └── integration-guides/ # 工具集成指南
├── templates/               # 各节点的模板文件
├── scripts/                 # 自动化检查脚本
│   ├── check_ai_flavor.py  # AI 味检测
│   ├── final_score.py      # 结构性打分
│   └── gzh-tools/          # 微信 HTML 工具
├── examples/                # 完整示例文章
├── articles/                # 你的文章存放目录
├── skills/                  # 可选的 Claude Skills
└── README.md               # 本文件
```

## 核心文档导航

| 文档 | 用途 | 何时阅读 |
|---|---|---|
| [GETTING_STARTED.md](docs/GETTING_STARTED.md) | 第一次使用必读 | 现在 |
| [workflow.md](docs/workflow.md) | 完整流程和执行表 | 开始第一篇文章前 |
| [quality-gates.md](docs/quality-gates.md) | 每个质量门的标准 | 遇到检查点时查阅 |
| [CUSTOMIZATION.md](docs/CUSTOMIZATION.md) | 如何适配到你的场景 | 基础流程跑通后 |
| [FAQ.md](docs/FAQ.md) | 常见问题 | 遇到困惑时 |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | 设计原理 | 想深入理解时 |

## 与其他工具的对比

| 工具/方法 | 定位 | 本流程的差异 |
|---|---|---|
| ChatGPT 直接生成 | 快速起草 | 增加了质量门和人类原创性要求 |
| Notion AI | 文档内辅助 | 提供完整的从选题到发布的流程 |
| 纯手写 | 完全人工 | 使用 AI 辅助但保持人类判断在关键节点 |
| 爆款标题生成器 | 追求点击 | 标题必须基于正文的可验证声明 |

**本流程的独特价值：**
- 不是内容模板，是生产流程
- 不是 AI 完全自动化，是 AI-人类协作边界
- 不是一次性技巧，是可迭代的系统

## 实际使用建议

### 第一篇文章：严格跟流程
- 完整执行每个节点
- 记录每个检查点花费的时间
- 标注哪些环节感觉繁琐

### 第 2-5 篇：调整适配
- 根据你的领域调整 HKR 权重
- 修改 AI 味检测规则
- 确定你的固定签名和 CTA 模板

### 第 6-10 篇：数据验证
- 回填发布数据
- 运行 `python scripts/publish_stats.py`
- 用真实数据校准规则

### 长期运营：
- 每 10 篇做一次规则审计
- 检查是否有死规则（写了但没人执行）
- 检查是否有文档冲突

## 社区和支持

- **GitHub Issues**: 报告 bug 或功能请求
- **Discussions**: 分享你的适配经验
- **贡献指南**: 见 CONTRIBUTING.md

## 开源协议

MIT License - 可自由使用、修改和商用

## 致谢

本流程在实际公众号运营中打磨而成，感谢所有提供反馈的读者。

---

**开始你的第一篇文章**: [快速开始指南](docs/GETTING_STARTED.md)
