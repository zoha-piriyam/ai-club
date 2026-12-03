# Phase II GenAI Interaction Record

**Pair:** Group A, the AI-aided pair in Phase II: Zahra Piriyam (K12239026), Rawan Arafa (K12453713)
**Assistant:** Claude (Anthropic), used through the Claude desktop app with access to our repository and notebooks.

The prompts below are copied verbatim, in the language we wrote them (Persian or English). An English translation follows each Persian prompt.

> **To complete before submission:** add Rawan's own interactions, and any later prompts (slides, reflection). Check that each "Our decision" entry matches what we actually decided.

---

## 1. Understanding the Phase II requirements

**Prompt (verbatim):**
> we are in phase 2, and i am in AI group in this phase
> اول بگو باید چیکار کنم برای این فاز نکته به نکته و دقیقا طبق چیزی که استاد خواسته
> و اگه میخوای به moodle وصل شو

*Translation:* "First tell me, point by point and exactly as the professor asked, what I should do for this phase, and connect to Moodle if you want."

**AI response (summary):** Listed the Phase II requirements from the assignment text and the final-presentation guidelines: a common direction with the other pair; opening the black box; at least two techniques that are compared or combined; hypotheses tested systematically across the error groups from Phase I; richer interaction for the AI-aided pair; and this record. It tried to open Moodle, which required a login.

**Effect on our work / our decision:** Accepted as the checklist for this phase. We logged in to Moodle ourselves so the assistant could read the course page.

## 2. Using the professor's Phase II examples

**Prompt (verbatim):**
> به نمونه مثالی که استاد در مودل گذاشته برای فاز 2 هم توجه کن

*Translation:* "Also take into account the example the professor posted on Moodle for Phase II."

**AI response (summary):** Read the Lab 04 "VIS4AI Phase 2 Practical Examples" slides and mapped each example to a linear model on tabular data:
- aggregated group × feature heatmap (from the "neurons × classes" example)
- clustering explanations in the high-dimensional space, not in a 2-D projection
- comparing explanation techniques (Visagreement)
- "patterns across training", done here as a regularization path
- "layer comparison" marked as not applicable, because the model has no hidden layers

**Effect on our work / our decision:** Accepted, with one modification: we did not use a UMAP/PCA projection as the main view. Because the model is a sum of contributions, an exact 2-D decomposition (Fig 3) shows the decision boundary without the distortion the lecture warns about.

## 3. Building the Phase II analysis

**Prompt (verbatim):**
> ببین استاد روی اینکه بر حسب داده ها و سوالمون visualzation درستی رو هم انتخاب کنیم حساس است ، یعنی چه نوع نموداری برای پروژه ما مناسب است از آن استفاده کنیم این را نیز مد نظر داشته باش
> یک کار خیلی قوی میخوام نه کار آبکی ، پس عمیق فک کن و روی این فاز کار کن تا مشکلات فاز قبل را نیز پوشش دهیم تا نمره کامل را بگیریم

*Translation:* "The professor cares that we choose the right visualization for our data and question, so consider which chart type fits our project. I want very strong work, not superficial work: think deeply and work on this phase so that we also cover the problems of the previous phase, to get full marks."

**AI response (summary):**
- Proposed six hypotheses (H1–H6) before running the analysis.
- Proposed 5-fold out-of-sample explanations for all 768 patients, to fix the small-subgroup problem from Phase I.
- Proposed one chart per question, with a written reason for each chart type.
- Wrote and ran `phase2-ai-group.ipynb`.

**Effect on our work / our decision:**

| Suggestion | Decision | Why |
|---|---|---|
| Use cross-validated explanations for all 768 patients instead of the 154 test patients | Accepted | Answers the Phase I sample-size weakness (115 instead of 27 false negatives) |
| Regularization path to test whether glucose dominance is stable | Accepted | Tabular equivalent of the lecture's "patterns across training" |
| Decision-decomposition scatter (glucose vs. all other contributions) | Accepted | Exact for a linear model; became our main chart and the interactive demo |
| Clustering false negatives in SHAP space | Accepted, with care | Silhouette is only 0.27, so we describe the two types as a soft split |
| KNN as a second technique | Accepted | Independent of linearity; answers "model problem or data problem?" |
| Interaction terms and class weighting as model variants | Accepted | Answers the Phase I feedback |
| LIME vs SHAP agreement | Accepted, **to be coordinated** with the human-only pair | They also planned LIME |
| Gap heatmap (glucose × BMI) | Moved to supporting evidence / `suppl.md` | It supports one finding but is not essential for the 10-minute story |

