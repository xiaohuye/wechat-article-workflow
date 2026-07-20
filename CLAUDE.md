# CLAUDE.md

This project produces WeChat Official Account articles using a quality-gated production workflow.

Claude should follow this file before drafting, reviewing, laying out, or delivering any article.

## Read First

Before starting article work, read these files in order:

1. `docs/README.md`
2. `articles/status.md`
3. `docs/workflow.md`
4. `docs/node-contracts.md`
5. `docs/quality-gates.md`
6. `docs/style-guide.md`
7. `docs/source-ingestion.md`
8. The template for the current node from `templates/`

Use templates from `templates/` when producing node packages.

## Non-Negotiable Workflow

**Choose the intake mode before starting:**

```
news-discovery -> fetch from configured news source
source-led     -> record the user-provided source and why auto-fetch is skipped
```

Automatic news fetching is mandatory for news/topic discovery. It is not mandatory when the user already provides a link, PDF, notes, transcript, or draft; source-led sessions must record the reason for skipping it.

**DO NOT** jump directly from source material to final article.

Default route:

```text
intake mode decision
-> news source fetch or source-led intake
-> topic / source intake
-> topic candidate or research package
-> article package
-> draft
-> content review + frozen Approved Claims
-> title strategy -> title-strategy.md
-> independent title acceptance -> title-acceptance.md
-> final article package -> final-article-package.md
-> article_final
-> visual package
-> rich-text layout
-> upload-ready delivery folder
-> publish-log row
```

Hard gates:

- No `title-strategy.md` before `review.md` contains `Claim status: frozen`,
  Approved Claims, and Do-not-overclaim.
- No `title-acceptance.md` before `title-strategy.md` exists.
- No `article_final` before `title-strategy.md` and passing `title-acceptance.md`
  exist and `final-article-package.md` references both.
- No cover images before `article_final`.
- No rich-text layout before `article_final`.
- No short-video conversion before `article_final`, unless explicitly requested.
- No `upload-ready/` folder means the article is not finished.
- If facts are uncertain, mark uncertainty instead of upgrading it into certainty.
- If the draft lacks human originality, route back to revision even if it is fluent.
- After publishing, the article is not `reviewed` until its D+1 row exists in `articles/publish-log.md`.

## Human Originality Rule

Every article must show a visible author path.

Before drafting, collect:

- Trigger: why this article starts now.
- Author path: what was noticed, tried, compared, doubted, or changed.
- Concrete objects: names, dates, prices, screenshots, quotes, prompts, policy clauses, UI details, or source lines.
- Source friction: what is uncertain, secondary, incomplete, or easy to exaggerate.
- Fair counterpoint: the strongest reasonable objection.
- Do-not-overclaim: claims the article must not make.
- Ending callback: the object or question the ending returns to.

Do not fake personal anecdotes. If there is no real observation, use source friction and author judgment instead.

## Writing Voice

Define your writing voice in `docs/style-guide.md`. 

All styles must obey the Human Originality Rule and pass the same quality gates.

Avoid:

- report-style openings that reveal the final conclusion before the trigger,
- generic slogans,
- empty three-part structures,
- casual slang used only to hide AI flavor,
- smooth summaries that add no new judgment.

## Delivery Rule

Each article must have:

```text
articles/status.md
articles/<article-slug>/README.md
articles/<article-slug>/upload-ready/
```

`upload-ready/` must contain only files needed for publishing:

- `final-article.md`
- default layout: `final-article-wechat.html` + `final-article-wechat_预览.html`
- fallback layout: `mdnice-theme.css` (only when HTML is unavailable)
- main cover image
- share cover image
- share-quote card image (1:1, the designed quote as an image)
- final article images
- `README.md` (includes the Moments share text)

Do not put benchmark exports, drafts, review notes, scripts, or analysis files inside `upload-ready/`.

Use clear image filenames that say where each image is used, for example:

```text
01-cover-main-upload-21x9.png
02-cover-share-upload-1x1.png
03-insert-after-reading-map-four-bills.png
04-insert-before-final-section-visible-hidden-price.png
```

## Repository Layout

```text
articles/<slug>/               one article: process files + deliverables
  topic-candidate.md / research-package.md / article-package.md / draft.md /
  review.md / title-strategy.md / title-acceptance.md / visual-plan.md /
  final-article-package.md
                                                   (no slug prefix inside the folder)
  upload-ready/                publishing files only
articles/publish-log.md        post-publish data loop
articles/manifest.md + *.pdf   local source PDFs (PDFs gitignored, listed in manifest)
data/                          research sources: only .md/.json notes and curated
                               subfolders are tracked; crawled HTML, paper PDFs,
                               screenshots, extracted text at data/ root are
                               gitignored scratch — delete after the article ships
scripts/                       reusable tools; per-article generators named by topic
docs/ + templates/             rules and templates
skills/                        installed skills (if any)
```

Do not leave loose files at the `articles/` root. New files go into the owning article folder; scratch that belongs to no article goes to `data/` root (gitignored).

## Final Check

Before saying the work is done:

1. Verify the required article package files exist.
2. Verify `upload-ready/` exists and has only publishing files.
3. Verify image filenames explain where they are used.
4. Verify `review.md` has a frozen claim handoff.
5. Verify `title-strategy.md` exists, `title-acceptance.md` is independent and
   passes, and the accepted title is copied into `final-article-package.md`.
6. Verify no placeholder text remains.
7. Run `scripts/check_article_package.ps1 -Slug <slug>` or equivalent check script.
8. Report the exact `upload-ready/` path.
9. Remind the user of the publish timing and the D+1 publish-log backfill.
