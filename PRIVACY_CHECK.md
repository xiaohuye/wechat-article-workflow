# 个人信息检查清单

在分享模板项目前，必须确认以下个人信息已完全去除。

## ✅ 已完成的脱敏

### 文档层面
- [x] README.md - 改为通用说明，无个人账号信息
- [x] CLAUDE.md - 去除"AI 产品经理，每天实测 AI 工具"签名引用
- [x] docs/style-guide.md - 改为"如何定义你的声音"框架
- [x] docs/source-ingestion.md - AI HOT 改为可选项之一
- [x] LICENSE - MIT 通用协议，无个人信息

### 数据层面
- [x] articles/status.md - 仅示例条目
- [x] articles/publish-log.md - 仅 3 行虚构示例数据
- [x] 去除所有真实文章内容

### 配置层面
- [x] 不包含 .claude/settings.local.json
- [x] 不包含 .claude/memory/
- [x] 不包含个人 API keys

## ⚠️ 待检查项

### 搜索关键词检查

运行以下命令确认个人信息已清除：

```bash
cd E:/fuye/wechat-article-workflow-template

# 检查个人昵称
grep -r "虎力大仙" .
# 期望结果：0 个匹配

# 检查个人签名
grep -r "AI 产品经理，每天实测 AI 工具" .
# 期望结果：0 个匹配

# 检查真实阅读数（>50 的具体数字可能是真实数据）
grep -rE "阅读.*[1-9][0-9]{2,}" . --include="*.md"
# 期望结果：仅在 publish-log.md 示例数据中出现

# 检查本地路径
grep -r "E:\\\\fuye\\\\gongzhonghao" .
grep -r "E:/fuye/gongzhonghao" .
# 期望结果：0 个匹配（除了本文件）

# 检查真实文章 slug
grep -r "anthropic-fable-unlock" .
grep -r "swe-bench-pro-audit" .
grep -r "qwen-coding-horizon" .
# 期望结果：0 个匹配（除了在文档中作为"示例说明"出现）
```

### 文件完整性检查

```bash
# 必须存在的文件
ls README.md
ls LICENSE
ls CLAUDE.md
ls requirements.txt
ls docs/GETTING_STARTED.md
ls docs/FAQ.md
ls docs/style-guide.md
ls docs/workflow.md
ls docs/quality-gates.md
ls docs/node-contracts.md
ls docs/source-ingestion.md

# 必须存在的目录
ls -d articles/
ls -d templates/
ls -d scripts/
ls -d examples/
ls -d docs/
ls -d skills/
ls -d data/
```

### 示例文章检查

```bash
# 如果包含示例文章，确认已脱敏
cd examples/sample-article/
grep "虎力大仙" *
grep "朋友圈转发语" upload-ready/README.md
# 如果有个人化内容，需要改为占位符
```

## 📋 最终发布前检查

- [ ] 所有个人信息关键词搜索结果为 0
- [ ] README.md 中有"这套流程适合谁"章节
- [ ] LICENSE 文件存在
- [ ] requirements.txt 存在且可用
- [ ] 至少有 1 个完整的脱敏示例（或明确说明示例在哪里）
- [ ] 所有 docs/ 文件可读且无个人信息
- [ ] publish-log.md 中只有虚构示例数据
- [ ] 在全新环境中测试 pip install -r requirements.txt
- [ ] 跑一遍 docs/GETTING_STARTED.md 的流程，确认可用

## 🚀 分享清单

准备分享时需要：

1. **压缩包**：
```bash
cd E:/fuye/
zip -r wechat-article-workflow-template.zip wechat-article-workflow-template/
```

2. **GitHub 仓库**（推荐）：
```bash
cd E:/fuye/wechat-article-workflow-template
git init
git add .
git commit -m "Initial commit: WeChat article production workflow template"
git branch -M main
git remote add origin https://github.com/[your-username]/wechat-article-workflow.git
git push -u origin main
```

3. **配套说明文章**（可选）：
   - 在你的公众号发一篇方法论文章
   - 说明为什么开源这套流程
   - 链接到 GitHub 仓库

## ✅ 检查完成

完成上述所有检查后，在这里签字确认：

- 检查人：________
- 检查日期：________
- 确认无个人信息泄露：[ ]
