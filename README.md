# AI Club Group

Interpretable machine learning for diabetes risk prediction using Logistic Regression and SHAP on the Pima Indians Diabetes Dataset.

## Project Overview

This project investigates the behavior and interpretability of a Logistic Regression classifier trained on the Pima Indians Diabetes Dataset.

The dataset contains 768 patient records and eight input features: pregnancies, glucose, blood pressure, skin thickness, insulin, BMI, diabetes pedigree function, and age. The target variable indicates the recorded diabetes outcome.

The project uses data visualization to investigate how the model behaves, which input patterns are associated with correct and incorrect predictions, and how the model's learned relationships can be interpreted.

## Model and Dataset

- **Model:** Logistic Regression
- **Dataset:** Pima Indians Diabetes Dataset
- **Explainability technique:** SHAP
- **Dataset sources:**
  - [Kaggle](https://www.kaggle.com/code/mragpavank/pima-indians-diabetes-database)
  - [OpenML](https://www.openml.org/d/37)
  - [Github](https://github.com/ragav0705/diabetes-risk-prediction-case-study)
  - [XAI_Diabetes](https://github.com/Atharva309/XAI_diabetes)

## Phase I: How Does the Model Behave?

[Progress video](https://drive.google.com/drive/folders/108HpasWlHNA7T9G24Ts3YgbiF7hGl9uC)

We analyzed model predictions using visualizations of prediction outcomes, feature distributions, and error patterns. We investigated differences between correctly and incorrectly classified records rather than relying only on aggregate performance metrics.

## Team and Pairs

| Human-only pair (Group A)  | AI-aided pair (Group B)                                 |
| -------------------------- | ------------------------------------------------------- |
| Zahra Piriyam, Rawan Arafa | Syeda Nusraht Khaledur, Selvasubramanian Sivagirinathan |

## Repository Structure

| File                                                                  | Description                                                                                                                                                                                                  |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `data-preprocessing.ipynb`                                            | Loads the dataset, creates a stratified 80/20 train/test split (`random_state=42`) and saves the split files                                                                                                 |
| `X_train.xls`, `X_test.xls`, `y_train.xls`, `y_test.xls`              | Train/test split (CSV content)                                                                                                                                                                               |
| `model-training.ipynb`                                                | Trains Logistic Regression (C=1.0, solver=lbfgs, max_iter=1000, random_state=42), evaluates it on the test set and saves the predictions                                                                     |
| `logistic_regression_model.joblib`, `imputer.joblib`, `scaler.joblib` | Saved model, imputer and scaler                                                                                                                                                                              |
| `prediction_results.csv`                                              | 154 test records: input features, actual outcome, predicted label, probability                                                                                                                               |
| `phase1-human-group.ipynb`                                            | Phase I analysis – human-only pair (Group A)                                                                                                                                                                 |
| `phase1-ai-group.ipynb`                                               | Phase I analysis – AI-aided pair (Group B)                                                                                                                                                                   |
| `ai-interactions/phase1_ai_record.md`                                 | GenAI interaction record (Phase I)                                                                                                                                                                           |
| `ai_reflection_midpoint.md`                                           | Midpoint reflection on GenAI usage                                                                                                                                                                           |
| `ai_reflection_final.md`                                              | Final reflection on GenAI use (Phase I + II, both pairs)                                                                                                                                                     |
| `diabetes.csv`                                                        | Original Pima Indians Diabetes dataset (768 records)                                                                                                                                                         |
| `phase2-ai-group.ipynb`                                               | Phase II analysis – AI-aided pair (Zahra, Rawan): SHAP, KNN, LIME, model variants, neural network, synthetic what-if patients                                                                                |
| `phase2-human-group.ipynb`                                            | Phase II analysis – human-only pair (Syeda, Selvasubramanian): coefficients and odds ratios, exact log-odds contributions by error group, PCA + nearest neighbours, LIME comparison, glucose counterfactuals |
| `phase2_figures/`                                                     | Phase II figures (PNG), interactive Fig 3 (HTML) and `explorer_data.json`                                                                                                                                    |
| `phase2_explorer.html`                                                | Interactive explorer (linked views, patient card, onboarding help) – open in any browser, works offline                                                                                                      |
| `build_explorer.py`                                                   | Rebuilds `phase2_explorer.html` from `phase2_figures/explorer_data.json`                                                                                                                                     |
| `ai-interactions/phase2_ai_record.md`                                 | GenAI interaction record (Phase II, AI-aided pair)                                                                                                                                                           |
| `ai-interactions/phase2_interpretation_experiment.md`                 | AI4Vis experiment: can an LLM interpret our main chart?                                                                                                                                                      |
| `reflection/`                                                         | AI workflow map for the reflection (after Bühler et al., Lecture 06)                                                                                                                                         |
| `requirements.txt`                                                    | Python packages                                                                                                                                                                                              |
| `team-info.json`, `workload.json`                                     | Team members and workload                                                                                                                                                                                    |

**Note(clearation):** After the midpoint, we just re-ran `phase1-human-group.ipynb` from a clean state (stable sorting) and corrected the numbers in its observations and in `ai_reflection_midpoint.md` to match the outputs. The findings did not change.

## Phase II: What Did the Model Learn?

## Pairs switch roles

| AI-aided pair (Group A)    | Human-only pair (Group B)                               |
| -------------------------- | ------------------------------------------------------- |
| Zahra Piriyam, Rawan Arafa | Syeda Nusraht Khaledur, Selvasubramanian Sivagirinathan |

**Shared direction:** same model (Logistic Regression), same data, same main question — _why does the model rely so strongly on glucose, and why does it miss diabetic patients?_ — continuing from the Phase I finding that glucose drives both false alarms and missed diabetics. Each pair chooses its own techniques.

**Group A (AI-aided):** `phase2-ai-group.ipynb` — SHAP, KNN, LIME, model variants, a neural network (comparison model only) and synthetic what-if patients. Uses all 768 patients with 5-fold cross-validation (each patient explained by a model that never saw them), with the same preprocessing and model settings as `model-training.ipynb`.

- Interactive explorer (live demo): [Open in browser](https://zoha-piriyam.github.io/ai-club/phase2_explorer.html) · source file: [`phase2_explorer.html`](phase2_explorer.html)
- AI record: [`ai-interactions/phase2_ai_record.md`](ai-interactions/phase2_ai_record.md)

**Group B (assigned human-only pair):** [`phase2-human-group.ipynb`](phase2-human-group.ipynb) — investigates the saved Logistic Regression model using the same 154 test records as Phase I.

### Methods

- Learned coefficients and odds ratios.
- Exact log-odds contributions compared across correct predictions and error groups.
- LIME local explanations compared with exact contributions.
- Supporting PCA, weighted-neighbor analysis, and hypothetical glucose changes to reach the model boundary.

### Main findings

- Glucose has the largest standardized coefficient (+1.183).
- The six confidently missed positive cases have a mean glucose contribution of −0.704.
- In six selected false positives with glucose ≤140 and pregnancies >3, BMI and pregnancies contribute positively.
- Exact contributions and LIME coefficients explain different quantities. Their ranking overlap is descriptive and does not measure explanation accuracy.

### Scope and limitations

Group B uses the original 154 held-out records, while Group A uses five-fold out-of-sample predictions across all 768 records. Results therefore require care when comparing the pairs.

Error groups are mutually exclusive: confident misses are assigned first. The middle-glucose false-negative group consequently contains 12 records, compared with 13 in the full Phase I glucose range.

Hypothetical glucose changes describe the model boundary, not medical recommendations or causal effects.

## How to Run

1. Install the packages (scikit-learn must be version 1.7.2 to load the saved model):

   pip install -r requirements.txt

2. Open a notebook and run all cells (Kernel → Restart & Run All):

| Notebook                   | Phase | Pair                 | Uses                                        |
| -------------------------- | ----- | -------------------- | ------------------------------------------- |
| `phase1-human-group.ipynb` | I     | Human-only (Group A) | `prediction_results.csv`                    |
| `phase1-ai-group.ipynb`    | I     | AI-aided (Group B)   | `prediction_results.csv`                    |
| `phase2-human-group.ipynb` | II    | Human-only (Group B) | saved model, imputer, scaler and test split |
| `phase2-ai-group.ipynb`    | II    | AI-aided (Group A)   | `diabetes.csv` and the saved model settings |

All required files are included in the repository. `data-preprocessing.ipynb` and `model-training.ipynb` do not need to be run again.

3. Interactive explorer: open the [live demo](https://zoha-piriyam.github.io/ai-club/phase2_explorer.html), or download `phase2_explorer.html` and open it in a browser (works offline). To rebuild it, run `python build_explorer.py`.

## Final Presentation

[Watch our final presentation video](https://drive.google.com/file/d/16YqLgnn4bLJEgfDGT7_TaxqX0CTuJDYv/view?usp=drive_link)
