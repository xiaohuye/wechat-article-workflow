# Gongzhonghao Style Guide

## Account Positioning

Define your account positioning here:

**Your Account Positioning:**
- **Content Direction**: [Fill in: AI tools / Product design / Frontend tech / Education / ...]
- **Target Reader**: [Fill in: Developers / Product managers / Entrepreneurs / Students / ...]
- **Differentiation Angle**: [Fill in: Mechanism explanation / Practical tutorials / Trend analysis / ...]
- **Update Frequency**: [Fill in: 1-2 posts per week / ...]

**Example:**
```
Content Direction: AI tools and cognition methods with in-depth analysis
Target Reader: Product managers and independent developers interested in AI
Differentiation Angle: Mechanism explanation over event reporting
Update Frequency: 1-2 posts per week
```

## How to Define Your Writing Voice

This workflow supports multiple writing styles, but all styles must obey the `Human Originality Rule` and pass the same quality gates.

### Recommended Steps

1. **Find Reference Accounts**: List 2-3 accounts you admire, analyze their:
   - Opening approach (data-first / scenario-driven / question-led)
   - Author presence (strong personal narrative / objective analysis / mixed)
   - Sentence rhythm (dense short sentences / mixed lengths / longer sentences)

2. **Define Your Baseline Voice**:
   - Default style: [Fast event framing / Deep analysis / Practice sharing]
   - Author presence level: [Low / Medium / High]
   - Professional vs. Approachable: [Technical / Balanced / Plain language]

3. **Create Your Style Profile**:

```markdown
## Your Default Writing Style

- **Opening approach**: [Data-first / Scenario-driven / Question-led]
- **Author presence**: [Strong personal narrative / Objective analysis / Mixed]
- **Sentence rhythm**: [Dense short sentences / Mixed lengths / Longer sentences]
- **Professional level**: [Technical terms / Balanced / Plain language]
```

## Voice

- Clear, concrete, and opinionated.
- Prefer grounded observation over slogans.
- Explain concepts through real situations before naming abstractions.
- Keep technical terms when they are useful, but define them plainly.
- Make the author visible: what was noticed, tried, compared, doubted, or changed after reading the sources.
- Keep controlled friction in the prose. It is useful to say when a number is easy to overread, when a source is secondary, or when a conclusion needs caution.

## Article Rhythm

- Start with a concrete scene, tension, or question.
- State the reader promise early.
- Use short paragraphs.
- Alternate observation, explanation, and implication.
- End with a callback, decision, or practical transfer question.
- Do not open with the final thesis if the article can open with the trigger that made the topic worth writing.
- Let evidence arrive as a trail: source detail, what it seems to imply, why that implication may be too strong, and what can still be safely concluded.

### Opening Rhythm Pattern

The first 3 paragraphs decide whether feed readers stay. Effective pattern:

- Paragraph 1: one-sentence striking fact, no background.
- Paragraph 2: a single number may stand alone as its own paragraph.
- Paragraph 3-4: explain the number, name the source and date.
- Keep paragraphs to 1-2 sentences in the opening; longer analytical paragraphs belong in the middle sections.

### Reader Trigger in Opening

Before diving into data or author observation, add a **reader trigger** in the first 3 paragraphs — a scenario the target reader can map to their own experience.

**Templates**:
- "Have you encountered this situation..."
- "Last week I [did something], and [problem occurred]"
- "Many people tell me..."

**Example**:
- ❌ "I saw two AI benchmark data points today, my first reaction was..." ← Author's trigger
- ✅ "Have you encountered this: AI-generated code runs, but something feels off? I saw two benchmark data points today..." ← Reader's trigger + author's observation

**Rule**: The opening should make the reader think "this is about me" before they see the data. Build resonance first, then deliver insight.

### Shareable Quote Placement

Every article needs at least **1 shareable quote** — a one-sentence insight that works standalone, visually reinforced.

**Criteria**:
- Can be understood without surrounding context
- Captures the core tension or insight
- 15-25 characters (fits a WeChat share card)

**Format**:
```markdown
> **The real question isn't "will AI replace you," but "can you keep up with its evolution."**
```

- Use blockquote (`>`) + bold
- Leave blank lines before and after
- Place in the middle section (after data, before "what this means for you")

**Test**: Would you copy-paste this to share? If no, it's not shareable yet.

