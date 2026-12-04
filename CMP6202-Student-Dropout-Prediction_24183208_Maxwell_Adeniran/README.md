# CMP6202 student dropout classification

This CMP6202 project compares Logistic Regression and Random Forest for classifying student dropout and graduation using enrolment and first-semester information. The notebook includes data checks, cross-validation, held-out evaluation and saved results. The findings are retrospective and do not establish a working early-warning service.

## Files

- `CMP6202_Student_Dropout_Prediction_Completed.ipynb`: annotated notebook with executed outputs.
- `data/dataset.csv`: exact 4,424-row Kaggle copy; SHA-256 `ff327a7ed348140d42dd682df49e36331e2ca91ca41b8fb9ad911a4f5fba0f4e`.
- `results/`: frozen protocol, row IDs, environment, cached test predictions, metrics, reports, diagnostics and audit.
- `figures/`: generated charts.
- `certificates/`: five supplied Kaggle completion certificates, reproduced in report Appendix B.
- `evidence/`: archived CV output tables, public source metadata and UCI comparison mappings.
- `originals/CMP6202_Student_Dropout_Prediction (7).ipynb`: unchanged starting notebook; historical search code and outputs.


## Run

Python **3.12.16** was used (`.python-version`) used; software versions are recorded in results/environment.json. From this folder, create a virtual environment and install `requirements.txt`. Open the completed notebook using that environment and run cells in order. Google Colab can open the notebook after uploading/unzipping this folder and changing its working directory to it, but its runtime versions must match the frozen environment for the manifest guard to pass. It does not mount or write to Google Drive.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name cmp6202 --display-name "Python (CMP6202)"
```

For a headless run: `.\.venv\Scripts\python.exe audit/run_notebook.py`. That runner uses a project-local kernel specification. Development helpers live under `audit/`; the report builder requires `python-docx`. Do not rebuild the notebook over personal edits.

## Experimental protocol

Graduate=0, Dropout=1; 794 unresolved Enrolled cases excluded. Original stratified 80/20 split, seed 42, 2,904 train and 726 test records. Nine categorical fields use one-hot encoding with unknown categories ignored, numeric LR inputs are standardised inside CV pipelines, binary inputs pass through. Second-semester and two uncertain financial variables are excluded. Both LR/RF run on 20 enrolment/background inputs and 28 first-semester/engineered inputs. Scholarship/macroeconomic timing is not independently confirmed.

The original notebook performed a five-fold training grid search. The continuation does not expand or repeat that search: it verifies the four saved winners with CV, refits them on training data, and retains first-semester LR as primary. Archived scores are labelled historical. No new test-based model or threshold selection occurs.

`results/frozen_manifest.json` is written before test prediction. The notebook records one test batch containing four frozen models and two duplicate majority-baseline comparisons, then reuses `test_predictions.csv`. **Keep the manifest, ledger and prediction cache together.** A changed configuration/environment fails the guard instead of silently overwriting results. Re-execution with the recorded cache verifies the workflow but does not independently re-predict the test set. Do not remove the guard to improve scores.

The ledger's manifest hash is over canonical UTF-8 JSON text with LF newlines (before Windows text-file newline translation); its prediction hash is over raw CSV bytes. The verification helper uses those same documented representations.

Model `.joblib` files are trusted local outputs and excluded from public packaging; recreate them from the notebook. Do not load untrusted pickle/joblib files.

## Provenance and limitations

Exact mirror: [Kaggle, THE DEVASTATOR, version 2](https://www.kaggle.com/datasets/thedevastator/higher-education-predictors-of-student-retention), dataset ID 2780494; public download byte match recorded. The mirror advertises CC0 1.0. The original authors and [UCI](https://doi.org/10.24432/C5MC89) identify CC BY 4.0. Retain attribution to Valentim Realinho, Jorge Machado, Luís Baptista and Mónica V. Martins, Polytechnic Institute of Portalegre. See `DATA_PROVENANCE.md`; no claim is made that the mirror uploader could waive original rights.

The UCI version has two additional grade predictors. All local rows correspond to UCI rows, with eight categorical recodings documented in evidence. Preserve local codes/order to reproduce the split. Source row numbers are positional identifiers, not person IDs.

Interpret as retrospective classification of known outcomes. No row-level withdrawal timestamps, prospective validation, external validation or demonstrated support intervention effect. Subgroup results are descriptive and small-group denominators matter. Historical library versions and original fitted model files were unavailable. Current versions are pinned and archived.

This public repository contains the technical coursework files and five course certificates. The written report, personal reflection and AI-use declaration are maintained separately for university submission.
