# Gongzhonghao Production Workflow

## Principle

Content must pass quality gates before visual production, layout, or video repurposing begins.

## Stages

```text
topic_discovery
topic_selected
research_ready
angle_ready
outline_ready
draft_ready
content_review_required
title_strategy_required
title_acceptance_required
article_final
visual_ready
layout_ready
delivery_ready
publish_ready
published
reviewed
```

## Default Route

```text
intake mode decision
-> AI HOT crawl (required for news/topic discovery)
   or source-led intake (user-provided link/PDF/notes/draft; record why AI HOT is skipped)
-> Information discovery
-> topic pool
-> topic scoring (fact verification + saturation check)
-> research package
-> concept or angle package
-> outline
-> draft
-> content QA
-> revision
-> freeze Approved Claims + Do-not-overclaim in `review.md`
-> title strategy package (`gzh-title-strategist`)
-> independent title acceptance (`title-acceptance.md`)
-> final article package (`final-article-package.md`)
-> article_final
-> insert image assessment (auto-trigger)
-> cover design (2 approaches proposal)
-> visual plan
-> cover and insert images
-> rich-text layout (HTML generator by default; mdnice only as fallback)
-> publish QA
-> article delivery package
-> publish-log row creation
-> publish (11:00 slot)
-> publish-log backfill (D+1 / D+7)
-> review
```

## Execution Flow Table（执行流程表，防跑偏用）

Single-page operational view: follow row by row for every article. Details live in the referenced docs; if this table conflicts with a detail doc, fix the doc first, then this table.

| # | 节点 | 必做动作 | 命令 / 依据 | 通过标准 → 不通过时 |
|---|------|----------|-------------|---------------------|
| 0 | intake | 判断 `news-discovery` 或 `source-led`。前者拉当日 AI HOT；后者登记用户来源并说明跳过 AI HOT 的原因 | `/aihot` skill；`source-ingestion.md` | 未记录 intake 模式 → 不进选题 |
| 1 | topic_selected | HKR 打分 + 事实核查层级 + 饱和度三步检索（搜一搜/知乎/36氪，证据入选题卡） | `quality-gates.md` Topic Selection | 单一来源 → 拒；高饱和且无机制角度 → 弃 |
| 2 | research_ready | 产出 research package（含不确定性） | `node-contracts.md` Research Package | 来源支撑弱 → 回研究 |
| 3 | 写前 setup（HARD BLOCK） | 读 5 份风格文档 + 初始化检测 + 收齐 Human Originality 七要素 | `style-guide.md` / `benchmark-style-analysis.md` / `quality-gates.md` / `ai-flavor-patterns.md` / `voice-samples.md`；`python scripts/check_ai_flavor.py --setup` | 有缺项 → 不动笔 |
| 4 | drafting（每节） | 每写完一节立即检测 | `python scripts/check_ai_flavor.py <section> --strict` | A 类 FAIL → 停笔改完本节再写下一节；B 类 WARN → 记录，全稿后统一裁决 |
| 5 | draft_ready | 全文重跑检测 + C 类人工扫描 + 插图评估 | 同上（全文）；`ai-flavor-patterns.md` C 类 checklist；`quality-gates.md` 插图条件 | A 类 FAIL 清零才进 review |
| 6 | content_review_required | 8 维评分（**未参与写作的新上下文执行**）+ 预测阅读档位 + Must fix；通过后在 `review.md` 冻结 Approved Claims / Do-not-overclaim | `python scripts/final_score.py <draft>`（仅结构底线）；`quality-gates.md`；`templates/review-package.md` | Overall≥85 且 Must fix 清零、`Claim status: frozen` → 否则回 draft |
| 7 | title_strategy_required | 用稳定正文、冻结主张和可比 publish-log 数据生成 `title-strategy.md` | `gzh-title-strategist`；`templates/title-strategy-package.md` | 缺包 / 造数字 / 外部规律覆盖本地规则 → 留在本节点 |
| 8 | title_acceptance_required | **未参与标题生成的新上下文**写 `title-acceptance.md`，核对事实、硬要求、长度和发布风险 | `gongzhonghao-article-reviewer` title-acceptance；`templates/review-package.md` | fail → 回 title strategy；pass 才进 final |
| 9 | article_final | 用已验收标题产出 `final-article-package.md` | `node-contracts.md` Final Article Package | 此节点之前禁止封面 / 排版 / 视频 |
| 10 | visual_ready | 封面出 2 方案给用户选 → 生成 → 实际尺寸 + 缩略图检查 | `cover-design-guide.md`；`quality-gates.md` Cover Process | 迭代 ≤3 轮，超了换设计方向 |
| 11 | layout_ready | 默认生成 HTML 正文 → 校验 → 预览页；工具不可用时才走 mdnice CSS | `wechat-html-generation.md`；`validate_gzh_html.py`；`wrap_preview.py`；`mdnice-workflow.md` | HTML ERROR/WARN 清零，或 README 明确登记 mdnice fallback |
| 12 | delivery_ready | 建 `upload-ready/`；终稿复跑 AI 味；运行完整当前流程检查 | `python scripts/check_ai_flavor.py <upload-ready>/final-article.md`；`scripts/check_article_package.ps1 -Slug <slug>` | 当前模式检查通过；历史归档只用 `-Legacy` |
| 13 | publish_ready | 在 `publish-log.md` 建行，填日期/时间/标题形态/HKR/预测档位；10:30 前完成 | `articles/publish-log.md` 显式表头契约 | 未建行或超过 10:30 → 顺延次日 11:00 |
| 14 | published → reviewed | 发布；D+1 回填打开率、阅读、互动、来源和推荐流量，D+7 更新阅读 | `backfill_publish_log.py`；`publish_stats.py`；每 5 篇更新滚动结论 | 无 D+1 数据 → 不算 reviewed |

