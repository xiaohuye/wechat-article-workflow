# Gongzhonghao Quality Gates

## Topic Selection Gates

### Intake Mode

- `news-discovery`: use `/aihot` as the first discovery source, then build a
  source cluster and score the topic.
- `source-led`: when the user already provides a link, PDF, note, transcript, or
  draft, record the source and why AI HOT is not needed for this session.

The two modes share the same research, fact, writing, and publishing gates.

### Fact Verification Hierarchy
1. **Single source → Reject** — News with only one media outlet reporting (e.g., US military AI school bombing story)
2. **Secondary citation → Trace to original** — AI HOT summary → detail page → paper PDF
3. **Academic paper → Download full PDF** — Never rely on abstracts alone; extract key data and quantitative findings

### Saturation Risk Assessment

**Fixed 3-step procedure (added 2026-07-09)** — run all three, record counts and search date in the topic candidate (`Saturation evidence` field):

1. 微信搜一搜: search the topic's core keyword, count Chinese articles in the last 7 days.
2. 知乎: same keyword, count substantive answers/articles (not question stubs).
3. 36氪/科技媒体: same keyword via site search or 微信搜一搜 filtered to media accounts.

**Channel discipline (added 2026-07-09, from the swe-bench-pro-audit run)**:

- **Zero results must be verified**: run a control query guaranteed to have results (e.g., site:zhihu.com OpenAI). If the control also returns zero, the channel is broken — record the step as 待补查, never read a broken channel as "zero saturation".
- Channel fallbacks: 搜一搜 → 搜狗微信 (weixin.sogou.com, note GBK encoding); 知乎/36氪 → search-engine `site:` queries or manual in-app check. A step that cannot be completed is recorded explicitly in the topic candidate with the reason — silent skips are not allowed.

- **Extremely Low**: Zero Chinese media coverage + English discussion <100 posts ✅ Write immediately
- **Low**: 1-3 Chinese articles + no unique angle → Find new angle
- **Medium**: 5+ Chinese articles + repeated angles → Abandon unless counter-intuitive finding exists
- **High (trending/viral)**: decide by angle, not by heat (amended 2026-07-03):
  - Trending + same angle as existing coverage → Abandon immediately.
  - Trending + a mechanism / "why" angle nobody is covering → **Write within 24-48h**. This is the account's differentiation position: fast-news benchmarks report the event, we explain the mechanism. Example: benchmarks publish 「Fable 5 回来了！额度砍半」; we publish 「Fable 5 的额度为什么按 2 倍烧」.

**HKR-to-log rule (added 2026-07-09)**: the selected topic's HKR score goes into the publish-log HKR column when the row is created at publish time. After 10 scored articles, calibrate HKR weights against actual reads (`python scripts/publish_stats.py`).

**Weekly counter-check (added 2026-07-09)**: once a week, scan what benchmark accounts published that AI HOT did not surface; add misses to the topic pool. Guards against single-source blindness — /aihot remains the daily driver, not the only radar.

## Before Drafting

- Topic has HKR score.
- Fact verification completed following hierarchy above.
- Saturation risk assessed.
- Research package includes sources and uncertainty.
- Core angle is explicit.
- Trigger is explicit: why this article starts now.
- Author path has at least two concrete observations, comparisons, doubts, tests, or judgment shifts.
- Concrete objects include at least three named details such as product names, source lines, prices, dates, screenshots, prompts, or policy clauses.
- Source friction includes at least one caution, ambiguity, limitation, or do-not-overclaim note.
- Fair counterpoint is stated before drafting.
- **Material count gate** (added 2026-08-05, from human-writing): when the
  planned draft is ≥1200 characters, the article package must list at least
  five concrete materials, each tagged with its origin (user material, named
  public source, or verifiable process). The five must form an actual
  progression, not five adjacent truisms. Under five → research first, ask at
  most three questions in one round, or shrink to a ~600-character short take.
  Target length, deadline pressure, and "just write it" do not create
  materials. Restating one insight four ways is still one material.

## Title Strategy Generation (required before title acceptance)

Run `gzh-title-strategist` only after content QA Must fixes are resolved and the
`review.md` contains a frozen claim handoff:

- `Claim status: frozen`;
- Approved Claims with source or evidence locations;
- Do-not-overclaim boundaries.

Required output: `articles/<article-slug>/title-strategy.md`, using
`templates/title-strategy-package.md`.

- Follow the upstream groups: four steady/accurate, four click-oriented, three
  professional/authoritative, three data-keyword candidates only when evidence
  exists, and two evergreen candidates.
