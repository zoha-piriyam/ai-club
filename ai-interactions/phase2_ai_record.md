# Phase II — GenAI Interaction Record (AI-aided pair)

**Pair:** Zahra Piriyam (K12239026), Rawan Arafa (K12453713)
**Assistant:** Claude (Anthropic).
**Scope:** Phase II, *What did the model learn?* 
---

## 1. Overview: where GenAI entered our pipeline

We map our AI use onto the AI-enabled visualization workflow from Lecture 06 (Bühler et al., IEEE CG&A 2025). See `reflection/ai_workflow_map.png`.

| Workflow touchpoint | What the AI did | What stayed human |
|---|---|---|
| **Data2Code** | Wrote all notebook code: SHAP, KNN, LIME, model variants, neural network, figures | Checked every printed number after each rerun |
| **Task2VisConf** | Proposed one chart type per question, with a reason | Rejected charts without a clear finding; chose what goes into the 10-minute story |
| **Data2Data** | Generated synthetic what-if patients (Fig 10) | Decided they may only show model behaviour, never accuracy |
| **VisComp2Tool** | Turned notebook views into the interactive explorer | Defined which views must be linked and why |
| **Task2Interact** | Wrote the onboarding help text of the explorer | Checked that the help text matches the charts |
| *Interpretation* | Interpreted our main chart in a controlled experiment | Judged which interpretations were supported by evidence |

---

## 2. Important prompts and how they shaped the analysis

### Step 1 — Planning the phase
**Prompt:** "check phase II, AI-aided group task and give me the check lists of task that professor asked for this step."
**AI suggestion:** A checklist from the assignment text: shared direction with the other pair, opening the black box, at least two techniques that are compared, hypotheses tested on the Phase I error groups, richer interaction, and this record.
**Our decision:** Accepted as the phase checklist; every later step was checked against it.

### Step 2 — Using the professor's Phase II examples
**Prompt:** "Also take the example the professor gave for Phase II."
**AI suggestion:** Mapped each lecture example to a linear tabular model: group × feature heatmap, clustering in the full space, technique comparison, training dynamics; layer comparison marked as not applicable.
**Our decision:** Modified. We replaced the suggested UMAP projection with an exact decision decomposition, because the model is a sum and a projection would distort the boundary. This became our main chart (Fig 3).

### Step 3 — Designing the analysis
**Prompt:** "choose the right visualization based on our subject, data and our question, so consider which chart type fits our project."
**AI suggestion:** written hypotheses, out-of-sample explanations for all 768 patients via 5-fold cross-validation, and one chart per question with a stated reason.
**Our decision:** Accepted, and refined: every number in the text must be printed by the code. This fixed the Phase I sample-size problem (115 instead of 27 missed diabetics). Three of six hypotheses were contradicted, and we report this.

### Step 4 — Questioning the scope
**Prompt:** "The professor's examples are much more specialised and professional than our work. Our work looks too simple so i think it is better to add small NN."
**AI suggestion:** Add a small neural network as a comparison model, so hidden-layer techniques (training dynamics, layer comparison, neurons × groups) become possible.
**Our decision:** Accepted with a limit: Logistic Regression stays the main model shared with the human-only pair; the network is only for comparison.which also answer the Phase I feedback on comparing model variants.

### Step 5 — Considering more data
**Prompt:** "Would adding other datasets make our work better?"
**AI suggestion:** No new dataset. More rows with the same 8 features cannot remove the overlap we found, and switching data would break the shared story with the other pair. Use synthetic what-if patients instead.
**Our decision:** Accepted.

### Step 6 — Understanding synthetic data
**Prompt:** "Where do you get the synthetic data from?"
**AI suggestion:** Generate it from the real data: a glucose × BMI grid with the other features fixed, inside the observed range. Synthetic patients have no true labels.
**Our decision:** Accepted; the limitation is stated in the notebook and on the slide. Result: Fig 10.

### Step 7 — Implementing the neural network and synthetic analysis
**Prompt:** "work in this folder ..."
**AI suggestion:** Implement the network with early stopping, the layer comparison, the neuron heatmap and the synthetic decision boundaries.
**Our decision:** Accepted and modified: an inactive neuron was removed from the heatmap.

### Step 8 — Using Lecture 06 (Generative AI & VIS)
**Prompt:** "In lecture slides, prof discusses outputs and dashboards. Can we use these in our Phase 2 work?"
**AI suggestion:** Structure the reflection with the lecture's AI-enabled workflow and Bertini's five strategies, run an interpretation experiment, and optionally build a dashboard.
**Our decision:** Accepted the workflow map, the experiment and the explorer; rejected generated images (Data2Image) as decorative.

---

## 3. Suggestions that were accepted, modified or rejected

| Suggestion | Decision | Why |
|---|---|---|
| Out-of-sample explanations for all 768 patients | Accepted | Systematic patterns instead of 6-patient subgroups |
| Decision-decomposition scatter (glucose vs. all other contributions) | Accepted | Exact for a linear model; the boundary is a straight line |
| UMAP projection as main view | **Rejected** | Distorts distances; the lecture warns about this |
| Clustering false negatives in SHAP space | Accepted, **with care** | Silhouette only 0.27, so we call it a soft split |
| KNN as a second technique | Accepted | Independent of linearity; separates "data problem" from "model problem" |
| LIME vs. SHAP agreement | Accepted | They measure different things (sensitivity vs. contribution); the disagreement is informative |
| Neural network as comparison model | Accepted, **limited** | Shared model with the human pair stays Logistic Regression |
| Neural network trained for a fixed 300 epochs | **Modified** | Over-fitted; replaced by early stopping on an inner validation split |
| Synthetic what-if patients | Accepted, **with caveat** | No true labels; used only to show behaviour |
| Generated illustrations (Data2Image) | **Rejected** | Decorative, no analytical value |

---

## 4. Failure patterns observed

1. **A library default silently changed results.** SHAP's `LinearExplainer` subsampled the background to 100 rows. After we fixed it, the baseline and the cluster sizes changed. The code ran without errors in both versions.
2. **AI expectations were wrong as often as right.** Three of the first six hypotheses were contradicted by the data. AI predictions about *findings* are hypotheses, not results.
3. **Averages hid the real pattern.** The heatmap suggested "no push" for missed diabetics; the scatter showed two opposite groups cancelling out.
4. **Comparing techniques was framed too simply at first.** SHAP and LIME were first treated as two answers to one question; they answer different questions.
5. **A fixed training length over-fitted** the neural network. Only the training and validation curves revealed it.
6. **A visual encoding exaggerated noise.** Per-neuron standardisation made an almost inactive neuron look like the strongest signal.
7. **Confident but unsupported interpretation.** A fresh LLM read our chart's encoding correctly but added causes and fixes the chart cannot show ("It looks sexy but it's wrong", Lecture 06). Details: `phase2_interpretation_experiment.md`.
8. **First chart renders had overlapping labels.** These were only caught by looking at the images.

---