全程红线（任何节点都适用）：

- Humanizer 模式只当检测器；改写方向以 `style-guide.md` + Human Originality Rule 为准（`ai-flavor-patterns.md` 冲突裁决）。
- 全文恰好 1 句设计金句，放 blockquote 内（脚本豁免区）。
- 事实不确定就标注不确定，不升级成确定。
- Article Package 的早期标题只是假设；`title-strategy.md` 是 `article_final` 前的权威标题工件。
- `title-acceptance.md` 是独立验收记录；不得把策略推荐当成验收。
- 没有 `upload-ready/` 就不叫完成。

## MANDATORY Pre-Draft Quality Setup (不可跳过)

**Before writing any draft, MUST complete:**

### 1. Read All Style Documents (5 min)
```bash
# Required reading order:
1. docs/gongzhonghao/style-guide.md
2. docs/gongzhonghao/benchmark-style-analysis.md  
3. docs/gongzhonghao/quality-gates.md
4. docs/gongzhonghao/ai-flavor-patterns.md
5. docs/gongzhonghao/voice-samples.md
```

### 2. Setup Quality Check Tools (2 min)
```bash
python scripts/check_ai_flavor.py --setup
# Creates monitoring tools with quantified targets
```

### 3. Set Quantified Targets
```yaml
targets:
  dashes: 0              # 破折号：0处
  long_sentences: <25    # 长句（>40字）：<25个
  ai_phrases: 0          # 硬禁词：0处（词表见 ai-flavor-patterns.md A1）
  limited_phrases: pass  # 限频词不超各自阈值（ai-flavor-patterns.md A2）
  vague_attribution: 0   # 模糊归因（"专家认为"类）：0处
  parentheses: <15       # 括号补充：<15处
  human_voice_score: >80 # 人类感评分：>80分
```

**❌ Writing without completing above steps = HARD BLOCK**

---

