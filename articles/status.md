# Article Status Registry

This is the single source of truth for article status. `active` articles must follow the current canonical workflow; `legacy-*` are for historical archive only, not as templates for new articles.

| slug | class | current stage | publish-log | notes |
|---|---|---|---|---|
| sample-article | example | delivery_ready | no | Complete example in examples/ directory |

## Status Definitions

- `active`: Articles in progress following current workflow
- `active-migration`: Existing article packages being brought to current standards
- `legacy-published`: Published historical articles, not rewritten to new standards
- `legacy-incomplete`: Historical files exist, but cannot prove complete publishing pipeline
- `topic-inventory`: Topic candidates only, not in delivery pipeline
- `example`: Sample articles for documentation

## How to Use This File

### When Starting a New Article

1. Create article directory: `mkdir articles/your-article-slug`
2. Add row to this table:
```markdown
| your-article-slug | active | topic_selected | no | [Brief description] |
```

### As Article Progresses

Update the `current stage` column:
- `topic_selected`
- `research_ready`
- `draft_ready`
- `content_review_required`
- `title_strategy_required`
- `title_acceptance_required`
- `article_final`
- `visual_ready`
- `layout_ready`
- `delivery_ready`
- `publish_ready`
- `published`
- `reviewed` (after D+1 data backfill)

### When Article is Published

1. Change `publish-log` to `yes`
2. Add row in `articles/publish-log.md`
3. Change stage to `published`
4. After D+1 backfill, change stage to `reviewed`

## Clean Up Policy

- `legacy-incomplete` articles can be archived after 6 months
- `topic-inventory` items can be dropped after 3 months if not started
- `active` articles stalled over 1 month should be reviewed and either resumed or archived
