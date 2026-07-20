# 文档索引

本目录包含完整的生产流程文档。建议按以下顺序阅读。

## 快速开始

1. **[GETTING_STARTED.md](GETTING_STARTED.md)** - 第一次使用必读，30 分钟上手
2. **[FAQ.md](FAQ.md)** - 常见问题解答

## 核心流程文档

### 必读（执行流程时）

3. **[workflow.md](workflow.md)** - 完整流程和执行表（唯一执行顺序）
4. **[node-contracts.md](node-contracts.md)** - 每个节点的产物格式
5. **[quality-gates.md](quality-gates.md)** - 每个质量门的通过标准

### 配置（使用前必填）

6. **[style-guide.md](style-guide.md)** - 写作风格指南（需自定义你的声音）
7. **[source-ingestion.md](source-ingestion.md)** - 新闻源集成指南（配置你的信息源）

## 进阶文档

8. **[CUSTOMIZATION.md](CUSTOMIZATION.md)** - 如何适配到你的场景
9. **[ARCHITECTURE.md](ARCHITECTURE.md)** - 设计原理和架构说明

## 工具集成指南

- **[integration-guides/aihot-integration.md](integration-guides/aihot-integration.md)** - AI HOT 接入（中文 AI 资讯）
- **[integration-guides/rss-integration.md](integration-guides/rss-integration.md)** - RSS 订阅源接入示例
- **[integration-guides/custom-source.md](integration-guides/custom-source.md)** - 自定义新闻源指南

## 文档状态说明

| 文档 | 状态 | 用途 |
|---|---|---|
| workflow.md | Canonical | 唯一执行顺序，任何改动必须先改这里 |
| node-contracts.md | Canonical | 节点产物格式定义 |
| quality-gates.md | Canonical | 质量门通过标准 |
| style-guide.md | Template | 需要用户填充 |
| source-ingestion.md | Template | 需要用户配置 |

## 更新规则

- **workflow.md / node-contracts.md / quality-gates.md**: 如果在实践中发现需要调整，先在这些文档中更新规则，再执行新规则
- **style-guide.md**: 根据你的账号定位和真实数据持续迭代
- **FAQ.md**: 遇到新问题时补充

## 文档冲突处理

如果发现文档之间有冲突：

1. **workflow.md 优先级最高**（执行流程）
2. **quality-gates.md 次之**（通过标准）
3. **其他文档**（细节说明）

发现冲突时，在 GitHub Issues 中报告，我们会统一修正。

## 贡献文档

如果你想改进文档，见根目录的 CONTRIBUTING.md。