## MANDATORY During-Draft Monitoring (边写边检)

**After completing each section, MUST run:**

```bash
python scripts/check_ai_flavor.py <section_file>
```

**Short-article clause (added 2026-07-09)**: for drafts ≤2500 characters written in one sitting, a single full-text check immediately after drafting may replace per-section checks. Longer pieces keep the per-section gate — its purpose is preventing violation pile-up across a long write.

**If check fails:**
- ❌ STOP writing next section
- ✅ Fix current section immediately
- ✅ Re-run check until pass
- ✅ Then continue to next section

**Why this matters:**
- Fixing 15 dashes at end = 30 min
- Fixing 3 dashes per section = 5 min total
- Accumulated issues = quality degradation
- User traffic loss = business impact

---

## MANDATORY Content Review Gate（标题策略前强制）

**Before entering title strategy, MUST achieve:**

```bash
python scripts/final_score.py article_draft.md

Required scores:
- Overall: ≥85/100
- Content quality: ≥85/100
- Readability: ≥80/100  
- Human voice: ≥75/100
```

**❌ Score <85 = CANNOT proceed to title strategy**
**✅ Must return to revision**

**Score breakdown:**
- 90-100: Excellent, ready for title strategy after mandatory fixes
- 85-89: Good, can proceed to title strategy after mandatory fixes
- 80-84: Needs revision
- <80: Major issues, must rewrite

**Positioning (2026-07-09)**: `final_score.py` is a structural floor built on `check_ai_flavor.py` results. It cannot judge logic, evidence, or author presence — the 8-dimension review in `quality-gates.md` is the real content gate, and it must run in a fresh context that did not write the draft.

**AND the independent title acceptance gate must pass (independent of score):**

- `review.md` must contain `Claim status: frozen`, Approved Claims with sources,
  and Do-not-overclaim before `title-strategy.md` is generated.
- The strategist generates and recommends; a fresh reviewer context accepts or
  rejects in `title-acceptance.md`. A recommendation is not a gate decision.
- Named subject + concrete number (where the story has one) + conflict/reversal/suspense.
- No abstract question or concept-word titles.
- Hook in the main title, not the subtitle.
- Use the local under-30 target. External 24-38-character observations do not
  override this project rule.
- Full rules: `style-guide.md` → Title Rules → Hard Requirements.

Evidence precedence for title decisions:

```text
primary sources + Approved Claims + Do-not-overclaim
-> local style guide and quality gates
-> comparable local publish-log rows
-> external title-strategy reference data
```

External multi-account patterns are associations, not recommendation-algorithm
rules. A number may be used only when the article supports it.

**❌ Missing Title Strategy Package, missing Title Acceptance Package, or title
acceptance fail = CANNOT mark
`article_final`, even at 90+ score.**

---

## MANDATORY Post-Publish Data Loop (发布后数据回流，added 2026-07-03)

The pipeline is blind without distribution data. A 90-score article can still die in the feed; only the backfill makes that visible in-process instead of three days later.

**After every publish:**

1. D+1: fill the article's row in `articles/publish-log.md` — open rate, reads, shares, main traffic source, and recommendation traffic. Tool: `python scripts/backfill_publish_log.py <slug> --open-rate … --reads … --recommend 0/1`.
2. D+7: update reads once more.
3. The article is not `reviewed` until its D+1 row exists.
4. Every 5 articles: run `python scripts/publish_stats.py`, then update the rolling conclusion in `articles/publish-log.md` and reconcile with `style-guide.md` title rules. If data contradicts a rule, change the doc first, then the practice.
5. **Every 10 articles: rule audit** (added 2026-07-09) — check for contradictions between docs, dead rules nobody executes, and whether the required-reading list can be compressed. Log findings in `docs/gongzhonghao/system-optimization-plan.md` → 规则审计记录.

## Publish Timing (added 2026-07-03)

