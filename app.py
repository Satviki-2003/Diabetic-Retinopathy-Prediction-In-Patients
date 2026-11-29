import streamlit as st
import pandas as pd
import pickle
import lightgbm: # needed to unpickle the model

st.set_page_config(
    page_title="Diabetic Retinopathy Risk Prediction (Demo)", page_icon="👁️", layout="centered"
)

@st.cache_resource
def load_sc():
    with open("Models/standard_scalar.pkl",'rb') as file:
        sc=pickle.load(file)
    return sc

@st.cache_resource
def load_lgbm():
    with open("Models/lgbm_tuned.pkl",'rb') as file:
        lgbm=pickle.load(file)
    return lgbm

def process_input(data):
    user_input_df=pd.DataFrame([data])
    scaled_data=load_sc().transform(user_input_df)
    return scaled_data

st.title("👁️ Diabetic Retinopathy Risk Prediction (Demo)")
st.info("""
A demo ML model that estimates a diabetic retinopathy risk label from age, blood pressure and cholesterol.

* **Model:** LightGBM trained on 6,000 records
* **Test result:** 94% recall, 66% precision at a 0.4 threshold (about 47% of patients without the condition are also flagged)
""")
st.warning("Demo only. Trained on a dataset of undocumented origin. Not a diagnostic tool and not medical advice.")
st.divider()

with st.sidebar:
    st.title("Input Values")
    age = st.slider("Age", 1, 120, 45)
    systolic_bp = st.number_input("Systolic BP (mmHg)", min_value=70.0, max_value=250.0, value=120.0)
    diastolic_bp = st.number_input("Diastolic BP (mmHg)", min_value=40.0, max_value=150.0, value=80.0)
    cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=80.0, max_value=500.0, value=200.0)
    submit_btn = st.button("Assess Risk", type="primary")

if submit_btn:
    user_input={
        "age":age,
        "systolic_bp":systolic_bp,
        "diastolic_bp":diastolic_bp,
        "cholesterol":cholesterol
    }
    scaled_data=process_input(user_input)
    lgbm=load_lgbm()
    preds_proba=lgbm.predict_proba(scaled_data)
    
    st.subheader("Assessment Results")
    risk_percentage = preds_proba[0][1] * 100

    if preds_proba[0][1]>0.4:
        st.error(
            f"**Higher Risk Predicted** — The model estimates a"
            f" **{risk_percentage:.1f}%** probability of retinopathy."
        )
    else:
        st.success(f"**Lower Risk Predicted**: estimated retinopathy probability {risk_percentage:.1f}% (below the 0.4 decision threshold).")