- Rank the top five on click desire, fact match, audience match,
  differentiation, and long-term value.
- If the facts cannot support a group, record the limitation instead of padding
  the list.
- Never invent a company, product, measurement, outcome, urgency, "official",
  "first", "strongest", or "open source" claim.
- A number is required only where the story has one; lack of a number is not
  permission to create one.
- External title references and multi-account data are associations, not WeChat
  recommendation rules.
- Historical rows must state why they are comparable by topic, reader, article
  type, or title structure. Small or mixed samples must be marked uncertain.

Title-decision precedence:

```text
primary sources + Approved Claims + Do-not-overclaim
-> style-guide.md + quality-gates.md
-> comparable local publish-log rows
-> external title-strategy reference data
```

The external skill's 24-38-character observation does not override this
project's under-30 target.

## Independent Title Acceptance Gate (Hard, added 2026-07-03)

Pass/fail, independent of the review score and the strategist's recommendation.
A fresh context that did not generate the candidates must perform acceptance. A
fail routes back to `gzh-title-strategist` and blocks `article_final`, even at
90+.

- [ ] `title-strategy.md` exists and names the reviewed source.
- [ ] Recommended title matches Approved Claims and Do-not-overclaim.
- [ ] Named subject (company / model / product / person; "AI" alone fails).
- [ ] Concrete number, where the story has one.
- [ ] Conflict, reversal, or suspense.
- [ ] Not a pure abstract question or concept-word title.
- [ ] The hook lives in the main title — the WeChat feed does not show subtitles.
- [ ] Under 30 characters by default. Any exception requires an explicit user decision and documented mobile-readability evidence; external length guidance alone is insufficient.
- [ ] Suspected recommendation-downweight words are removed or consciously accepted in Publishing Risk.
- [ ] Local evidence precedence was followed.

The reviewer writes `articles/<article-slug>/title-acceptance.md`, validates or
rejects the strategist's recommendation, and must not silently generate and
approve a replacement title in the same context.

Full rules: `style-guide.md` → Title Rules. Package templates:
`templates/title-strategy-package.md` and `templates/review-package.md`.
Validation data: `articles/publish-log.md`.

## Article Review Scoring

**Fresh-context rule (added 2026-07-09)**: the 8-dimension review must be produced by a context that did not write the draft — a subagent or new session given only the draft, this rubric, and the primary-source full-text extracts saved during research (for line-by-line fact checking; see node-contracts Research Package → Source extracts). The drafting session reviewing its own draft is systematically soft. `final_score.py` is only a structural floor and cannot substitute for this review.

**Falsifiable-prediction rule (added 2026-07-09)**: every review must state a predicted reads tier (顶格 ≥80 / 中档 20-79 / 扑街 <20) with a one-line reason. **The tier logged to publish-log is the reviewer's** — the drafting context does not predict (its guess anchors the reviewer and is systematically biased). The prediction is scored at D+1 (`python scripts/publish_stats.py`). Three consecutive misses = the rubric has drifted from reality and must be revised (log the revision in `system-optimization-plan.md`). Wrong predictions carry no blame; unfalsifiable reviews do.

| Dimension | Weight |
|---|---:|
| Topic value | 15 |
| Core claim clarity | 15 |
| Logic strength | 20 |
| Evidence and fact reliability | 15 |
| Information density | 10 |
| Reader experience | 10 |
| Human voice and AI-flavor removal | 10 |
| Account fit and publishing risk | 5 |

## Score Rules

- `90+`: ready for title strategy **only if no mandatory fixes remain and the claim handoff is frozen**; visuals still require title acceptance and `article_final`.
- `85-89`: can proceed to title strategy only after listed fixes and a frozen claim handoff.
- `80-84`: must revise before title strategy.
- `<80`: major issues, must rewrite.

**Important**: Score indicates overall quality, not whether fixes are needed. A 91-point article with 3 mandatory fixes must complete those fixes before title strategy. High score means "strong foundation," not "problems can be ignored." Title acceptance is separate from the score: content quality cannot buy back a dead title, and a strategist recommendation cannot approve itself.

## Mandatory Checks

### Fact Check

