import pandas as pd
import streamlit as st
import pickle

model=pickle.load(open("model.pkl", "rb"))

st.header("PROJECT TITLE")
st.title("Employee Attrition Prediction Dashboard")
st.divider()

st.header("Enter Empolyee Details")

age = st.number_input("Age", min_value=18, max_value=70)
daily_rate = st.number_input("DailyRate", min_value=1)
distance = st.number_input("DistanceFromHome", min_value=0)
education_field = st.selectbox("EducationField",
    ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Human Resources", "Other"])
employee_number = st.number_input("EmployeeNumber", min_value=1)
hourly_rate = st.number_input("HourlyRate", min_value=1)
job_satisfaction = st.number_input("JobSatisfaction", min_value=1, max_value=4)
monthly_income = st.number_input("MonthlyIncome", min_value=100)
monthly_rate = st.number_input("MonthlyRate", min_value=100)
num_companies = st.number_input("NumCompaniesWorked", min_value=0)
overtime = st.selectbox("OverTime", ["Yes", "No"])
percent_hike = st.number_input("PercentSalaryHike", min_value=0)
total_working_years = st.number_input("TotalWorkingYears", min_value=0)
years_current_role = st.number_input("YearsInCurrentRole", min_value=0)
years_current_manager = st.number_input("YearsWithCurrManager", min_value=0)


# converting label encoded
overtime_encoded = 1 if overtime == "Yes" else 0
education_map = {
    "Life Sciences": 1,
    "Medical": 2,
    "Marketing": 3,
    "Technical Degree": 4,
    "Human Resources": 5,
    "Other": 6
}

education_encoded = education_map[education_field]

input_df = pd.DataFrame([{
    "Age": age,
    "DailyRate": daily_rate,
    "DistanceFromHome": distance,
    "EducationField": education_encoded,
    "EmployeeNumber": employee_number,
    "HourlyRate": hourly_rate,
    "JobSatisfaction": job_satisfaction,
    "MonthlyIncome": monthly_income,
    "MonthlyRate": monthly_rate,
    "NumCompaniesWorked": num_companies,
    "OverTime": overtime_encoded,
    "PercentSalaryHike": percent_hike,
    "TotalWorkingYears": total_working_years,
    "YearsInCurrentRole": years_current_role,
    "YearsWithCurrManager": years_current_manager
}])


if st.button("Predict Attrition"):
    pred = model.predict(input_df)[0]

    attrition_output = "Yes" if pred == "Yes" or pred == 1 else "No"

    st.success(f"### Employee Attrition: **{attrition_output}**")
