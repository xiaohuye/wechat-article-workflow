# 新闻源集成指南

本文档说明如何为你的公众号配置信息源。

## Intake 模式

在开始任何文章前，必须选择 intake 模式：

### 1. news-discovery 模式

**适用场景：**
- 你需要主动发现热点话题
- 你的内容方向有明确的信息源可以抓取
- 你希望建立选题池，而非单篇响应

**工作流：**
```text
配置新闻源 → 定期抓取 → 聚合去重 → HKR 打分 → 选题池 → 饱和度检索 → 开始写作
```

### 2. source-led 模式

**适用场景：**
- 内容主要来自用户推荐、社群讨论、私域对话
- 你的领域没有通用的自动抓取源
- 你已经有明确的素材（链接/PDF/笔记/录音稿）

**工作流：**
```text
用户提供素材 → 记录来源和跳过自动抓取的原因 → 直接进入研究阶段
```

**重要：**source-led 模式必须在文章包中记录：
```markdown
Intake mode: source-led
Source: [用户提供的链接/文件]
Reason for skipping auto-fetch: [内容来自私域推荐 / 垂直社群特定讨论 / ...]
```

## 新闻源配置（news-discovery 模式）

### 选项 A: AI HOT（中文 AI 资讯）

**如果你的内容方向是 AI/LLM/大模型：**

已经集成，开箱即用：

```bash
# 在 CLAUDE.md 中配置
intake mode: news-discovery
news source: AI HOT (aihot.virxact.com)
```

**使用方法：**
- 在 Claude Code 中运行 `/aihot` skill
- 查看当日资讯列表
- 选择感兴趣的话题，创建选题候选

**优点：**
- 无需 API key
- 覆盖中文 AI 圈主要动态
- 已做初步分类（模型发布/产品更新/论文/观点）

**局限：**
- 仅覆盖 AI 领域
- 可能漏掉小众垂直话题

详见：[aihot-integration.md](integration-guides/aihot-integration.md)

### 选项 B: RSS 订阅源

**适用领域：**科技、设计、产品、技术、教育等有 RSS 输出的领域

**配置步骤：**

1. **选择 RSS 聚合工具**
   - Feedly（推荐，免费版够用）
   - Inoreader（高级功能更多）
   - 自建 RSS 聚合（FreshRSS / Miniflux）

2. **添加订阅源**

```python
# 示例：科技媒体 RSS
RSS_FEEDS = [
    "https://36kr.com/feed",
    "https://www.pingwest.com/feed",
    "https://sspai.com/feed",
    # 添加你的垂直领域源
]
```

3. **编写抓取脚本**

在 `scripts/fetch_rss.py` 中（见 [rss-integration.md](integration-guides/rss-integration.md)）

4. **定期运行**

```bash
# 每天早上运行一次
python scripts/fetch_rss.py --output data/daily-feeds/

# 查看聚合结果
cat data/daily-feeds/2026-07-20.md
```

### 选项 C: API 数据源

**适用场景：**平台提供官方 API（如 GitHub Trending / Product Hunt / Hacker News）

**示例平台：**
- **GitHub Trending**: `https://api.github.com/search/repositories`
- **Product Hunt**: 需要申请 API key
- **Hacker News**: `https://hacker-news.firebaseio.com/v0/topstories.json`
- **学术领域**: arXiv API / Google Scholar alerts

**配置模板：**

```python
# scripts/fetch_api_source.py
import requests

def fetch_daily_topics():
    # 示例：抓取 Hacker News 热门
    response = requests.get('https://hacker-news.firebaseio.com/v0/topstories.json')
    story_ids = response.json()[:30]  # 取前 30 条
    
    stories = []
    for sid in story_ids:
        story_response = requests.get(f'https://hacker-news.firebaseio.com/v0/item/{sid}.json')
        story = story_response.json()
        stories.append({
            'title': story['title'],
            'url': story.get('url', f"https://news.ycombinator.com/item?id={sid}"),
            'score': story['score'],
        })
    
    return stories
```

