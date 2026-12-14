
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Parkinson's Disease Analytics",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# 2. LOAD MODEL AND PREPROCESSOR
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

model_path = BASE_DIR / "models" / "random_forest_model.pkl"
preprocessor_path = BASE_DIR / "models" / "preprocessor.pkl"

try:
    model = joblib.load(model_path)
    preprocessor = joblib.load(preprocessor_path)
except FileNotFoundError:
    st.error("Model files not found. Please check the models folder.")
    st.stop()

# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("🧠 Parkinson's Disease Analytics")

st.markdown(
    "### Synthetic Dataset Classification & Analytics"
)

st.info(
    "Educational and portfolio demonstration only. "
    "This application does not diagnose Parkinson's disease "
    "or provide medical advice."
)

st.divider()

# ==========================================
# 4. USER INPUT FORM
# ==========================================

st.subheader("Enter Dataset Feature Values")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    # ------------------------------------------
    # PERSONAL AND LIFESTYLE INFORMATION
    # ------------------------------------------

    with col1:

        st.markdown("#### Personal Information")

        age = st.slider(
            "Age",
            min_value=50,
            max_value=89,
            value=65
        )

        gender_label = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )
        gender = 0 if gender_label == "Male" else 1

        ethnicity_label = st.selectbox(
            "Ethnicity",
            ["Caucasian", "African American", "Asian", "Other"]
        )

        ethnicity_mapping = {
            "Caucasian": 0,
            "African American": 1,
            "Asian": 2,
            "Other": 3
        }

        ethnicity = ethnicity_mapping[ethnicity_label]

        education_label = st.selectbox(
            "Education Level",
            ["None", "High School", "Bachelor's", "Higher"]
        )

        education_mapping = {
            "None": 0,
            "High School": 1,
            "Bachelor's": 2,
            "Higher": 3
        }

        education = education_mapping[education_label]

        st.markdown("#### Lifestyle Information")

        bmi = st.number_input(
            "BMI",
            min_value=15.0,
            max_value=40.0,
            value=25.0
        )

        smoking_label = st.selectbox(
            "Smoking",
            ["No", "Yes"]
        )
        smoking = 0 if smoking_label == "No" else 1

        alcohol = st.slider(
            "Alcohol Consumption",
            0.0, 20.0, 5.0
        )

        activity = st.slider(
            "Physical Activity",
            0.0, 10.0, 5.0
        )

        diet = st.slider(
            "Diet Quality",
            0.0, 10.0, 5.0
        )

        sleep = st.slider(
            "Sleep Quality",
            4.0, 10.0, 7.0
        )

    # ------------------------------------------
    # MEDICAL HISTORY AND HEALTH INFORMATION
    # ------------------------------------------

    with col2:

        st.markdown("#### Medical History")

        family_label = st.selectbox(
            "Family History of Parkinson's",
            ["No", "Yes"]
        )
        family = 0 if family_label == "No" else 1

        tbi_label = st.selectbox(
            "Traumatic Brain Injury",
            ["No", "Yes"]
        )
        tbi = 0 if tbi_label == "No" else 1

        hypertension_label = st.selectbox(
            "Hypertension",
            ["No", "Yes"]
        )
        hypertension = 0 if hypertension_label == "No" else 1

        diabetes_label = st.selectbox(
            "Diabetes",
            ["No", "Yes"]
        )
        diabetes = 0 if diabetes_label == "No" else 1

        depression_label = st.selectbox(
            "Depression",
            ["No", "Yes"]
        )
        depression = 0 if depression_label == "No" else 1

        stroke_label = st.selectbox(
            "Stroke",
            ["No", "Yes"]
        )
        stroke = 0 if stroke_label == "No" else 1

        st.markdown("#### Blood Pressure")

        systolic = st.number_input(
            "Systolic BP",
            min_value=90,
            max_value=179,
            value=120
        )

        diastolic = st.number_input(
            "Diastolic BP",
            min_value=60,
            max_value=119,
            value=80
        )

        st.markdown("#### Cholesterol Information")

        cholesterol = st.number_input(
            "Total Cholesterol",
            min_value=150.0,
            max_value=300.0,
            value=200.0
        )

        ldl = st.number_input(
            "LDL Cholesterol",
            min_value=50.0,
            max_value=200.0,
            value=100.0
        )

        hdl = st.number_input(
            "HDL Cholesterol",
            min_value=20.0,
            max_value=100.0,
            value=50.0
        )

        triglycerides = st.number_input(
            "Triglycerides",
            min_value=50.0,
            max_value=400.0,
            value=150.0
        )

    st.divider()

    submitted = st.form_submit_button(
        "🔍 Run Experimental Classification",
        use_container_width=True
    )

# ==========================================
# 5. MODEL PREDICTION
# ==========================================

if submitted:

    input_data = pd.DataFrame([{

        "Age": age,
        "Gender": gender,
        "Ethnicity": ethnicity,
        "EducationLevel": education,
        "BMI": bmi,
        "Smoking": smoking,
        "AlcoholConsumption": alcohol,
        "PhysicalActivity": activity,
        "DietQuality": diet,
        "SleepQuality": sleep,
        "FamilyHistoryParkinsons": family,
        "TraumaticBrainInjury": tbi,
        "Hypertension": hypertension,
        "Diabetes": diabetes,
        "Depression": depression,
        "Stroke": stroke,
        "SystolicBP": systolic,
        "DiastolicBP": diastolic,
        "CholesterolTotal": cholesterol,
        "CholesterolLDL": ldl,
        "CholesterolHDL": hdl,
        "CholesterolTriglycerides": triglycerides

    }])

    transformed_data = preprocessor.transform(input_data)

    prediction = model.predict(transformed_data)[0]

    probability = model.predict_proba(transformed_data)[0][1]

    st.divider()

    st.subheader("Experimental Model Output")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.metric(
            "Predicted Synthetic Dataset Class",
            int(prediction)
        )

    with result_col2:

        st.metric(
            "Model Score for Class 1",
            f"{probability:.2%}"
        )

    st.caption(
        "Class 0 = No | Class 1 = Yes, according to the dataset coding."
    )

    st.warning(
        "This is an experimental classification of a synthetic dataset. "
        "The model score is not a medical risk probability or diagnosis."
    )

# ==========================================
# 6. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    **Parkinson's Disease Analytics**

    Built with Python, Pandas, Scikit-learn and Streamlit.

    Portfolio project | Synthetic dataset | Educational use only.
    """
)