- Data, dates, names, product claims, quotations, and source references are checked.
- Unverified claims are either removed or marked as uncertain.
- **Time-anchor check** (added 2026-07-09): verify what each time expression modifies in the source. A window attached to one fact (e.g., "8 个月" modifying a pass-rate rise) must not be reused to anchor a different event (e.g., the gap between two audits). This was the exact miss the first fresh-context review caught.
- **Conditional-mood check** (added 2026-07-09): source conditionals ("would fail", "if a model...") must stay conditional in the article — do not upgrade them into completed events.
- **Multiplier check** (added 2026-07-09): 倍数表述（翻 X 倍 / 涨 X 倍）must be recomputed from raw numbers or replaced with the raw number pair. Chinese multiplier phrasing is ambiguous by default; prefer 「从 23.3% 到 80.3%」 over 「翻了 X 倍」.
- **Product-status staging** (added 2026-08-05, from human-writing reality.md):
  for news/product claims, record which stage each capability is in —
  已开放 / 邀请测试 / 宣布即将提供 / 长期愿景 / 行业猜测. Titles may only reach
  as far as the current fact allows; a 「尚未开放」 admission in the body cannot
  rescue a title that already oversold. An official announcement answers "what
  the publisher wants readers to believe"; the article must also answer "what
  an ordinary reader actually encounters".
- **Sequence vs. causation vs. motive** (added 2026-08-05, from human-writing
  reality.md): 先后 only proves order. Do not upgrade it to causation
  （于是/因此/这让他决定） or to motive (inner monologue) without source support.
- **Material identity tagging** (added 2026-08-05, from human-writing
  reality.md): during research, tag each key material as one of five classes —
  (1) directly proven by a reliable source, (2) self-statement by the company
  / institution / person involved, (3) third-party recollection or media
  summary, (4) author inference from materials, (5) currently unknown. Record
  time, source, and 口径. Classes 2-3 must carry attribution at first
  appearance in the article; class 5 gets stated once in the body only when
  the gap changes the reader's judgment.

### Logic Check

- Core claim is clear.
- Each section supports the core claim.
- No concept switching.
- No causal leap.
- No conclusion exceeds evidence.

### AI-Flavor Check

