# Review Package

Reviewed file:

Gate decision: pass / revise / reject

Overall score:

Review context: fresh context that did not write the draft

## Claim Freeze

Claim status: frozen / revise-required

### Approved Claims

- Claim:
  - Source:
  - Evidence location:

### Do-not-overclaim

-

## Title Strategy Handoff

During content review, keep title strategy and title acceptance fields as
`pending`. Once `Claim status: frozen`, run `gzh-title-strategist` and create
`title-strategy.md`.

Title strategy source:

Recommended title:

Accepted title:

Acceptance context: fresh context that did not generate the candidates

Approved-claim check:

Local length check:

Evidence-precedence check:

## Title Acceptance Handoff

Title acceptance source: `title-acceptance.md`

The acceptance record must be written by a fresh context that did not generate
the candidates. It owns the hard pass/fail decision.

## Title gate (hard, pass/fail — independent of score)

- Named subject: yes / no
- Concrete number: yes / no / not applicable
- Conflict, reversal, or suspense: yes / no
- Abstract question or concept-word title: no / FAIL
- Hook in main title (not subtitle): yes / no
- Under 30 characters by default: yes / no / documented exception
- Suspected recommendation-downweight wording: clear / accepted with note / fail
- Verdict: pass / fail (fail blocks article_final regardless of score)

If title acceptance fails, route back to `gzh-title-strategist`. The reviewer
validates or rejects the recommendation and does not silently generate a
replacement title.

## Must fix

- 

## Should improve

- 

## Fact check

- Dates, names, numbers, product claims, quotations, and source references:
- Unverified claims removed or marked uncertain:
- Remaining verification needed:

## Logic check

- Core claim:
- Section support:
- Concept consistency:
- Causal leap risk:
- Conclusion scope:

## AI-flavor check

- Generic slogans:
- Mechanical structure:
- Empty summaries:
- Concrete observation or author judgment:
- Source friction:

## Prose revision pass (added 2026-08-05, from human-writing revision.md)

Run after the draft is complete, never during first-draft generation.
Source: `docs/gongzhonghao/human-writing-source/references/revision.md`.

- Model-swappable test (which paragraphs could any other model have written
  verbatim? Those paragraphs get a material source, author trade-off, or
  concrete object added — or get cut. Do not fake voice by sprinkling
  「我觉得」「说真的」):
- Compression test (would deleting one third change anything?):
- Per-paragraph material source (tag each paragraph's backing material;
  paragraphs whose only source is "the previous paragraph implies it" get cut):
- Ending test (re-read with the last two paragraphs removed; final-paragraph
  re-summary deleted; era/civilization/future big words checked):
- Sentence read-aloud (main trunk early, pauses land, no drumbeat short
  paragraphs; see style-guide Sentence-Level Rhythm):
- Cold read (forget the rules, then answer):
  - Where did I believe the author actually knows this?
  - Where did I want to keep reading?
  - Which paragraphs read as a person working a problem vs. a model filling
    a writing task?
  - Which sentence claims more than the materials support?
  - At which sentence had the article already ended?
- Script rerun after fixes (`python scripts/check_ai_flavor.py <draft>`):

## Human originality check

- Trigger:
- Author path:
- Concrete objects:
- Fair counterpoint:
- Do-not-overclaim:
- Ending callback:

## Reader experience

- Opening:
- Rhythm:
- Dense blocks:
- Ending:

## Account voice

- Fit:
- Risk:

## Publishing risk

- Title risk:
- Sensitive claims:
- Image rights:
- Medical / legal / finance / investment overclaim:

## Recommended next action

- 

