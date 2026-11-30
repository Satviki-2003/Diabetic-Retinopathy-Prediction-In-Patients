# 👁️ Diabetic Retinopathy Risk Prediction (Demo)

<p align="left">
  <a href="https://diabetic-retinopathy-prediction-in-patients-elkiihcvnlajffbyre.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Streamlit-Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=FF4B4B" alt="Streamlit Live Demo">
  </a>
</p>

A Streamlit demo that uses a tuned **LightGBM** classifier to estimate a diabetic retinopathy risk label from age, blood pressure and cholesterol.

> **Demo only.** The dataset was provided by the program mentors, and its original source and collection method are not documented. This project is a modeling exercise, not clinical evidence. It is not a diagnostic tool and not medical advice.

---

## 📌 Overview

The model takes four tabular features and returns a predicted probability for the retinopathy label. A fixed decision threshold of 0.4 is applied, and the tuned LightGBM was selected because it reached the highest recall on the test set (at the cost of precision).

## 🔄 Pipeline Overview

<div align="center">
  <img src="assets/retinopathy_architecture.png" alt="Diabetic Retinopathy Risk Prediction pipeline" width="100%"/>
</div>

## Demo

![App Demo](assets/Demo-video.gif)

---

## 📈 Results

Test set: 1,200 records (20% split, `random_state=42`), 625 with the retinopathy label and 575 without.

**Tuned LightGBM at a 0.4 threshold:** accuracy 0.71, precision 0.66, recall 0.94.

| | Predicted: no retinopathy | Predicted: retinopathy |
|---|---|---|
| **Actual: no retinopathy** | 270 | 305 |
| **Actual: retinopathy** | 40 | 585 |

It caught 585 of 625 positive cases and missed 40. It also flagged 305 of 575 negative cases, so specificity is about 47%.

### Model comparison (0.4 threshold)

| Model | Accuracy | Precision | Recall |
|---|---|---|---|
| Logistic Regression | 0.74 | 0.72 | 0.83 |
| SVC | 0.74 | 0.73 | 0.82 |
| SVC Tuned | 0.74 | 0.71 | 0.86 |
| Random Forest | 0.72 | 0.70 | 0.83 |
| Random Forest Tuned | 0.74 | 0.71 | 0.86 |
| XGBoost | 0.72 | 0.70 | 0.82 |
| XGBoost Tuned | 0.73 | 0.70 | 0.85 |
| LightGBM | 0.73 | 0.70 | 0.84 |
| **LightGBM Tuned** | **0.71** | **0.66** | **0.94** |
| KNN | 0.73 | 0.73 | 0.77 |
| KNN Tuned | 0.74 | 0.72 | 0.81 |
| Stacking | 0.74 | 0.72 | 0.83 |

**ROC-AUC is about 0.82 to 0.83 for every tuned model**, and precision at 94% recall is 0.64 to 0.66 for all of them. So no model ranks records meaningfully better than the others. Tuned LightGBM stands out on recall because of where its operating point sits (likely the recall-tuned `scale_pos_weight`), not because it discriminates better. A simple model such as logistic regression performs comparably.

**Method notes**
- Tuned models used 5-fold grid search optimizing recall, then were scored at a fixed 0.4 threshold on the test set.
- All models were compared on the same test set, so the reported numbers are slightly optimistic.

---

## ⚠️ Limitations

- Undocumented data source; results are not clinical evidence.
- Only four features (age, systolic BP, diastolic BP, cholesterol), with no retinal or glucose data.
- Low specificity (about 47%) at the chosen threshold: many records without the label are flagged.
- A single train/test split, with no external validation.
- Inputs outside the training data's range can give meaningless output.

---

## 📁 Repository Structure

```text
├── app.py                                   # Streamlit app
├── assets/
│   ├── retinopathy_architecture.png         # Pipeline overview
│   └── Demo-video.gif                       # App demo
├── notebook/
│   └── Diabetic_Retinopathy_prediction_In_Patients.ipynb
├── Models/
│   ├── standard_scaler.pkl                  # Fitted StandardScaler
│   └── lgbm_tuned.pkl                       # Tuned LightGBM model
├── requirements.txt
└── README.md
```

## 🛠️ Tech Stack

- **App:** Streamlit
- **Data:** Pandas
- **Modeling:** LightGBM, scikit-learn (XGBoost, SVC, random forest, KNN and stacking as benchmarks)
- **Serialization:** Pickle

## 📊 Input Features

| Feature | Field | Description |
|---|---|---|
| Age | `age` | Years (slider range: [your range]) |
| Systolic BP | `systolic_bp` | mmHg (input range 70 to 250) |
| Diastolic BP | `diastolic_bp` | mmHg (input range 40 to 150) |
| Cholesterol | `cholesterol` | mg/dL (input range 80 to 500) |

Inputs are scaled with the saved `StandardScaler`, and the app marks a record as **higher risk predicted** when the predicted probability is above 0.4 (otherwise **lower risk predicted**).

---

## 🚀 Quickstart

Tested with Python [your version].

1. Clone the repository:
   ```bash
   git clone https://github.com/Satviki-2003/Diabetic-Retinopathy-Prediction-In-Patients.git
   cd Diabetic-Retinopathy-Prediction-In-Patients
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Make sure `standard_scaler.pkl` and `lgbm_tuned.pkl` are in the `Models/` folder.
4. Run the app:
   ```bash
   streamlit run app.py
   ```

To retrain, run the notebook in `notebook/` (it expects `dataset.csv`, which is not included).

## ⚠️ Disclaimer

For educational demonstration only. Not a diagnostic tool and not a substitute for professional medical advice.
