# Data Card

## Human essays
- **Source:** PERSUADE 2.0 corpus (Kaggle: nbroad/persaude-corpus-2), a public dataset of
  real student argumentative essays with full text, holistic scores, word counts, and
  demographic metadata (gender, grade level, English Language Learner status, race/ethnicity,
  economic disadvantage status, disability status).
- **Size:** 25,996 essays total across 15 distinct prompts.
- **ELL breakdown:** 22,451 non-ELL, 2,244 ELL, 1,209 missing/unlabeled, 92 blank.
- **For evaluation:** a random sample of 6 essays, drawn only from prompts matching the
  machine-essay set (see below), for a fair like-for-like comparison.

## Machine essays
- **Source:** generated manually via chat LLMs (ChatGPT / Claude), one essay per prompt,
  for 6 of the 15 PERSUADE prompts: "Phones and driving," "Car-free cities," "Summer
  projects," "Exploring Venus," "Community service," "Driverless cars."
- **Generation type:** all 6 are "from scratch" (LLM given only the prompt, no human draft
  as input). No "AI-polished human draft" examples were generated in this version due to
  time constraints — noted as a known gap below.
- **Size:** 6 essays. This is a pilot-scale dataset, not a production-scale one.

## What this dataset does NOT cover
- Only 6 of 15 available prompts have matching machine essays.
- No "polished human draft" examples — the realistic case where a human writes a draft and
  an LLM improves it, which the underlying literature suggests is common and harder to detect.
- Only one LLM source per essay; no comparison across multiple different generator models.
- Small sample size (6 vs 6 for evaluation) limits statistical confidence in any accuracy
  number reported — see eval/report.md for full discussion.
- No non-English essays.
- ELL-status essays exist in the human corpus but were not deliberately oversampled in the
  6-essay evaluation subset; a dedicated ELL-bias check would need a larger, deliberately
  stratified sample.

## Honest scope statement
This dataset was built under significant time constraints and is sized to prove the
detection pipeline works end-to-end, not to support strong statistical claims. Scaling up
prompt coverage, essay count per prompt, and generation diversity (multiple models, both
from-scratch and polished-draft cases) are the clear next steps for a production version.