# Publish Log

This file tracks post-publish data for every article. Used for data-driven rule iteration.

**Purpose:**
- Track which title patterns actually work
- Calibrate HKR scoring weights
- Validate review predictions
- Identify traffic sources and recommendation patterns

**Usage:**
- Create row when article moves to `publish_ready` (before actual publish)
- Backfill at D+1: open rate, reads, likes, shares, main source, recommendation traffic
- Update at D+7: final read count
- Every 5 articles: run `python scripts/publish_stats.py` and update rolling conclusions

## Column Definitions

| Column | Description | When to fill |
|---|---|---|
| 发布日期 | Publish date (YYYY-MM-DD) | At publish_ready |
| 时间 | Publish time (HH:MM) | At publish_ready |
| slug | Article slug | At publish_ready |
| 最终标题 | Final accepted title | At publish_ready |
| 主体 | Has named subject? (yes/no) | At publish_ready |
| 数字 | Has concrete number? (yes/no) | At publish_ready |
| 冲突 | Has conflict/reversal/suspense? (yes/no) | At publish_ready |
| HKR | Hook/Knowledge/Resonance score | At publish_ready |
| 预测档位 | Predicted tier: 顶格≥80 / 中档20-79 / 扑街<20 | From review.md (reviewer's prediction) |
| 打开率 | Open rate (%) | D+1 backfill |
| 阅读(D+1) | Read count at D+1 | D+1 backfill |
| 阅读(D+7) | Read count at D+7 | D+7 update |
| 点赞 | Likes | D+1 backfill |
| 分享 | Shares | D+1 backfill |
| 主要流量来源 | Main traffic source: 会话/朋友圈/看一看/搜一搜/推荐/转发 | D+1 backfill |
| 推荐流量 | Recommendation traffic: 推荐=0 / 推荐>0 | D+1 backfill |
| 备注 | Notes | As needed |

## Sample Data (For Reference)

| 发布日期 | 时间 | slug | 最终标题 | 主体 | 数字 | 冲突 | HKR | 预测档位 | 打开率 | 阅读(D+1) | 阅读(D+7) | 点赞 | 分享 | 主要流量来源 | 推荐流量 | 备注 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-20 | 11:00 | sample-topic-a | Product A released: hits 100k users, but 30% churn | yes | yes | yes | 8/9/7 | 顶格 | 8.5% | 156 | 203 | 12 | 5 | 会话 | 推荐>0 | Example data |
| 2026-07-21 | 11:00 | sample-topic-b | Why does AI fail at long tasks? | no | no | no | 6/8/6 | 中档 | 1.2% | 23 | 31 | 1 | 0 | 会话 | 推荐=0 | Abstract title failed |
| 2026-07-22 | 11:00 | sample-topic-c | Company B acquired for $50M, but founder left | yes | yes | yes | 9/7/8 | 顶格 | 9.1% | 178 | 241 | 18 | 9 | 朋友圈 | 推荐>0 | Strong hook |

**Note**: The above are fictional examples for demonstration only.

---

## Rolling Conclusions

Update this section every 5 articles with insights from `python scripts/publish_stats.py`.

### Current Findings (Sample)

**Last updated**: [Date]
**Sample size**: [N] articles

**Title Pattern Effectiveness:**
- Titles with named subject: avg open rate X%, avg reads Y
- Titles without named subject: avg open rate X%, avg reads Y
- Conclusion: [What the data says]

**HKR Score Correlation:**
- HKR ≥24: avg reads X
- HKR 18-23: avg reads Y
- HKR <18: avg reads Z
- Conclusion: [Adjust weights or keep current]

**Prediction Accuracy:**
- Prediction matches reality: X%
- Overestimated: Y%
- Underestimated: Z%
- Conclusion: [Recalibrate rubric or predictions are accurate]

**Traffic Sources:**
- 会话 (session): X%
- 朋友圈 (moments): Y%
- 推荐 (recommendation): Z%
- Conclusion: [Where readers actually come from]

---

## Your Data Starts Here

| 发布日期 | 时间 | slug | 最终标题 | 主体 | 数字 | 冲突 | HKR | 预测档位 | 打开率 | 阅读(D+1) | 阅读(D+7) | 点赞 | 分享 | 主要流量来源 | 推荐流量 | 备注 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