- Standard slot: **around 11:00** (the account's current publishing habit).
- `publish_ready` must be reached by **10:30** on publish day; otherwise move to the next day's slot instead of publishing late into dead hours.
- Hot-event follow-ups target the next 11:00 slot within 24-48h of the event (mechanism angle, see saturation rules in `quality-gates.md`).
- Benchmark accounts publish at 07:00-08:00 (commute feed). Whether an earlier slot lifts open rate is an open question — test with `articles/publish-log.md` data before changing the habit.

---

## Post-Draft Automated Checks

After `draft_ready`, automatically run:

### 1. Insert Image Need Assessment
Check the following conditions:
- [ ] Article length >3000 words?
- [ ] Contains tables?
- [ ] Contains code blocks?
- [ ] Contains mathematical formulas?
- [ ] Contains abstract concepts?

**If 2+ conditions are met** → Ask user:
```
文章长度较长且包含[表格/代码/公式/抽象概念]，建议添加插图增加呼吸感。
建议插图数量：[X] 张
是否需要插图？
```

### 2. Cover Design Approach Proposal
Do not generate cover directly. Instead:
1. Analyze article's core conflict
2. Propose 2 design approaches with rationale
3. Let user choose
4. Then generate based on chosen approach

Example:
```
核心矛盾：你以为是模型累了 vs 其实是验证信号过期

方案 A：进度条对比（最直观）
- 展示代码质量和验证信号的变化趋势
- 优点：直观展示"为什么越写越烂"
- 缺点：相对抽象

方案 B：对比卡片（最符合标题）
- 左右卡片对比"你以为的原因" vs "真正的原因"
- 优点：视觉冲击力强，贴合标题
- 缺点：信息密度较低

你倾向哪个？
```

### 3. Layout Tool Selection (layout 节点前必须确认)

**默认工具（推荐）**：微信公众号 HTML 生成器（基于 gzh-design-skill 基础设施）

**工作流**：
1. 读取 `templates/wechat-components.md`（组件库）
2. 读取 `docs/gongzhonghao/wechat-platform-constraints.md`（平台约束）
3. 读取 `docs/gongzhonghao/wechat-html-generation.md`（生成指令）
4. 生成 `final-article-wechat.html`（纯正文片段）
5. 校验：`python scripts/gzh-tools/validate_gzh_html.py ...`（ERROR 和半角 WARN 清零）
6. 生成预览页：`python scripts/gzh-tools/wrap_preview.py ...`

**交付物**：
- `final-article-wechat.html` — 纯正文片段
- `final-article-wechat_预览.html` — 带「复制到公众号」按钮的预览页

**降级工具**：mdnice CSS（仅当 HTML 生成器不可用时使用，见 `mdnice-workflow.md`；必须在 delivery README 记录 fallback）

## Practical Handoff Rules

- Treat one hot link as source material, not as a topic. Convert links into source clusters, then score HKR before drafting.
- Keep source uncertainty visible through the pipeline. If a claim is based on secondary reporting, mark it as secondary in the article instead of upgrading it into a hard fact.
- The article must reach `article_final` before any visual work. The visual package must use final title, approved claims, and approved image slots.
- Create visual assets in a dedicated output folder with stable filenames. Keep source HTML/CSS or prompts beside rendered assets so images can be regenerated.
- Run visual QA before rich-text layout: dimensions, text overflow, thumbnail readability, image rights, and whether each image carries a visual argument.
- Rich-text layout uses the HTML generator by default: generate `upload-ready/final-article-wechat.html`, validate it, and create `final-article-wechat_预览.html`. `mdnice-theme.css` is the documented fallback when HTML generation is unavailable.
- After layout, create an article delivery index at `articles/<article-slug>/README.md`. It should point to the final article text, final article package, review record, layout deliverable, publish checklist, cover images, and article images.
- Also create `articles/<article-slug>/upload-ready/` and copy only the final publishing files into it: `final-article.md`, the HTML body plus preview (default) or `mdnice-theme.css` (fallback), main cover image, share cover image, share-quote card, and final article images.
- Keep benchmark exports, extraction scripts, research scratch files, and other process artifacts outside the article delivery package. List them separately only when they are useful for audit.
- Clean up temporary crawled HTML and renderer profiles. Commit only reusable source files, final assets, layout files, and documentation.

## upload-ready/ Folder Rules

### Required Files
- `README.md` - Delivery documentation (records `Layout route: html` or `Layout route: mdnice-fallback`, plus the Moments share text)
- `final-article.md` - Final article text
- Layout deliverable (**required**, one route):
  - Default HTML: `final-article-wechat.html` + `final-article-wechat_预览.html`
  - Fallback: `mdnice-theme.css`, see `docs/gongzhonghao/mdnice-workflow.md`
- `01-cover-main-upload-21x9.png` - Main cover (1890x810px)
- `02-cover-share-upload-1x1.png` - Share cover (1080x1080px)
- `0X-share-quote-card-1x1.png` - Share-quote card (1080x1080px, the designed quote as an image; required since 2026-07-09, see `traffic-recovery-plan.md` W3)
- (Optional) `0X-insert-*.png` - Article images (if any)

### Prohibited Files
- ❌ `draft-*.md` (drafts, intermediate versions)
- ❌ `*-review.md` (review reports)
- ❌ `title-strategy.md` (title process artifact)
- ❌ `title-acceptance.md` (title process artifact)
- ❌ `cover-design*.html` (design source files)
- ❌ Old version images (if updated)
- ❌ Extraction scripts, crawler output

### Quality Check
```bash
# Check file count and sizes
Get-ChildItem "articles/<article-slug>/upload-ready" | 
  Select-Object Name, @{Name="Size(KB)";Expression={[math]::Round($_.Length/1KB,1)}}
```

If file count > 8, or files contain `draft`/`review`/`design` keywords, cleanup is needed.

## Routing Rules

- No image planning before `article_final`.
- No rich-text layout before `article_final`.
- No title strategy before content review passes and `review.md` records `Claim status: frozen`.
- No title acceptance before `title-strategy.md` exists.
- No `article_final` before `title-strategy.md` and passing `title-acceptance.md` exist.
- If title acceptance fails, route back to `gzh-title-strategist`; the reviewer does not silently write and approve a replacement.
- No short-video conversion before `article_final`, unless the user explicitly asks for video-only work.
- If article QA returns `revise` or `reject`, route back to article revision.
- If source support is weak, route back to research.
- If visual plan is missing, do not generate cover images directly.
- No `reviewed` before the publish-log D+1 row exists (`articles/publish-log.md`).

## Stage Roles

These are role labels for the responsibilities Claude takes on at each stage within a session. They are not installed skills — do not try to invoke them as skills.

| Stage | Role |
|---|---|
| `topic_discovery` | topic radar (AI HOT crawl + source clustering + HKR scoring) |
| `topic_selected` | topic radar |
| `research_ready` | topic radar plus source tools |
| `angle_ready` | production orchestrator (angle + package assembly) |
| `outline_ready` | article writer |
| `draft_ready` | article writer |
| `content_review_required` | fresh article reviewer; freezes Approved Claims after Must fixes are resolved |
| `title_strategy_required` | `gzh-title-strategist`; writes `title-strategy.md` |
| `title_acceptance_required` | fresh reviewer; writes `title-acceptance.md` |
| `article_final` | production orchestrator after accepted title is copied into `final-article-package.md` |
| `visual_ready` | visual maker (covers + inserts) |
| `layout_ready` | layout maker (HTML default / mdnice fallback) |
| `delivery_ready` | layout maker plus production orchestrator |
| `publish_ready` | layout maker plus final publish QA |
| `published` → `reviewed` | publish-log backfill (D+1 / D+7 data) |