## 4. Is our work too simple compared with the professor's examples?

**Prompt (verbatim):**
> به نظرم در فایل مثال هایی که آورده خیلی تخصصی تر و حرفه ای تر از کار ما است ما خیلی ساده و ابتدایی کار کرده ایم

*Translation:* "I think the examples in the professor's file are much more specialised and professional than our work; we worked in a very simple, basic way."

**AI response (summary):** Agreed that a linear model on Pima limits how ambitious the project can look, because the lecture examples (neurons, layers, learned representations) need a model with hidden layers. It pointed out that the analysis quality was already solid, and proposed adding a small neural network as a comparison model, so the lecture techniques (training dynamics, layer comparison, neurons × classes) become applicable.

**Our decision:** Accepted. Logistic Regression stays the main model; the neural network is a comparison model, which the assignment allows ("compare several models").

## 5. Should we add another dataset?

**Prompt (verbatim):**
> به نظر داده های دیگه ای اضافه کنیم کارمون بهتر میشه؟

*Translation:* "Do you think adding other datasets would make our work better?"

**AI response (summary):** Advised against it. More rows with the same 8 features cannot remove the overlap we found, switching data would break the shared story with the other pair, and similar public datasets either lack glucose or have unclear origin. It suggested *synthetic what-if patients* instead, which the assignment explicitly allows.

**Our decision:** Accepted. No new dataset.

## 6. Where does synthetic data come from?

**Prompt (verbatim):**
> داده های مصنوعی رو از کجا میاری؟

*Translation:* "Where do you get synthetic data from?"

**AI response (summary):** Synthetic patients are generated by us from the real data (a glucose × BMI grid with the other features fixed, kept inside the observed range). They have no true outcome, so they are used only to show model behaviour, never to measure accuracy.

**Our decision:** Accepted; this caveat is stated in Section 9 of the notebook.

## 7. Implementing the neural network and synthetic analysis

**Prompt (verbatim):**
> D:\ArtificialIntelligence\AAasignments\AI-Visualization\phase2
> من فایل هارا اینجا ذخیره کردم در این فولدر کار کن
> پس الان می خوای چیکار کنیم؟

*Translation:* "I saved the files in this folder; work in this folder. So what do you want to do now?"

**AI response (summary):** Added Sections 8 (inside the neural network: training dynamics, layer comparison, neuron heatmap) and 9 (synthetic decision boundaries), extended the model-variant comparison, and linked the new results back to the KNN and SHAP findings.

| Suggestion | Decision | Why |
|---|---|---|
| Early stopping chosen on an inner validation split | Accepted | The first trial used a fixed 300 epochs and over-fitted (validation loss rose after ~80 epochs) |
| Groups from the Logistic Regression reused for the network | Accepted | Lets us ask whether the network treats *the same patients* differently |
| PCA plus a full-space neighbour measure for the layers | Accepted | The lecture warns that 2-D projections distort; the slope chart is computed in the full space |
| Dropping an inactive neuron from the heatmap | Accepted | Per-neuron z-scores made a neuron with ~0 activation look strongly active |

## 8. Using the professor's Lecture 06 (Generative AI & VIS)

**Prompt (verbatim):**
> look at this , this is the slide of professor lecture , he show how to write the prompt and also, about the output and dashboard , can we use those on our phase2 part

**AI response (summary):**
- Mapped the lecture to our work. Bühler et al.'s AI-enabled VA workflow and Bertini's five strategies can structure our reflection.
- The "interpret an existing visualization" experiment directly answers the presentation question on misinterpretations.
- LLM-built dashboards are an option for "richer interaction".
- Data2Image (generated artwork) is not relevant to our analysis.

**Prompt (verbatim):**
> هر سه پیشنهاد را انجام بده

*Translation:* "Do all three suggestions."

**AI response (summary):**
- Drew `reflection/ai_workflow_map.png`, our own version of the lecture's workflow annotated with where GenAI was used.
- Ran the interpretation experiment with fresh sessions; see `phase2_interpretation_experiment.md`.
- Built `phase2_explorer.html`, a self-contained interactive explorer with two linked views (selection in one highlights the other), a patient card, filters, summary tiles and an onboarding "How to read this" panel.