### Reader-Question Advancement (added 2026-08-05, from human-writing)

Paragraphs advance on the reader's next question, not on a pre-built
起承转合 skeleton. After finishing a paragraph, ask one question: what does
the reader most want to know now?

Five natural advancement relations (alternate freely; never freeze them into
a fixed five-section frame):

- Tell what happened → the reader asks why.
- Give a judgment → the reader asks what it rests on.
- Show someone's situation → the reader asks what they did next.
- Explain the usual case → the reader asks what is different this time.
- Give the result → the reader asks where it went wrong in the middle.

Rules:

- The next paragraph picks up an object, action, or result from the previous
  one. Do not bridge with signposts like 「更深一层」「真正的问题是」.
- Do not open by naming the article's categories (两个成本、三层原因、四个
  阶段). Classification comes from the materials, not instead of the article.
- A detour must grow from a word in front of it and come back carrying one
  new thing (evidence, a scale, a counterexample). If the original judgment
  stands untouched after the detour, it was a knowledge exhibition — cut it.

## Sentence-Level Rhythm (added 2026-08-05, from human-writing)

Structure rules above govern the article; these govern the sentence. Source:
`docs/gongzhonghao/human-writing-source/references/forum-prose.md` (MIT);
integration notes and adjudications in
`docs/gongzhonghao/human-writing-integration.md`.

- **Main trunk first**: put the actor and the action at the front; hang time,
  cause, condition, and examples after it. A sentence with three or four 「的」
  before the noun should be rebuilt.
  - ❌ 在经历了长达数年且始终缺乏稳定收入来源的反复尝试以后，最终促使他改变原有方向的，是一次来自老同事的邀请。
  - ✅ 他折腾了几年，一直没挣到稳定的钱。后来老同事找过来，问他愿不愿意一起做项目，他才换了方向。
- **Cut conjunctions by half**: 因为/所以/但是/同时/此外/然而 — Chinese clauses
  join on word order and sense. Delete half; if reading doesn't break, don't
  put them back. Script flag: `conj_density` (>7 per 1000 characters).
- **De-nominalize verbs**: 「进行了调整」→「改了」, 「实现了收入的增长」→「多挣了多少」.
  Script flag: `nominalization`.
- **Sentence length needs highs and lows**: human prose puts a 10-character
  sentence next to a 40-character one. Script flag: `sentence_cv` (<0.42 means
  every sentence is the same size).
- **Repeat the word that deserves repeating**: a keyword can appear four times
  in one paragraph. Cycling synonyms to dodge repetition reads slick, not
  human.
- **Knowledge appears where it is needed**: don't dump background up front.
  Explain a number when the reader asks about money; explain a rule when a
  person runs into it. A detour must come back carrying one new thing
  (evidence, a scale, a counterexample), or it is a knowledge exhibition.
- **Stop when the reader can catch up**: when the action, quote, or data
  already carries the feeling, do not append an explanation sentence. Related:
  AI-flavor A5「句尾肤浅分析」.
- **Judgment from the front**: state the judgment, then the grounds. Do not
  stage a wrong answer first just to knock it down (「不是A而是B」and variants
  are budget-limited and action-level-checked; see
  `docs/gongzhonghao/ai-flavor-patterns.md` conflict adjudications — calibrate
  the budget against your own published articles).

## Fixed Signature

Every article ends with the same one-line persona signature before the CTA.

**Your Signature Template:**

```
I'm [Your Name/Nickname], [Your Identity], [Your Characteristic].
```

**Examples:**
- I'm Zhang San, independent developer, building one small tool every day.
- I'm Li Si, frontend architect, focused on performance optimization.
- I'm Wang Wu, AI product manager, testing AI tools daily.

**Your Signature (fill in):**

```
[Fill in your one-line signature here]
```

Reuse verbatim in every article. Real, verifiable, stable.

## CTA Module

Problem: Readers finish but don't know what to do next.

**Standard CTA template** (place after signature, before data sources):

```markdown
---

[Your fixed signature here]

If this article inspired you, **give it a Like and Share**, so more people can see it.

Comment below: [Article-specific open-ended question to encourage discussion]

---

**Data Sources**:
- ...
```

