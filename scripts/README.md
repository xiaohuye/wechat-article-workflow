# Scripts

Automation scripts for quality checks, data processing, and workflow validation.

## Available Scripts

### Quality Checks

#### `check_ai_flavor.py`
Detect AI-generated content patterns.

**Usage:**
```bash
# Setup (first time)
python scripts/check_ai_flavor.py --setup

# Check during writing (per section)
python scripts/check_ai_flavor.py articles/my-article/draft-section1.md --strict

# Check final article
python scripts/check_ai_flavor.py articles/my-article/upload-ready/final-article.md
```

**What it checks:**
- Forbidden phrases (A-class hard fail)
- Limited-frequency phrases (A-class with thresholds)
- Long sentences (>40 characters)
- Dash overuse
- Parentheses overuse
- Vague attribution

**Customization:**
Edit the script to add your domain-specific forbidden phrases.

#### `final_score.py`
Structural quality scoring (floor check, not a substitute for 8-dimension review).

**Usage:**
```bash
python scripts/final_score.py articles/my-article/draft.md
```

**Output:**
- Overall score /100
- Breakdown by dimension
- Pass/fail for ≥85 threshold

**Note**: This is a structural floor. The real content review must be done by a fresh context (human or separate AI session) using `docs/quality-gates.md`.

#### `check_article_package.ps1` (Windows PowerShell)
Validate article package completeness.

**Usage:**
```bash
# Current mode (checks current-workflow compliance)
pwsh scripts/check_article_package.ps1 -Slug my-article

# Legacy mode (for historical articles)
pwsh scripts/check_article_package.ps1 -Slug my-article -Legacy
```

**What it checks:**
- Required files exist
- upload-ready/ has only publishing files
- No drafts or review notes in upload-ready/
- Image filenames are descriptive
- README exists

### Data Processing

#### `backfill_publish_log.py`
Backfill post-publish data into `articles/publish-log.md`.

**Usage:**
```bash
# D+1 backfill
python scripts/backfill_publish_log.py my-article \
  --open-rate 8.5 \
  --reads 156 \
  --likes 12 \
  --shares 5 \
  --source 会话 \
  --recommend 1

# D+7 update (reads only)
python scripts/backfill_publish_log.py my-article \
  --reads 203 \
  --update-only
```

**Required data sources:**
- WeChat Official Account backend statistics

#### `publish_stats.py`
Analyze publish-log data and generate insights.

**Usage:**
```bash
# Run every 5 articles
python scripts/publish_stats.py

# With specific analysis
python scripts/publish_stats.py --hkr-analysis
python scripts/publish_stats.py --title-patterns
```

**Output:**
- Average metrics by title pattern
- HKR score correlation
- Prediction accuracy
- Traffic source breakdown
- Rolling conclusions for `publish-log.md`

### WeChat HTML Tools (`gzh-tools/`)

#### `validate_gzh_html.py`
Validate WeChat-compatible HTML.

**Usage:**
```bash
python scripts/gzh-tools/validate_gzh_html.py \
  articles/my-article/upload-ready/final-article-wechat.html
```

**Checks:**
- No unsupported tags
- No inline styles that WeChat strips
- No position: absolute/fixed
- No external resources
- Proper encoding (UTF-8)

#### `wrap_preview.py`
Wrap HTML fragment into a previewable page with copy button.

**Usage:**
```bash
python scripts/gzh-tools/wrap_preview.py \
  articles/my-article/upload-ready/final-article-wechat.html
```

**Output:**
- `final-article-wechat_预览.html` with:
  - Rendered preview
  - "Copy to WeChat" button
  - Instructions

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Test installation
python scripts/check_ai_flavor.py --help
```

## Customization

### Adding Your Own Checks

Create `scripts/custom_check.py`:

```python
#!/usr/bin/env python3
"""Custom check for your specific needs."""

def check_custom_rule(article_text):
    # Your logic here
    pass

if __name__ == "__main__":
    import sys
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        text = f.read()
    result = check_custom_rule(text)
    print(result)
```

Make it executable:
```bash
chmod +x scripts/custom_check.py
```

### Modifying Thresholds

Edit the script files directly. Look for constants like:

```python
# In check_ai_flavor.py
LONG_SENTENCE_THRESHOLD = 40  # Change to 50 for more lenient
MAX_LONG_SENTENCES = 25       # Change to 35
```

After changing thresholds, document the change in `docs/style-guide.md`.

## CI/CD Integration (Optional)

If you use Git hooks or CI/CD:

```bash
# .git/hooks/pre-commit
#!/bin/bash
python scripts/check_ai_flavor.py articles/*/upload-ready/final-article.md
if [ $? -ne 0 ]; then
    echo "AI flavor check failed. Fix issues before committing."
    exit 1
fi
```

## Troubleshooting

### `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

### `UnicodeDecodeError`
Ensure your article files are UTF-8 encoded.

### Script doesn't run
Check Python version:
```bash
python --version  # Should be 3.8+
```

## Contributing Scripts

If you create useful scripts:
1. Add them to `scripts/`
2. Update this README
3. Add usage examples
4. Submit a PR to the main repo

See `CONTRIBUTING.md` for details.
