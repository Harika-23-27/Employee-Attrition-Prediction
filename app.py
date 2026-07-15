import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load model
model = joblib.load("employee_model.pkl")

st.set_page_config(
    page_title="Employee Attrition Prediction",
    page_icon="📊",
    layout="centered"
)
st.sidebar.title("Project Information")

st.sidebar.write("""
Project Name:
Employee Attrition Prediction System with Python

Algorithm:
Random Forest Classifier

Dataset:
IBM HR Analytics Dataset

Model Accuracy:
84.01%
""")

st.title("Employee Attrition Prediction System with Python")

st.markdown("""
### Employee Retention Analysis

This application is developed using Python to analyze employee details and predict whether an employee is likely to stay in or leave the company.

Please enter the employee details below and click **Predict**.
""")
st.success("Employee Attrition Prediction System with Python is ready to use.")
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Algorithm", "Random Forest")

with col2:
    st.metric("Accuracy", "84.01%")

with col3:
    st.metric("Dataset", "IBM HR")
# Inputs

age = st.number_input(
    "Enter Age",
    min_value=18,
    max_value=60,
    value=30
)

income = st.number_input(
    "Enter Monthly Income (₹)",
    min_value=1000,
    value=5000
)

years = st.number_input(
    "Enter Years At Company",
    min_value=0,
    max_value=40,
    value=5
)

job = st.selectbox(
    "Job Satisfaction",
    [
        "1 - Low",
        "2 - Medium",
        "3 - High",
        "4 - Very High"
    ]
)

job = int(job[0])

balance = st.selectbox(
    "Work Life Balance",
    [
        "1 - Poor",
        "2 - Fair",
        "3 - Good",
        "4 - Excellent"
    ]
)

balance = int(balance[0])

overtime = st.selectbox(
    "Does the employee work overtime?",
    ["No", "Yes"]
)

# overtime = 1 if overtime == "Yes" else 0

overtime = 1 if overtime == "Yes" else 0

if st.button("Predict"):

    data = pd.DataFrame([[
        age,
        income,
        years,
        job,
        balance,
        overtime
    ]],

    columns=[
        "Age",
        "MonthlyIncome",
        "YearsAtCompany",
        "JobSatisfaction",
        "WorkLifeBalance",
        "OverTime"
    ])

    prediction = model.predict(data)

    if prediction[0] == 1:

        st.error("Employee is likely to leave the company.")

    else:

        st.success("Employee is likely to stay.")
        st.subheader("Employee Details")

    employee_data = pd.DataFrame({
        "Age": [age],
        "Monthly Income": [income],
        "Years At Company": [years],
        "Job Satisfaction": [job],
        "Work Life Balance": [balance],
        "OverTime": ["Yes" if overtime == 1 else "No"]
    })

    st.dataframe(employee_data)

    st.divider()

    st.caption(
        "Employee Attrition Prediction System | Built using Python, Streamlit and Pandas and Random Forest Classifier"
    )