**Adaptation rules**:
- The comment prompt must be **article-specific and open-ended**: "Have you encountered 'works but not professional' situations with AI?" not "What do you think?"
- Keep the signature + like/share + comment structure intact.
- If the article has a strong practical takeaway, the comment prompt can be "Will you try this method? Share your scenario."

## Author Presence

Before drafting, identify:

- Trigger: what made this topic worth attention now.
- Author path: what the author saw, tried, compared, doubted, or changed their mind about.
- Concrete objects: product names, policy lines, screenshots, prices, dates, quotes, prompts, or workflow details.
- Source friction: what is uncertain, secondary, incomplete, or easy to exaggerate.
- Fair counterpoint: the strongest reasonable objection to the article's claim.
- Ending callback: the concrete object or question the ending returns to.

If these fields are thin, add research or observation before drafting. Sentence-level polish cannot compensate for a missing author path.

## AI-Flavor Blacklist

**Generic Forbidden (Common AI Clichés):**
- "In this era"
- "Empower"
- "Not only... but also..." when used mechanically
- "Worth deep thinking"
- "In a sense"
- "Underlying logic" unless the mechanism is actually shown
- Empty three-point lists without evidence
- Clean report openings that state the full conclusion before the reader sees the trigger.
- Smooth summaries that hide uncertainty or source friction.
- Fake personal anecdotes. Use real observation or no anecdote.

**Your Domain-Specific Forbidden (fill in):**

```markdown
## Your Custom AI-Flavor Blacklist

Based on your field and readers, add your own overused phrases:

- [Add phrases that are overused in your domain]
- [Example for tech: "elegant solution" (when overused)]
- [Example for business: "disruptive innovation" (when abused)]
```

## Visual Direction

- Images must carry a visual argument.
- Do not create decorative images that merely restate the title.
- Cover image and article images must use the final article package, not draft text.

## Title Rules

### Hard Requirements

Every title MUST pass this gate before layout:

- [ ] **Named subject**: a company, model, product, or person. "AI" alone does not count.
- [ ] **Concrete number** (where the story has one): If the article has a striking number, it belongs in the title.
- [ ] **Conflict, reversal, or suspense**: create tension or curiosity.

Banned title shapes:

- ❌ Pure abstract question without named subject or concrete suspense
- ❌ Abstract concept word as the hook
- ❌ Drama hidden in the subtitle: WeChat feed shows ONLY the main title. If the best numbers/conflict live in the subtitle, move them up.

A question mark is allowed only when the question contains a named subject and a concrete suspense entity.

### Reusable Templates

1. **Number contrast**: `<Subject> did <N things>, only <striking number>` 
2. **Event + reversal**: `<Subject> <event>! But <pain point>`
3. **Suspense question with subject**: `<Subject> is first, who's second? <Authority action> revealed`

### Cognitive Conflict Formula (Recommended)

**Format**: `<Phenomenon>: You think it's <common attribution>, <source> says it's <counter-intuitive truth>`

**Checklist**:
- [ ] Is the common attribution the target reader's first reaction?
- [ ] Is the counter-intuitive truth surprising enough?
- [ ] Are they truly opposed, not "both A and B matter"?

**Anti-patterns**:
- ❌ "AI coding gets worse: Not a model problem" ← Only says "not what", doesn't say "is what"

**Good examples**:
- ✅ "AI coding gets worse: You think the model is tired, Qwen says verification signal expired"
- ✅ "More reviewers = more reliable? 9 judges only count as 2 votes"

### WeChat Constraints

- **No subtitle field in the feed** — the feed shows main title + thumbnail only. All click-driving information must fit in the main title.
- **Keep under 30 characters** (mobile displays one line) - adjust based on your testing
- **Avoid multiple colons/semicolons** (maximum one colon)

### Title Iteration Process

1. Draft 3-5 title candidates
2. Run each through the Hard Requirements gate (subject / number / conflict), then the cognitive conflict formula
3. Read aloud to test rhythm
4. Pick the one with strongest tension
5. If user says "not attractive enough" → Diagnose: Is common attribution too vague? Is counter-intuitive truth not surprising enough?

## Your Custom Rules

Add any custom rules specific to your account here:

```markdown
## My Account-Specific Rules

- [Custom rule 1]
- [Custom rule 2]
- [Custom rule 3]
```

---

**Note**: This style guide should evolve based on your real publish data. After every 5 articles, run `python scripts/publish_stats.py` and update rules based on what actually works.