### 选项 D: 手动筛选（轻量级）

**适用场景：**
- 更新频率低（每周 1 篇）
- 内容来源分散，无固定规律
- 更注重深度而非时效

**工作流：**
1. 每天花 15 分钟浏览信息源（Twitter / 即刻 / 微信群 / Telegram）
2. 把感兴趣的链接保存到 Notion / 飞书 / Markdown 文件
3. 每周固定时间（如周日）集中评审选题池
4. 选出 1-2 个话题开始写作

**建议工具：**
- Notion Database（可打标签、评分）
- Obsidian（本地 Markdown，配合 Dataview 插件）
- 飞书多维表格

## 饱和度检索通道配置

无论使用哪种新闻源，都必须配置 **3 个检索通道** 用于饱和度评估。

**默认配置（中文内容）：**

1. **微信搜一搜**（必选，公众号生态的直接竞争环境）
   - 搜索话题核心关键词
   - 筛选「最近 7 天」
   - 记录文章数量和检索日期

2. **知乎**（推荐，深度讨论和问答）
   - 搜索同一关键词
   - 统计有实质回答的问题数（不含问题存根）

3. **垂直平台**（根据你的领域选择）
   - AI/科技：36氪、钛媒体、虎嗅
   - 设计：站酷、优设
   - 技术：掘金、SegmentFault、V2EX
   - 产品：人人都是产品经理、PMCAFF
   - 教育：芥末堆

**检索纪律（重要）：**

```markdown
Saturation evidence:
- 微信搜一搜: 5 条 (2026-07-20)
- 知乎: 2 条 (2026-07-20)
- 36氪: 0 条（已验证通道可用：用"OpenAI"测试有结果，确认本话题确实无报道）
```

**如果某个通道返回零结果，必须验证通道是否正常：**
- 用一个保证有结果的对照词测试（如：OpenAI / 微信 / 人工智能）
- 如果对照词也返回零，标记「待补查」，不能读作「零饱和」

## 通道故障处理

### 微信搜一搜不可用

**降级方案：**
- 使用搜狗微信 (weixin.sogou.com)
- 注意：搜狗微信使用 GBK 编码，需要处理中文乱码

### 知乎不可用

**降级方案：**
- 使用搜索引擎 `site:zhihu.com` 查询
- 或使用知乎 App 内搜索

### 垂直平台无 API

**降级方案：**
- 手动在平台内搜索
- 或使用搜索引擎 `site:36kr.com` 等

**记录示例：**
```markdown
Saturation evidence:
- 微信搜一搜: 3 条 (2026-07-20, 搜狗微信降级)
- 知乎: 待补查（通道故障，已提交 issue）
- 36氪: 1 条 (2026-07-20, 手动搜索)
```

## 每周补充检索（可选）

**目的：**防止单一新闻源盲点

**做法：**
每周扫描 2-3 个对标账号（benchmark accounts），看他们发了什么话题是你的新闻源没覆盖的。

**记录：**
```markdown
# Weekly Blind Spot Check (2026-W29)

Benchmark accounts reviewed:
- [对标账号 1]
- [对标账号 2]

Topics they covered that our source missed:
- [话题 A] - 来源：[链接]
- [话题 B] - 来源：[链接]

Action:
- 话题 A：补充到选题池
- 话题 B：饱和度已高，放弃
```

## 配置检查清单

在开始第一篇文章前，确认：

- [ ] 已选择 intake 模式（news-discovery / source-led）
- [ ] 如果是 news-discovery：已配置至少 1 个信息源
- [ ] 如果是 news-discovery：已配置 3 个饱和度检索通道
- [ ] 已测试信息源可用性（运行一次抓取或手动检索）
- [ ] 已在 `docs/style-guide.md` 中记录你的配置
- [ ] 已在 `CLAUDE.md` 中声明你的 intake 模式

## 下一步

配置完成后，进入 [workflow.md](workflow.md) 开始第一篇文章的完整流程。
