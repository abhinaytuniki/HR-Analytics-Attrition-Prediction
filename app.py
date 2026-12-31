import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="HR Analytics Dashboard",
    layout="wide"
)

st.title("HR Workforce Analytics Dashboard")

df = pd.read_csv(
    "WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

department = st.sidebar.multiselect(
    "Select Department",
    df["Department"].unique(),
    default=df["Department"].unique()
)

filtered_df = df[
    df["Department"].isin(department)
]

total_employees = len(filtered_df)

attrition_count = (
    filtered_df["Attrition"] == "Yes"
).sum()

attrition_rate = (
    attrition_count / total_employees * 100
    if total_employees > 0 else 0
)

avg_salary = filtered_df["MonthlyIncome"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Employee Records", total_employees)
col2.metric("Employees Left", attrition_count)
col3.metric("Attrition Rate", f"{attrition_rate:.2f}%")
col4.metric(
    "Average Monthly Income",
    f"{avg_salary:,.0f}" if total_employees else "N/A"
)

st.subheader("Department-wise Attrition")

dept_attrition = (
    filtered_df.groupby("Department")["Attrition"]
    .apply(lambda x: x.eq("Yes").mean() * 100)
)

st.bar_chart(dept_attrition)

st.subheader("Overtime vs Attrition")

overtime_attrition = (
    filtered_df.groupby("OverTime")["Attrition"]
    .apply(lambda x: x.eq("Yes").mean() * 100)
)

st.bar_chart(overtime_attrition)

st.subheader("Salary Distribution by Attrition")

if total_employees > 0:
    fig, ax = plt.subplots()

    for status in filtered_df["Attrition"].unique():
        salaries = filtered_df[
            filtered_df["Attrition"] == status
        ]["MonthlyIncome"]

        ax.hist(
            salaries,
            bins=20,
            alpha=0.5,
            label=status
        )

    ax.legend()
    ax.set_xlabel("Monthly Income")
    ax.set_ylabel("Employee Records")

    st.pyplot(fig)
else:
    st.info("Select at least one department.")

st.subheader("Employee Dataset")

st.dataframe(filtered_df)