- **Pattern checklist authority**: `docs/gongzhonghao/ai-flavor-patterns.md` (adapted from Humanizer-zh's 24 patterns, added 2026-07-09; human-writing detection items added 2026-08-05, see `docs/gongzhonghao/human-writing-integration.md`). Script layer (`python scripts/check_ai_flavor.py`) enforces class A (hard fail) and class B (warnings); this manual pass covers class C items listed there.
- **Prose revision pass** (added 2026-08-05): after the draft is complete, run the human-writing revision passes recorded in `templates/review-package.md` → Prose revision pass (compression test, per-paragraph material source, ending test, read-aloud) before the review is finalized.
- **Shareable-quote adjudication**: the Interaction Design Check below requires exactly 1 designed shareable quote (blockquote + bold). Humanizer's "delete quotable lines" rule applies to everything else — keep the 1 designed quote, rewrite any other accidental aphorisms.
- Remove generic motivational phrasing.
- Remove over-neat three-part rhythm when it feels mechanical.
- Add concrete observation, scene, or author judgment where needed.
- Avoid smooth summaries that contain no new information.
- Check whether the author is visible on the page. If the draft only reports sources and conclusions, route back to revision.
- Check whether evidence arrives with judgment: source detail, implication, limitation, and safe conclusion.
- Do not treat casual wording as de-AI-flavoring. The fix is usually more author path, not slang.
- **For paper/research analysis**: Replace "the paper shows/describes/reveals/demonstrates" with direct fact statements. Let data speak for itself. If such phrases appear more than 3 times, flag for revision.

**Example fix**:
- ❌ "The paper compared GPT-5.5's two runs: the first run hired aggressively, the second run laid off staff."
- ✅ "More extreme is the decision path comparison: GPT-5.5 at day 120, first run hired aggressively, second run laid off staff."

### Human Originality Check

- Opening starts from a trigger, question, scene, test, or surprising source detail, not only an abstract thesis.
- Major sections contain source friction or author judgment, not just clean evidence summaries.
- The draft contains a fair counterpoint or caution where the claim could be overread.
- Ending callbacks to the opening trigger, object, or question.
- **Author judgment layer exists**: For research/paper analysis articles, check for reality analogies ("this reminds me of..."), assumption reflections ("this assumption fails because..."), or practical implications ("for product managers, this means..."). If the article only contains "paper says + data + conclusion" without author perspective, route to revision.
- **Model-swappable test** (added 2026-08-05, from human-writing revision.md):
  mark every paragraph that any other model could have written verbatim.
  Those paragraphs get a material source, an author trade-off, or a concrete
  object added — or get cut. Voice comes from choices, not from sprinkled
  「我觉得」. This is the sharpest single check for residual AI flavor and
  belongs to the fresh-context reviewer.

**Common failure pattern for paper analysis**:
- Overuse of "the paper shows/describes/reveals" (>3 instances)
- No connection between research findings and real-world scenarios
- Missing "why this matters now" or "what this changes"

If this check fails, the article cannot be marked `article_final` even if facts and logic are acceptable.

## After Draft Completion

### Insert Image Assessment
Automatically evaluate whether insert images are needed:
- [ ] Article length >3000 words?
- [ ] Contains tables (data comparison)?
- [ ] Contains code blocks (technical examples)?
- [ ] Contains mathematical formulas (0.95^10, percentages)?
- [ ] Contains abstract concepts (verification horizon, signal saturation)?

**If 2 or more are true → Proactively suggest insert images**

### Insert Image Type Selection
- **Comparison cards** ← Cognitive conflict (you think vs. actually)
- **Flow diagrams** ← Error accumulation, segmented verification
- **Data visualization** ← Four verifier types, failure boundaries
- **Code example visualization** ← Test pass vs. real input

### Insert Image Quantity
- <3000 words: 1 image
- 3000-5000 words: 2-3 images
- 5000+ words: 3-5 images

### Cover Image Design Process

**Step 1: Propose 2 design approaches**
- Approach A: Most intuitive visualization (progress bar, line chart)
- Approach B: Most aligned with title structure (comparison cards)
- **Let user choose** — do not decide unilaterally

Rationale:
- User knows target reader expectations better
- User knows account visual style better
- User's intuitive judgment often beats technical analysis

**Step 2: Post-generation checks**
- [ ] Viewed at actual size (not just editor preview)?
- [ ] Text and icons overlapping?
- [ ] Thumbnail state (100x50px) clear?

**Step 3: Iterate fixes**
- Text overlap → Adjust spacing, reduce font size
- Thumbnail unclear → Enlarge key elements, enhance contrast
- Do not exceed 3 iterations (design direction wrong, restart)

### Reader Experience Check

- Opening creates a reason to continue.
- Every 3-5 paragraphs advances the argument.
- Long explanation blocks are broken up.
- Ending has a useful callback or decision point.

### Interaction Design Check (added 2026-07-03, targeting low engagement rate)

Triggered by data: 102-read articles had 0-4 likes and 0 shares. Readers finish but don't interact.

- [ ] **Opening has reader trigger** (first 3 paragraphs): "你是不是也……" or a concrete scenario readers can map to their own experience. Do not start with abstract data or author's observation only.
- [ ] **At least 1 shareable quote**: a one-sentence insight that works standalone, visually reinforced (blockquote + bold + spacing). Test: "Would I copy-paste this to share?" If no, add one.
- [ ] **"What this means for you" appears early** (within first 1/3 of article, not only at the end): readers need to know why they should care before they invest attention.
- [ ] **Clear CTA at the end** (after signature, before data sources): explicit interaction prompt — like/share/comment guidance. Template in style-guide Fixed Signature section.
- [ ] **Share-quote card generated** (added 2026-07-09): the one designed quote doubles as a 1080x1080 card image in `upload-ready/` (`0X-share-quote-card-1x1.png`).
- [ ] **Moments share text in delivery README** (added 2026-07-09): one ready-to-paste recommendation sentence, so the author's own first-hop share costs zero effort.

If any item fails, route back to revision before layout.

### Publishing Risk Check

- Title is not misleading.
- Sensitive claims are softened or sourced.
- Image rights are clear.
- Medical, legal, finance, or investment advice is not overclaimed.
- Suspected recommendation-downweight words are avoided or consciously accepted (added 2026-07-09). Known suspects from publish-log data: 监控、解禁 (anthropic-fable-unlock, 2 reads). Append new suspects here with the article that raised them.
- AI-content labeling follows the user's standing decision in `traffic-recovery-plan.md` W2 — do not re-decide per article.

## Mandatory Fix List Output Format

When score is 85-89 or when specific issues are found (regardless of score), output:

### Mandatory Fixes (Must complete before visual production)
- [ ] Specific issue 1 (with line number or paragraph identifier)
- [ ] Specific issue 2
- [ ] ...

### Optional Improvements (Does not block publication)
- [ ] Improvement 1
- [ ] ...

Do not output vague statements like "need to optimize phrasing." Always provide:
- Specific location (line number / first sentence of paragraph)
- Issue category (data verification / phrasing / content gap)
- Suggested fix (if clear solution exists)

**Example**:
- ✅ "Line 50: Change '论文对比了' to '更极端的是决策路径对比'"
- ❌ "The phrasing needs improvement"
