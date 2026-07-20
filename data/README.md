# Data Directory

This directory is for research data, crawled content, and temporary files during article production.

## Purpose

- Store source materials (PDFs, HTML, screenshots) during research
- Keep extracted text and intermediate data
- Scratch space for per-article processing

## Gitignore Policy

**Tracked (committed to Git):**
- `.md` and `.json` notes with curated insights
- Organized subdirectories with processed data
- `manifest.md` listing external sources

**Not tracked (gitignored):**
- Crawled HTML files at `data/` root
- Paper PDFs at `data/` root
- Screenshots and images at `data/` root
- Temporary extraction outputs
- API responses (unless curated)

**Reason**: Raw crawled content is disposable after the article ships. Only keep curated insights.

## Organization

```
data/
├── daily-feeds/              # RSS/news aggregation (if using)
│   ├── 2026-07-20.md
│   └── 2026-07-21.md
├── topics/                   # Per-topic research (optional)
│   └── ai-benchmarks/
│       ├── notes.md          # Curated notes
│       └── sources.json      # Source metadata
├── manifest.md               # List of external PDFs/videos
└── [temp files gitignored]   # Crawled HTML, raw PDFs, etc.
```

## Cleanup

After an article is published:
- Move curated notes to the article folder if needed
- Delete temporary files (crawled HTML, extraction outputs)
- Keep only reusable data or research that might inform future articles

## Example Workflow

### Research Phase
```bash
# Crawl source page
curl https://example.com/article > data/temp-article.html

# Extract key info
python scripts/extract_facts.py data/temp-article.html > articles/my-article/source-extract.txt

# Delete temp file after extraction
rm data/temp-article.html
```

### Reusable Data
```bash
# If you frequently reference a dataset
mkdir data/references
echo "Some reusable reference data" > data/references/hkr-weights.json
git add data/references/hkr-weights.json
```

## Best Practices

- **Don't accumulate**: Clean up after each article
- **Curate, don't dump**: If something is worth keeping, summarize it into notes
- **Link, don't copy**: For public sources, link to the URL instead of storing a copy
- **Respect copyright**: Don't commit full PDFs of copyrighted works; list them in `manifest.md` instead
