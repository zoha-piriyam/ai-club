# AI4Vis experiment: can an LLM interpret our main chart?

**Idea (Lecture 06, "Generative AI Experiment"):** *"Ask LLM to interpret existing visualization."* This also answers the final-presentation question *"Did AI contribute to any misinterpretations?"*

**Setup:**
- Chart: Fig 3 (decision decomposition).
- Each version was given to a **fresh** Claude session with no project context.
- Two conditions:
  1. **Bare chart:** no title, no annotations; axis labels and legend only (`phase2_figures/experiment/fig3_bare.png`).
  2. **Final chart:** with title and our annotations (`phase2_figures/fig3_decision_decomposition.png`).
- **Limitation:** both sessions are the same model family as the assistant we used for the analysis. Repeating the test with ChatGPT or Gemini would show differences between LLMs.

**Prompt (identical in both conditions, verbatim):**
> Here is a chart from our data analysis project on a diabetes classifier. Interpret this visualization: what does it show, how should it be read, and what are the key findings?

---

## Condition 1: bare chart

**What the LLM got right (it matches our analysis):**
- It identified the diagonal as the decision boundary and inferred the threshold (≈ 0.85) from the line's position. Our value is 0.86.
- It read distance from the line as model confidence.
- It found the **two failure modes of the false negatives** without being told: glucose pushes up but other features cancel it (A), and other features push up but low glucose pulls back (B).
- It said false positives are driven by high glucose.

**Where it went beyond the evidence:**
- *"These are diabetics without high glucose, so the model under-weights the other evidence."* The chart cannot show this causal claim. Our KNN analysis (Fig 4) shows the opposite: these patients look healthy in **all** features, so the issue is the data, not the weights.
- *"A small threshold change would recover some of them."* This is true in isolation, but it ignores the cost. Our model-variant test (Fig 5) shows that every recovered patient comes with about one extra false alarm.

## Condition 2: final chart (with our annotations)

**What it got right:**
- It correctly derived recall (≈ 57%) and precision (≈ 72%) from the legend counts.
- It reproduced both FN types and the glucose-driven false positives.
- **It flagged one of our annotations as not verifiable from the chart:** *"youth / few pregnancies"* appears as written text, but the chart only shows the sum of the non-glucose features. This is a fair criticism, and our evidence for it is in the SHAP table, not in this chart.

**Where it went wrong:**
- *"Type B patients … sit further from the line."* Both types sit close to the boundary, so this misreads the plot.
- It again recommended fixes (reweighting features, moving the threshold) that our later analyses show do not work.

## What we learned

1. **The LLM reads visual encodings well**, even without annotations. Our chart design is readable on its own.
2. **It readily adds causal explanations and fixes that the chart cannot support.** It sounds confident, and the claims are plausible but untested. This is the lecture's warning, "It looks sexy but it's wrong", applied to interpretation rather than image generation.
3. **Annotations steer the interpretation.** With annotations it gave more detailed findings, but it also inherited and amplified our claims. It was right to flag one annotation as unsupported by the chart itself.

**Consequence for our presentation:**
- Every annotation on a chart must be backed by evidence visible in that chart or explicitly referenced.
- We now point to the SHAP table when we say "youth / few pregnancies".
