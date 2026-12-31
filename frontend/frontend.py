

import streamlit as st
import requests

# ==========================================
# FastAPI Backend Configuration
# ==========================================

API_URL = "http://127.0.0.1:8000/predict"


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Credit Risk Assessment",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# Custom UI Styling
# ==========================================

st.markdown(
    """
    <style>

    /* Main Application Title */
    h1 {
        font-size: 2.2rem !important;
        font-weight: 750 !important;
        color: #7DD3FC !important;
    }

    /* Section Headings */
    h2, h3 {
        font-size: 1.5rem !important;
        font-weight: 650 !important;
        color: #67E8F9 !important;
    }

    /* General Description */
    p {
        font-size: 1rem !important;
        color: #C4B5FD !important;
    }

    /* Caption */
    [data-testid="stCaptionContainer"] p {
        font-size: 0.95rem !important;
        color: #94A3B8 !important;
    }

    /* Input Labels */
    [data-testid="stWidgetLabel"] p {
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        color: #7DD3FC !important;
    }

    /* Input Text */
    input, textarea {
        font-size: 1rem !important;
        color: #F1F5F9 !important;
    }

    /* Selectbox */
    [data-baseweb="select"] {
        font-size: 1rem !important;
    }

    /* Assessment Button */
    div.stButton > button {
        font-size: 1rem !important;
        font-weight: 650 !important;
        min-height: 48px;
        border-radius: 8px;
        background-color: #0D9488;
        color: white;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #0F766E;
        border: 1px solid #5EEAD4;
        color: white;
    }

    /* Sidebar Background */
    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# Sidebar
# ==========================================

with st.sidebar:

    st.title("🏦 Credit AI")

    st.caption("Intelligent Credit Risk Platform")

    st.divider()

    st.subheader("📌 Assessment Guide")

    st.markdown(
        """
        **1 — Applicant Information**

        Enter personal and employment details.

        **2 — Loan Information**

        Provide loan amount, interest rate and purpose.

        **3 — Credit History**

        Enter credit profile and previous default information.

        **4 — Risk Assessment**

        Submit the information for model prediction.
        """
    )

    st.divider()

    st.subheader("🤖 About the Model")

    st.caption(
        "Machine Learning based credit risk prediction system."
    )

    st.divider()

    st.caption("Credit Risk Assessment | Version 1.0")


# ==========================================
# Application Header
# ==========================================

st.title("🏦 Credit Risk Assessment")

st.caption(
    "Intelligent Credit Risk Evaluation "
    "Powered by Machine Learning"
)

st.divider()


# ==========================================
# Applicant Information
# ==========================================

st.subheader("👤 Applicant Information")

st.write(
    "Enter the applicant's personal and financial background."
)

col1, col2 = st.columns(2)

with col1:

    person_age = st.number_input(
        "Applicant Age",
        min_value=18,
        max_value=99,
        value=25,
        step=1
    )

    person_income = st.number_input(
        "Annual Income ($)",
        min_value=4001,
        value=50000,
        step=1000
    )

with col2:

    person_emp_length = st.number_input(
        "Employment Length (Years)",
        min_value=0.0,
        value=3.0,
        step=0.5
    )

    person_home_ownership = st.selectbox(
        "Home Ownership",
        ["RENT", "OWN", "MORTGAGE", "OTHER"]
    )

st.divider()


# ==========================================
# Loan Information
# ==========================================

st.subheader("💰 Loan Information")

st.write(
    "Provide details about the requested loan."
)

col1, col2 = st.columns(2)

with col1:

    loan_amnt = st.number_input(
        "Loan Amount ($)",
        min_value=1.0,
        value=10000.0,
        step=500.0
    )

    loan_int_rate = st.number_input(
        "Loan Interest Rate (%)",
        min_value=0.1,
        value=11.5,
        step=0.1
    )

with col2:

    loan_percent_income = st.number_input(
        "Loan Percent of Income",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.01,
        format="%.2f"
    )

    loan_intent = st.selectbox(
        "Loan Purpose",
        [
            "PERSONAL",
            "EDUCATION",
            "MEDICAL",
            "VENTURE",
            "HOMEIMPROVEMENT",
            "DEBTCONSOLIDATION"
        ]
    )

st.divider()


# ==========================================
# Credit History
# ==========================================

st.subheader("📊 Credit History")

st.write(
    "Provide the applicant's credit history and credit profile."
)

col1, col2 = st.columns(2)

with col1:

    loan_grade = st.selectbox(
        "Loan Grade",
        ["A", "B", "C", "D", "E", "F", "G"]
    )

    cb_person_default_on_file = st.selectbox(
        "Previous Default on File",
        ["N", "Y"]
    )

with col2:

    cb_person_cred_hist_length = st.number_input(
        "Credit History Length (Years)",
        min_value=0,
        value=4,
        step=1
    )

st.divider()


# ==========================================
# Credit Risk Assessment
# ==========================================

st.subheader("🔍 Credit Risk Assessment")

st.write(
    "Review the applicant information and initiate the credit risk assessment."
)


if st.button(
    "Assess Credit Risk",
    type="primary",
    use_container_width=True
):

    # Prepare Input Data

    input_data = {
        "person_age": person_age,
        "person_income": person_income,
        "person_emp_length": person_emp_length,
        "loan_amnt": loan_amnt,
        "loan_int_rate": loan_int_rate,
        "loan_percent_income": loan_percent_income,
        "cb_person_cred_hist_length": cb_person_cred_hist_length,
        "person_home_ownership": person_home_ownership,
        "loan_intent": loan_intent,
        "loan_grade": loan_grade,
        "cb_person_default_on_file": cb_person_default_on_file
    }

    # Send Request to FastAPI

    try:

        with st.spinner("Analyzing applicant credit risk..."):

            response = requests.post(
                API_URL,
                json=input_data,
                timeout=30
            )

            response.raise_for_status()

            result = response.json()

        # Extract Prediction Result

        prediction = result["prediction"]
        probability = result["probability"]

        # Validate API Response

        if prediction not in [0, 1] or not 0 <= probability <= 1:

            st.error("Invalid prediction result received from API.")

        else:

            # Determine Risk Level

            if prediction == 0:

                risk_level = "Low Default Risk"
                risk_color = "#22C55E"

                risk_message = (
                    "The applicant is predicted to have a "
                    "lower likelihood of loan default."
                )

            else:

                risk_level = "High Default Risk"
                risk_color = "#EF4444"

                risk_message = (
                    "The applicant is predicted to have a "
                    "higher likelihood of loan default."
                )

            # Display Assessment Result

            st.divider()

            st.subheader("📊 Assessment Result")

            # Professional Risk Assessment Card

            st.html(
                f"""
                <div style="
                    background-color: #1E293B;
                    border: 1px solid {risk_color};
                    border-left: 6px solid {risk_color};
                    border-radius: 12px;
                    padding: 25px;
                    margin-top: 10px;
                ">

                    <p style="
                        color: #94A3B8;
                        font-size: 14px;
                        font-weight: 600;
                        letter-spacing: 1px;
                    ">
                        CUSTOMER RISK ASSESSMENT
                    </p>

                    <h2 style="
                        color: {risk_color} !important;
                        font-size: 1.7rem;
                        font-weight: 750;
                        margin: 8px 0;
                    ">
                        {risk_level}
                    </h2>

                    <p style="
                        color: #F1F5F9;
                        font-size: 1.25rem;
                        font-weight: 600;
                    ">
                        Default Probability: {probability:.2%}
                    </p>

                    <p style="
                        color: #CBD5E1;
                        font-size: 0.95rem;
                        margin-top: 12px;
                    ">
                        {risk_message}
                    </p>

                </div>
                """
            )

    # API Error Handling

    except requests.exceptions.RequestException as e:

        st.error(f"API Connection Error: {e}")

    except (ValueError, KeyError, TypeError) as e:

        st.error(f"Invalid API response: {e}")
