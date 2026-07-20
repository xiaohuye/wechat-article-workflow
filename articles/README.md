# Article Directory

This directory contains all your articles in production and published articles.

## Directory Structure

Each article gets its own directory:

```
articles/
├── status.md                    # Article status registry (required)
├── publish-log.md               # Post-publish data tracking (required)
├── my-first-article/            # Article folder (slug as directory name)
│   ├── topic-candidate.md      # Selection stage
│   ├── research-package.md     # Research stage
│   ├── article-package.md      # Package stage
│   ├── draft.md                # Draft stage
│   ├── review.md               # Review stage (frozen claims)
│   ├── title-strategy.md       # Title strategy stage
│   ├── title-acceptance.md     # Title acceptance stage
│   ├── final-article-package.md # Final package
│   ├── visual-plan.md          # Visual planning
│   ├── README.md               # Article index
│   └── upload-ready/           # Publishing files only
│       ├── README.md
│       ├── final-article.md
│       ├── final-article-wechat.html
│       ├── final-article-wechat_预览.html
│       ├── 01-cover-main-upload-21x9.png
│       ├── 02-cover-share-upload-1x1.png
│       └── 03-share-quote-card-1x1.png
└── another-article/
    └── ...
```

## File Naming

### Article Slug (Directory Name)

Use kebab-case for directory names:
- ✅ `ai-coding-verification-horizon`
- ✅ `fable-5-freelance-audit`
- ❌ `AI_coding_问题`
- ❌ `article-2026-07-20`

**Guidelines:**
- All lowercase
- English words with hyphens
- No dates (dates go in publish-log)
- Descriptive but concise (3-5 words)

### Process Files (Inside Article Directory)

Standard names (don't change):
- `topic-candidate.md`
- `research-package.md`
- `article-package.md`
- `draft.md`
- `review.md`
- `title-strategy.md`
- `title-acceptance.md`
- `final-article-package.md`

### Publishing Files (Inside upload-ready/)

Use descriptive names:
- `01-cover-main-upload-21x9.png` - Main cover (1890x810)
- `02-cover-share-upload-1x1.png` - Share cover (1080x1080)
- `03-share-quote-card-1x1.png` - Quote card (1080x1080)
- `04-insert-[description].png` - Article images (numbered and described)

**Why descriptive names?**
- You know exactly where to upload each file
- Team members can understand without asking
- No confusion 2 months later

## What Goes Where

### ✅ Inside Article Directory (Not upload-ready)

Process artifacts:
- Topic candidate
- Research package
- Draft versions
- Review notes
- Title strategy
- Title acceptance
- Visual planning docs
- Source extracts
- Benchmark exports

### ✅ Inside upload-ready/

**ONLY files needed for publishing:**
- Final article text (`.md`)
- Rich-text layout (`.html` or `.css`)
- Cover images
- Article images
- README with publishing instructions

### ❌ Don't Put in upload-ready/

- Draft versions
- Review notes
- Title strategy documents
- Old image versions
- Scripts or tools
- Research materials

## Article Lifecycle

### 1. Create Directory
```bash
mkdir articles/your-article-slug
```

### 2. Add to Status Registry
Edit `articles/status.md`:
```markdown
| your-article-slug | active | topic_selected | no | Brief description |
```

### 3. Progress Through Stages
Follow `docs/workflow.md`, creating each node's output file.

### 4. Create upload-ready/
```bash
mkdir articles/your-article-slug/upload-ready
```

Copy only publishing files into it.

### 5. Publish
Run final checks, publish, create publish-log row.

### 6. Backfill Data
At D+1 and D+7, update `articles/publish-log.md`.

## Status Registry

**Single source of truth**: `articles/status.md`

- Track every article's current stage
- Know what's in progress
- Identify stalled articles

Update it as your article progresses through the workflow.

## Publish Log

**Data-driven iteration**: `articles/publish-log.md`

- One row per published article
- Backfill at D+1 and D+7
- Every 5 articles: analyze and update rolling conclusions
- Use data to improve rules in `docs/style-guide.md`

## Clean Workspace

**Keep it tidy:**
- One article = one directory
- No loose files at `articles/` root
- Delete temp files after article ships
- Archive old articles if needed (move to `articles/archive/`)

## Example Complete Article

See `examples/sample-article/` for a complete example with all workflow files.
