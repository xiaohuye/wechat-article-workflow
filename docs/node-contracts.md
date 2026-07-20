# Gongzhonghao Node Contracts

## Topic Candidate

```text
Topic:
Intake mode: news-discovery / source-led
AI HOT status: fetched / skipped with reason
Source cluster:
- title:
- url or source:
- source type:
- date:
Why it matters:
Target reader:
Core tension:
Possible angles:
HKR score:
- curiosity:
- knowledge:
- resonance:
Evidence strength:
Saturation risk:
Saturation evidence: 搜一搜 N 条 / 知乎 N 条 / 36氪 N 条 (检索日期; procedure in quality-gates.md)
Suggested action: watch / write / reject
Research gaps:
```

## Research Package

```text
Topic:
Selected angle:
Target reader:
Source items:
- source:
- url:
- date:
- key facts:
- usable quotes:
- uncertainty:
Source extracts: (primary-source full text saved locally, e.g. data/<topic>-extracted.txt — gitignored scratch; path required here, handed to the fresh-context review for line-by-line fact checking)
Known facts:
Open questions:
Author observations:
Source friction:
Fair counterpoint:
Do-not-overclaim:
```

## Article Package

```text
Topic:
Audience:
Article archetype:
Core claim:
Reader promise:
Source material:
Personal observation:
Trigger:
Author path:
Concrete objects:
Source friction:
Fair counterpoint:
Do-not-overclaim:
Ending callback:
Outline:
Draft:
Title candidates: (early hypotheses only; not the final pre-publication decision)
Image slots:
Quality notes:
```

## Title Strategy Package

Store as `articles/<article-slug>/title-strategy.md`. This is the authoritative
pre-final title artifact and stays outside `upload-ready/`.

```text
Reviewed source:
Claims source: review.md
Claim status: frozen
Approved Claims:
Do-not-overclaim:
Content type:
Primary reader motivation:
Title angle:
Local rule precedence:
1. Primary sources + Approved Claims + Do-not-overclaim
2. style-guide.md + quality-gates.md
3. Comparable local publish-log evidence
4. External title-strategy reference data
Candidate groups:
- Steady and accurate: 4
- Click-oriented: 4
- Professional and authoritative: 3
- Data keyword: 3 (only with evidence)
- Evergreen: 2
Top-five scorecard:
- Candidate:
  - Click desire: 1-5
  - Fact match: 1-5
  - Audience match: 1-5
  - Differentiation: 1-5
  - Long-term value: 1-5
  - Total: /25
  - Risk notes:
Recommended title:
Recommendation reason:
Backup title 1 + use case:
Backup title 2 + use case:
Approved-claim check:
Local hard-gate precheck:
Length check:
Publishing-risk check:
Historical evidence used:
- Comparable rows:
- Why comparable:
- Sample limits:
- External associations:
Uncertainty:
Reviewer handoff:
```

Follow the upstream group counts. Omit the data-keyword group when evidence is
absent. If stable facts cannot support a group, record the limitation instead of
inventing numbers, entities, outcomes, or urgency.

## Content Review Package

Store as `articles/<article-slug>/review.md`. This package owns content quality
and freezes the title-safe claims after all Must fixes are resolved.

```text
Reviewed source:
Gate decision: pass / revise / reject
Overall score:
Review context: fresh context that did not write the draft
Claim status: frozen / revise-required
Approved Claims:
- Claim:
  - Source:
  - Evidence location:
Do-not-overclaim:
Predicted reads tier: 顶格 / 中档 / 扑街 + one-line reason (logged to publish-log 预测档位 column; tiers: ≥80 / 20-79 / <20)
Must fix:
Should improve:
Fact check:
Logic check:
AI-flavor check:
Reader experience:
Account voice:
Publishing risk:
Recommended next action:
```

`Claim status: frozen` is allowed only when the content gate passes and all Must
fixes are resolved. A frozen claim list is the mandatory input to
`title-strategy.md`.

## Title Acceptance Package

Store as `articles/<article-slug>/title-acceptance.md`. The acceptance context
must not be the context that generated `title-strategy.md`.

```text
Reviewed source:
Title strategy source:
Recommended title:
Accepted title:
Acceptance context: fresh context that did not generate the candidates
Approved-claim check:
Do-not-overclaim check:
Local length check:
Evidence-precedence check:
Publishing-risk check:
Gate decision: pass / fail
Title gate: pass / fail
Failure reasons:
Failure route: title_strategy_required
Accepted title:
Recommended next action:
```

The acceptance package validates or rejects the recommendation. It does not
silently generate and approve a replacement title.

## Final Article Package

Store as `articles/<article-slug>/final-article-package.md`. `Final title` must
match the accepted title byte-for-byte after Markdown marker normalization.

```text
Title strategy source:
Title acceptance source:
Final title: (accepted recommendation; must pass style-guide Title Hard Requirements)
Subtitle or summary: (article-page only; the feed does NOT show it — never park the hook here)
Final article:
Approved claims:
Image slots:
Pull quotes:
Suggested cover direction:
Publishing notes:
```

## Visual Package

```text
Platform:
Ratio:
Style mode:
Article source:
Cover direction:
Image slots:
Assets:
Page plan:
Output names:
QA result:
```

## Layout Package

```text
Final article source:
Layout route: html / mdnice-fallback
HTML body path: `final-article-wechat.html` (default route)
HTML preview path: `final-article-wechat_预览.html` (default route)
CSS theme path: `mdnice-theme.css` (fallback only)
Image slots:
Style profile:
Mobile readability notes:
Publish checklist:
```

## Article Delivery Package

```text
Article slug:
Article angle:
Upload-ready folder:
Current publishing candidate:
- final article text:
- content review:
- title strategy:
- title acceptance:
- final article package:
- layout route:
- HTML body:
- local preview:
- CSS fallback:
- layout package:
- publish checklist:
Image assets:
- main cover:
- share cover:
- article images:
Upload-ready files:
- final-article.md:
- final-article-wechat.html:
- final-article-wechat_预览.html:
- mdnice-theme.css (fallback only):
- main cover:
- share cover:
- article images:
Older versions:
Process artifacts: (includes review.md, title-strategy.md, title-acceptance.md,
and final-article-package.md; never copy them into upload-ready/)
Delivery notes:
```

## Publish Log Entry (added 2026-07-03)

Create one row per publishing candidate when it moves from `delivery_ready` to
`publish_ready`. After publication, backfill at D+1 and update at D+7.

```text
发布日期:
时间:
slug:
最终标题:
主体: yes / no
数字: yes / no
冲突: yes / no
HKR:
预测档位: 顶格 / 中档 / 扑街
打开率:
阅读(D+1):
阅读(D+7):
点赞:
分享:
主要流量来源: 会话 / 朋友圈 / 看一看 / 搜一搜 / 推荐 / 转发
推荐流量: 推荐=0 / 推荐>0
备注:
```

The Markdown table uses these explicit headers. `backfill_publish_log.py` and
`publish_stats.py` resolve fields from the header names, not fixed column
positions. The article is not `reviewed` until its publish-log row has D+1 data.
Every 5 articles, update the rolling conclusion and reconcile it with the
style-guide title rules.
