# ==========================================================
# Employee Attrition Prediction using Machine Learning
# Developed By : Harika Veduru
# ==========================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# LOAD MODEL
# ==========================================================

MODEL_PATH = "employee_model.pkl"

if not os.path.exists(MODEL_PATH):
    st.error("❌ employee_model.pkl not found.")
    st.stop()

model = joblib.load(MODEL_PATH)

# ==========================================================
# SESSION STATE
# ==========================================================

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/conference-call.png",
        width=80
    )

    st.title("HR Analytics")

    st.markdown("---")

    st.markdown("""
### Project Details

**Project**

Employee Attrition Prediction

**Algorithm**

Random Forest Classifier

**Dataset**

IBM HR Analytics

**Programming**

Python

**Framework**

Streamlit

**Model Accuracy**

84.01%
""")

    st.markdown("---")

    theme = st.radio(
        "Choose Theme",
        ["Light", "Dark"]
    )

    st.session_state.theme = theme

    st.markdown("---")

    st.success("System Ready")

# ==========================================================
# LIGHT THEME
# ==========================================================

if st.session_state.theme == "Light":

    st.markdown("""

<style>

.main{

background:#f5f7fa;

}

.block-container{

padding-top:2rem;

padding-bottom:2rem;

}

.metric-card{

background:white;

padding:20px;

border-radius:12px;

box-shadow:0px 2px 8px rgba(0,0,0,0.1);

}

.stButton>button{

background:#1565C0;

color:white;

font-weight:bold;

border-radius:10px;

height:50px;

width:100%;

}

.stButton>button:hover{

background:#0D47A1;

}

</style>

""", unsafe_allow_html=True)

# ==========================================================
# DARK THEME
# ==========================================================

else:

    st.markdown("""

<style>

.stApp{

background:#111827;

color:white;

}

.metric-card{

background:#1F2937;

padding:20px;

border-radius:12px;

}

.stButton>button{

background:#2563EB;

color:white;

font-weight:bold;

border-radius:10px;

height:50px;

width:100%;

}

.stButton>button:hover{

background:#1D4ED8;

}

</style>

""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

st.title("🏢 HR Analytics Dashboard")

st.markdown("## Employee Attrition Prediction using Machine Learning")

st.write(
"""
This dashboard predicts whether an employee is likely to
stay in the organization or leave based on employee
attributes and workplace factors.
"""
)

st.success("Model Loaded Successfully")

st.markdown("---")

# ==========================================================
# DASHBOARD CARDS
# ==========================================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Algorithm", "Random Forest")

with c2:
    st.metric("Accuracy", "84.01%")

with c3:
    st.metric("Dataset", "IBM HR")

with c4:
    st.metric("Prediction", "Ready")

st.markdown("---")

# ==========================================================
# EMPLOYEE INFORMATION
# ==========================================================

st.header("👤 Employee Information")

st.write("Fill all employee details below.")

personal, jobinfo = st.tabs([
    "Personal Details",
    "Job Details"
])

with personal:

    col1, col2, col3 = st.columns(3)

    with col1:

        age = st.number_input(
            "Age",
            18,
            60,
            30
        )

    with col2:

        distance = st.number_input(
            "Distance From Home",
            1,
            30,
            5
        )

    with col3:

        total_years = st.number_input(
            "Total Working Years",
            0,
            40,
            8
        )