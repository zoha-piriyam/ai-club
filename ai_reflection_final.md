# Final Reflection: Generative AI in our Visualization Pipeline (Phases I and II)

**Team:** AI Club

| | Phase I | Phase II |
|---|---|---|
| **Group A** — Zahra Piriyam (k12239026), Rawan Arafa (k12453713) | human-only | **AI-aided** |
| **Group B** — Syeda Nusraht Khaledur (k12348010), Selvasubramanian Sivagirinathan (k12453704) | **AI-aided** | human-only |

**Model and task:** Logistic Regression predicting diabetes on the Pima Indians Diabetes dataset.
**Shared question in Phase II:** *Why does the model rely so strongly on glucose, and why does it miss diabetic patients?*

Evidence for every point below is in the notebooks (`phase1-*`, `phase2-*`), the AI records (`ai-interactions/`) and `ai_reflection_midpoint.md`.

---

## 1. Did the pairs pursue different directions?

**Directions suggested by AI that the human-only pair did not consider**
- *Phase I (Group B, AI-aided):* a decision-threshold sweep, error rates across feature ranges, and treating zero values as missing in the plots.
- *Phase II (Group A, AI-aided):* explaining all 768 patients out-of-sample with 5-fold cross-validation, a neural network as a comparison model (training dynamics, layers, neurons), synthetic what-if patients, and an interactive explorer.

**Directions pursued by the human-only pair that the AI-aided pair overlooked**
- *Phase I (Group A, human-only):*
  - the pregnancy × glucose interaction behind false alarms;
  - the six confidently missed diabetics, all with glucose below 140.
- *Phase II (Group B, human-only):*
  - odds ratios as an intuitive reading of the weights;
  - a dedicated false-alarm subgroup (glucose ≤ 140, more than 3 pregnancies), in which BMI and pregnancies, not glucose, push healthy patients over the threshold;
  - an exact per-patient glucose counterfactual for the six confident misses.

**Pattern across both phases:** the AI-aided pair went **broader** (more techniques, more data, more views). The human-only pair went **deeper** into a few hand-picked subgroups and followed one question at a time.

---

## 2. How did the visualization designs differ?

| | Human-only pair | AI-aided pair |
|---|---|---|
| **Phase I** | Simple matplotlib charts, each answering the question raised by the previous one; printed tables as main evidence | Seaborn box/strip plots for all outcome groups, binned error-rate charts with counts, threshold curves |
| **Phase II** | Coefficient / odds-ratio chart, group × feature contribution heatmap, PCA of contributions with a nearest-neighbour table, LIME agreement by confidence band, counterfactual table | Regularization path, group × feature SHAP heatmap, **decision-decomposition scatter** (custom design), KNN vs. probability quadrants, model-variant bars, training curves, layer slope chart, neuron heatmap, synthetic decision boundaries, **linked interactive explorer** |

- **Where the designs converged:** both pairs chose, independently, a **group × feature heatmap of contributions** in Phase II. Both compared **LIME** with exact contributions.
- **Did AI help explore alternatives?** Yes. AI made it cheap to try several chart types per question and to turn notebook views into an interactive tool, which the human-only pair could not have built in the same time.
- **Inappropriate suggestions or implementation issues introduced by AI:**
  - zero placeholders plotted as real measurements (Phase I);
  - a UMAP projection proposed as the main view, which we rejected because it distorts the decision boundary;
  - a SHAP default that silently subsampled the background;
  - a neural network trained for a fixed 300 epochs, which over-fitted;
  - a per-neuron colour scale that made an almost inactive neuron look like the strongest signal.

  Each of these ran without errors and was only caught by human inspection.

---

## 3. Did both pairs reach similar findings?

**Where they agree (Phase II), reached independently:**

| Finding | Group B (human-only, 154 test patients) | Group A (AI-aided, 768 patients) |
|---|---|---|
| Glucose is the strongest weight | +1.18 (odds ratio 3.26), ~1.7× BMI | 1.13 ± 0.04 across folds; largest at every regularization strength |
| Confident misses are pushed down by glucose | mean glucose contribution −0.70 for the six confident misses | "Type B" missed diabetics (normal glucose); 5 of the 6 Phase I confident misses are Type B |
| Moderate-glucose misses lack extra support | missed cases get little push from pregnancies or BMI, caught cases get a lot | "Type A": glucose says yes, but youth / few pregnancies pull back |
| How far from the boundary | confident misses need +38 to +75 mg/dL glucose | all missed diabetics: median +23 mg/dL; Type B +32 |
| LIME vs. exact contributions | they measure different quantities | the same conclusion: sensitivity vs. contribution |

