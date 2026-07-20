# WeChat Article Workflow Template

**完整的公众号内容生产流程 - 从选题到发布的质量门体系**

---

## 🎯 这套流程是什么

一套生产级的微信公众号内容流程，包含：
- **质量门设计** - 内容评审通过才能进入视觉制作
- **可验证声明** - 标题必须基于正文的冻结声明
- **独立评审** - 写作和评审在不同上下文中完成
- **数据回流** - 发布后回填数据，用真实反馈迭代规则

## ✅ 适合谁

- 长期运营的知识型/专业型公众号
- 需要保证内容质量和事实准确性
- 有 AI 辅助写作需求，但担心 AI 味过重
- 希望建立可复用、可迭代的生产系统

## ❌ 不适合谁

- 随笔/日更/短篇情绪输出账号
- 纯转载/搬运内容
- 追求单篇 10w+ 爆款（本流程偏质量稳定性）

## 🚀 快速开始

```bash
# 1. Clone 项目
git clone https://github.com/[your-repo]/wechat-article-workflow.git
cd wechat-article-workflow

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置你的风格档案
# 编辑 docs/style-guide.md，填写你的账号定位、签名、禁用词表

# 4. 开始第一篇文章
# 跟随 docs/GETTING_STARTED.md 的完整示例
```

详见：[快速开始指南](docs/GETTING_STARTED.md)

## 📚 核心文档

| 文档 | 用途 |
|---|---|
| [GETTING_STARTED.md](docs/GETTING_STARTED.md) | 30 分钟上手教程 |
| [workflow.md](docs/workflow.md) | 完整流程和执行表 |
| [quality-gates.md](docs/quality-gates.md) | 质量门通过标准 |
| [FAQ.md](docs/FAQ.md) | 15 个常见问题 |
| [CUSTOMIZATION.md](docs/CUSTOMIZATION.md) | 如何适配到你的场景 |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | 设计原理和决策背景 |

## 🎨 核心理念

### 1. 质量门设计
```text
草稿 --[内容评审门]--> 标题策略 --[标题验收门]--> 视觉制作
```
不通过就不能进入下一阶段，早发现问题，强制检查，可追溯。

### 2. 可验证声明
```text
正文: 「约 30% 的任务可能存在问题」
Approved Claims: ✅ 可说"约三成"
Do-not-overclaim: ❌ 不可说"半数"
```
标题必须基于冻结的声明，不能创造新数字。

### 3. 独立评审
写作和评审必须在不同上下文中完成，避免自我欺骗。

### 4. 人类原创性
每篇文章必须有：trigger、作者路径、具体对象、来源摩擦、反面论点、结尾回调。

### 5. 数据回流
发布后回填打开率、阅读数、来源，每 5 篇分析一次，用数据迭代规则。

## 📋 流程概览

```text
选题评分（HKR）→ 饱和度检索（3通道）→ 研究包 → 草稿（边写边检 AI 味）
→ 内容评审（8维+冻结声明）→ 标题策略 → 独立标题验收 → 终稿包
→ 视觉设计 → 富文本排版 → upload-ready/ → 发布 → 数据回填
```

## 🛠️ 包含内容

### 文档
- 完整的流程说明（workflow.md）
- 质量门定义（quality-gates.md）
- 节点契约（node-contracts.md）
- 写作风格框架（style-guide.md）
- 新闻源集成指南（source-ingestion.md）

### 模板
- 9 个节点模板（article-package、review-package、title-strategy 等）
- 微信 HTML 组件库

### 工具说明
- AI 味检测（check_ai_flavor.py 说明）
- 结构性打分（final_score.py 说明）
- 发布数据回填（backfill_publish_log.py 说明）

### 示例
- 完整的执行流程示例
- 虚构的发布数据示例

## 🔧 定制要点

1. **定义你的账号声音** - 填写 `docs/style-guide.md`
2. **配置新闻源** - 选择 news-discovery 或 source-led 模式
3. **调整 HKR 权重** - 根据你的内容类型
4. **自定义 AI 味规则** - 添加你的领域禁用词
5. **修改标题长度** - 根据你的测试数据

详见：[CUSTOMIZATION.md](docs/CUSTOMIZATION.md)

## 💬 常见问题

- **Q: 我的领域不是 AI，能用吗？**  
  A: 可以，只需更换新闻源和饱和度检索通道。

- **Q: 必须用 Claude 吗？**  
  A: 不必须，但推荐。其他 LLM 也可用，提示词可能需要微调。

- **Q: 能简化流程吗？**  
  A: 可以，但建议保留：冻结声明、数据回填、upload-ready/ 文件夹。

更多问题见：[FAQ.md](docs/FAQ.md)

## 📊 与其他工具的对比

| 工具/方法 | 定位 | 本流程的差异 |
|---|---|---|
| ChatGPT 直接生成 | 快速起草 | 增加质量门和人类原创性要求 |
| 纯手写 | 完全人工 | AI 辅助但保持人类判断在关键节点 |
| 爆款标题生成器 | 追求点击 | 标题必须基于正文的可验证声明 |

## 🤝 贡献

欢迎：
- 报告 bug 或提问（GitHub Issues）
- 分享你的适配经验（Discussions）
- 贡献文档改进（Pull Requests）

见：CONTRIBUTING.md（待补充）

## 📄 开源协议

MIT License - 可自由使用、修改和商用

## 🙏 致谢

本流程在实际公众号运营中打磨而成，感谢所有提供反馈的读者和早期使用者。

---

**立即开始**: [快速开始指南](docs/GETTING_STARTED.md)  
**深入了解**: [架构设计说明](docs/ARCHITECTURE.md)
