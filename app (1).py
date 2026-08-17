
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Student Data Analysis",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Student Data Analysis App")
st.write("A simple data analysis application built using Streamlit.")

# Create dataset
data = {
    "Student": [
        "Snehankitha",
        "Rahul",
        "Priya",
        "Anjali",
        "Kiran",
        "Sneha",
        "Arjun",
        "Neha"
    ],
    "Age": [22, 21, 23, 22, 24, 21, 23, 22],
    "Marks": [85, 78, 92, 88, 75, 90, 82, 95],
    "Department": [
        "Business Analytics",
        "Computer Science",
        "Business Analytics",
        "Data Science",
        "Computer Science",
        "Data Science",
        "Business Analytics",
        "Data Science"
    ]
}

df = pd.DataFrame(data)

# Sidebar
st.sidebar.header("🔍 Filter Data")

department = st.sidebar.selectbox(
    "Select Department",
    ["All"] + list(df["Department"].unique())
)

# Filter dataset
if department == "All":
    filtered_df = df
else:
    filtered_df = df[df["Department"] == department]

# Display dataset
st.header("📋 Student Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Metrics
st.header("📈 Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Students",
        len(filtered_df)
    )

with col2:
    st.metric(
        "Average Marks",
        round(filtered_df["Marks"].mean(), 2)
    )

with col3:
    st.metric(
        "Highest Marks",
        filtered_df["Marks"].max()
    )

# Bar chart
st.header("📊 Student Marks")

st.bar_chart(
    filtered_df.set_index("Student")["Marks"]
)

# Department distribution
st.header("🎓 Department Distribution")

department_count = filtered_df["Department"].value_counts()

st.bar_chart(department_count)

# Conclusion
st.success(
    "Student data analysis completed successfully! 🎉"
)