**What one pair found that the other did not:**
- *Only Group A:*
  - most missed diabetics (77%) look healthy even to a nearest-neighbour model, so the limit is in the data rather than in the model;
  - no model variant (interactions, class balancing, neural network) reduces the total error.
- *Only Group B:*
  - a false-alarm subgroup driven by BMI and pregnancies rather than glucose.

**Did AI contribute to misinterpretations?**
- In a controlled test, a fresh LLM read our main chart's encoding correctly. However, it added causal explanations and fixes that the chart cannot support (`ai-interactions/phase2_interpretation_experiment.md`).
- In Phase II, three of the AI's six initial hypotheses were contradicted by the data.

**Confidence and the evidence behind it:**
- *AI-aided pair (Phase II):* high confidence in the main pattern. It holds across 768 out-of-sample patients, five folds, and four independent techniques (SHAP, KNN, model variants, synthetic boundaries). The two "types" of missed diabetics are reported as a soft split (silhouette 0.27).
- *Human-only pairs:* consistently cautious. Both phases worked with 154 test patients and subgroups of 5–12 patients, and both notebooks state these limits explicitly ("findings are preliminary", "descriptive, not a measure of explanation accuracy").

---

## 4. How did we collaborate with AI?

**Most helpful:**
- writing and debugging notebook code;
- proposing analysis directions and chart types for a given question;
- mapping course material (the assignment, the lecture examples) to our tabular model;
- building the interactive explorer.

**Least helpful:**
- predictions about *what we would find*: half were wrong;
- causal interpretations of charts;
- code that ran without errors but produced misleading output.

**Where human intervention was essential:**
- spotting implausible values (zeros as measurements);
- checking every number in the text against the printed output after each rerun;
- judging whether a 6-patient subgroup supports a claim;
- deciding which charts carry a finding and which are noise;
- keeping Logistic Regression as the shared main model.

**How our way of working evolved:**

| Phase I (Group B, AI-aided) | Phase II (Group A, AI-aided) |
|---|---|
| Prompts recorded as paraphrases; AI used mainly for generating and debugging code | Prompts recorded as we went; hypotheses written **before** the analysis |
| Problems found reactively (errors, misleading plots) | Verification built in: rerun from a fresh kernel, read warnings, inspect rendered figures |
| AI as a code generator | AI as a code generator **and** as a test subject (interpretation experiment) |

**Best practices we discovered** (structured by the five strategies from Lecture 06):
1. **Be specific:** state the goal and the evaluation criteria, not just the task.
2. **Work in notebooks:** every number in the text must be printed by the code.
3. **Ask for interpretations, then verify them** against the data.
4. **Ask for guidance:** map the course requirements to your model before building.
5. **Ask "What else?":** our neural-network comparison and synthetic patients came from questioning our own work.

Also: read library warnings, not only errors; look at the rendered charts; and record prompts as you go.

**Speed vs. verification:**
- With AI, the Phase II analysis (12 figures, three techniques, a second model and an explorer) took a few days. A large share of that time went into verification: rerunning, fixing defaults, and correcting misleading encodings.
- Without AI, Group A needed about one day for Phase I Steps 1–6, mostly spent deciding how to split and show the data. Group B's Phase II notebook was committed on 4 December and revised on 5 December.
- Phase II Group B, took roughly 6 hours to complete: 4 hours for core error analysis, log-odds breakdowns, and graph interpretation, followed by 2 hours for Matplotlib styling, validating plot insights, and formatting the summary table. Along the way, we had to resolve path mismatches with our saved .joblib files, manually verify summary metrics against notebook outputs to fix minor discrepancies, and trim down overly complicated plotting code.

---

## 5. Conclusion: what changes when GenAI joins the visualization pipeline?

1. **Breadth increases a lot; depth does not come for free.** Both AI-aided pairs covered more techniques and views. Both human-only pairs found a specific subgroup the AI-aided pair overlooked.
2. **Both routes reached the same core answer.** Independently, both concluded that the model is essentially a glucose threshold shifted by BMI and pregnancies, and that diabetics with normal glucose are missed. This agreement is our strongest evidence that the finding is real.
3. **AI moves the bottleneck from building to verifying.** Every AI failure we recorded produced output that looked correct. The human role shifted from writing code to judging whether a chart or claim is supported.