| Suggestion | Decision | Why |
|---|---|---|
| Structure the reflection with the lecture's workflow and five strategies | Accepted | Uses the course's own framework instead of a free-form list |
| Interpretation test on the bare and annotated chart | Accepted | Gives evidence for "did AI contribute to misinterpretations?" |
| Linked-view explorer instead of a generic dashboard | Accepted | Every view answers one of our questions (Fig 3 + Fig 4 + patient detail); KPI tiles are limited to counts that matter |
| Generated images (Data2Image) | Rejected | Decorative; the lecture itself warns these can be wrong |

## Our process mapped to the lecture's frameworks

### Where GenAI entered the pipeline (Bühler et al., IEEE CG&A 2025)

| Workflow touchpoint | Our use |
|---|---|
| **Data2Code** | All notebook code (SHAP, KNN, LIME, neural network, figures) |
| **Task2VisConf** | Choosing a chart type for each question, with a written reason |
| **Data2Data** | Synthetic what-if patients (Fig 10) |
| **VisComp2Tool** | Turning notebook views into the interactive explorer |
| **Task2Interact** | Onboarding help text inside the explorer |
| *Interpretation* (chart question answering) | The interpretation experiment |

**Human-only steps:** accepting or rejecting hypotheses, checking every number after each rerun, judging whether small subgroups support a claim, and deciding what goes into the 10-minute story.

### Five strategies for analysing data with an LLM (Bertini, 2025), with our examples

| Strategy | Example from our work |
|---|---|
| **1. Be specific** | Prompt 3 named the grading criterion (right chart for the question) and the Phase I weaknesses. The answer was a hypothesis-driven plan instead of generic charts |
| **2. Use coding tools (notebooks)** | Everything runs in one executed notebook; numbers in the text are printed by the code and re-checked after each run |
| **3. Ask for interpretations** | Observation cells, and the interpretation experiment, which showed the limits: good at reading encodings, too eager with causes |
| **4. Ask for guidance** | Prompts 1–2: requirements and the professor's examples mapped to our tabular model |
| **5. Ask "What else?"** | Prompt 4 ("our work is too simple") led to the neural-network comparison; prompt 5 ("more data?") led to synthetic patients instead |

---

## Failure patterns observed

1. **A library default silently changed the results.** SHAP's `LinearExplainer` subsamples the background to 100 rows by default. The first run used this default; after switching to the full training fold, several numbers changed: the baseline moved from −0.99 to −0.86, and the two false-negative types changed from 58 / 57 to 55 / 60 patients. The code ran without errors both times, and only a printed warning revealed the issue.
2. **The AI's hypotheses were wrong as often as they were right.** Three of the six hypotheses (H2, H4, H5) were contradicted by the data. AI suggestions about *what we will find* had to be treated as hypotheses, not as findings.
3. **An average hid the real pattern.** In the first summary the false-negative row of the SHAP heatmap was read as "no push". The scatter showed that this "zero" was two opposite groups cancelling out.
4. **"Agreement between techniques" was framed too simply at first.** SHAP and LIME were initially treated as two answers to the same question. They measure different things (contribution vs. sensitivity), so low agreement is expected and informative, not a sign of error.
5. **A fixed training length over-fitted.** The first neural-network trial trained for 300 epochs; its validation loss was clearly worse than at ~80 epochs. Only plotting the training and validation curves revealed this.
6. **A visual encoding exaggerated noise.** Standardising activations per neuron made an almost inactive neuron look like the strongest signal in the heatmap.
7. **Confident but unsupported interpretation.** In the interpretation experiment, a fresh LLM read the chart correctly but added causal explanations and fixes the chart cannot support, and it misread the distance of one group from the boundary ("It looks sexy but it's wrong", Lecture 06).
8. **First renders of charts had overlapping labels** (regularization path, gap heatmap, legend over annotations). They were only caught by looking at the rendered images.

## Best practices we adopted

- Write the hypotheses down **before** running the analysis, then report confirmed and contradicted ones honestly.
- Check every printed number against the chart and the markdown text after each rerun. Text written before a rerun goes stale.
- Read library warnings, not just errors.
- Ask the AI for the *reason* behind each chart type, and reject charts that do not answer a specific question.
- Look at the rendered figures, not only the code.
- Keep verbatim prompts in this file as we go.
