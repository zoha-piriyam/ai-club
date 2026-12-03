"""AI-enabled VA workflow (after Bühler et al., IEEE CG&A 2025, shown in Lecture 06),
annotated with where GenAI was used by the AI-aided pair in Phase II."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(13, 6.2)); ax.set_xlim(0, 13); ax.set_ylim(0, 6.2); ax.axis("off")
stages = ["Data", "Data\nprocessing", "Vis components\n(charts)", "Vis system\n(views & configs)", "VA tool\n(explorer)", "Analyst\n(intent)"]
xs = [0.9, 3.0, 5.1, 7.2, 9.3, 11.6]
for x, s in zip(xs, stages):
    ax.add_patch(FancyBboxPatch((x - 0.85, 2.7), 1.7, 0.95, boxstyle="round,pad=0.04,rounding_size=0.12", fc="#EEF1F5", ec="#C9D2E3", lw=1.2))
    ax.text(x, 3.17, s, ha="center", va="center", fontsize=10, color="#333F48")
for a, b in zip(xs[:-1], xs[1:]):
    ax.annotate("", xy=(b - 0.9, 3.17), xytext=(a + 0.9, 3.17), arrowprops=dict(arrowstyle="->", color="#8A939C", lw=1.4))
def tag(x, y, name, text, col, used=True):
    ax.add_patch(FancyBboxPatch((x - 1.0, y - 0.32), 2.0, 0.64, boxstyle="round,pad=0.03,rounding_size=0.1", fc=col if used else "white", ec=col, lw=1.4))
    ax.text(x, y + 0.06, name, ha="center", va="center", fontsize=9.5, fontweight="bold", color="white" if used else col)
    ax.text(x, y - 0.62, text, ha="center", va="top", fontsize=8.3, color="#4A5868", wrap=True)
# AI-supported vis creation (orange in the lecture)
tag(2.05, 5.55, "Data2Code", "all notebook code\n(SHAP, KNN, LIME, MLP)", "#E98A7E")
tag(5.1, 5.55, "Task2VisConf", "chart type per question\n(+ reasons)", "#E98A7E")
tag(8.25, 5.55, "VisComp2Tool", "notebook views →\ninteractive explorer", "#E98A7E")
# AI-supported data processing (blue)
tag(1.95, 1.45, "Data2Data", "synthetic what-if\npatients (Fig 10)", "#6E7FA3")
# AI-supported interaction (green)
tag(9.3, 1.45, "Task2Interact", "onboarding help text\nin the explorer", "#9EB8B0")
tag(11.6, 1.45, "Interpretation", "AI read our charts:\nencoding right, causes not", "#9EB8B0")
for x in [2.05, 5.1, 8.25]: ax.plot([x, x], [4.45, 3.7], color="#E98A7E", lw=1, ls=":")
for x in [1.95, 9.3, 11.6]: ax.plot([x, x], [1.77, 2.65], color="#9EB8B0" if x > 5 else "#6E7FA3", lw=1, ls=":")
ax.text(0.1, 6.05, "Where GenAI entered our Phase II pipeline", fontsize=14, fontweight="bold", color="#333F48")
ax.text(12.95, 0.05, "Workflow after Bühler et al., IEEE CG&A 2025 (Lecture 06)", ha="right", fontsize=8, color="#8A939C")
ax.text(0.1, 0.05, "Human-only steps: hypotheses accepted / rejected, verifying every number, judging small subgroups", fontsize=8.5, color="#4A5868", style="italic")
plt.savefig("reflection/ai_workflow_map.png", dpi=200, bbox_inches="tight")
print("saved")
