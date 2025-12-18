import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# =========================
# TITLE & PROFILE SECTION
# =========================
st.title("Welcome to My Portfolio")

col1, col2 = st.columns([1, 2])

with col1:
    st.image("raegan.jpeg", width=200)

with col2:
    st.subheader("Raegan Ammar Prawira")
    st.write("Data Analyst | Streamlit Portfolio")

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("assignment_employee_survey.csv")

# =========================
# PROJECT DESCRIPTION
# =========================
st.subheader("Employee Survey Data")
st.write("This project aims to evaluate factors that drive employee satisfaction rate.")
st.write("Below is the employee survey dataset used in this analysis.")

# =========================
# FILTER SECTION
# =========================
st.subheader("Filter Data")

dept_filter = st.selectbox(
    "Select Department",
    options=["All"] + sorted(df["dept"].unique())
)

if dept_filter == "All":
    df_filtered = df
else:
    df_filtered = df[df["dept"] == dept_filter]

# =========================
# DATAFRAME DISPLAY
# =========================
st.dataframe(df_filtered)

# =========================
# PROBLEM STATEMENT
# =========================
st.subheader("Problem Statement")
st.write("""
This project analyzes employee survey data to understand
factors influencing employee satisfaction and work-life balance.
Insights from this analysis can help HR teams improve employee
retention and overall well-being.
""")

# =========================
# DATASET OVERVIEW (GLOBAL)
# =========================
st.subheader("Dataset Overview")

col1, col2 = st.columns(2)
with col1:
    st.metric("Total Rows", df.shape[0])
with col2:
    st.metric("Total Columns", df.shape[1])

st.write("Missing Values per Column")
st.dataframe(df.isna().sum())

# =========================
# VISUALIZATION (INTERACTIVE)
# =========================
st.subheader("Work Life Balance Distribution")

fig, ax = plt.subplots()
sns.countplot(data=df_filtered, x="wlb", ax=ax)
ax.set_xlabel("Work Life Balance Score")
ax.set_ylabel("Employee Count")

st.pyplot(fig)

st.subheader("Correlation Matrix (Numerical Features)")
st.caption(
    "This heatmap shows the correlation between numerical variables. "
    "Values range from -1 (negative correlation) to +1 (positive correlation)."
)

# Ambil kolom numerik
numeric_df = df_filtered.select_dtypes(include=["int64", "float64"])

# Hitung korelasi
corr = numeric_df.corr()

# Mask untuk upper triangle
mask = np.triu(np.ones_like(corr, dtype=bool))

# Plot heatmap
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(
    corr,
    mask=mask,
    annot=True,
    fmt=".2f",
    cmap="RdBu_r",
    center=0,
    linewidths=0.5,
    annot_kws = {"size": 9},
    cbar_kws={"shrink": 0.8},
    vmax=1,
    vmin=-1,
    ax=ax
)

ax.set_title("Correlation Heatmap of Employee Survey Metrics", fontsize=14, pad=12)
plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)

st.pyplot(fig)

st.subheader("Key Insights")

st.markdown("""
- Job satisfaction shows a positive correlation with work-life balance, work environment, and sleep hours.  
- Higher stress levels and heavier workloads are associated with lower job satisfaction.  
- Employees with better work-life balance and supportive work environments tend to report higher satisfaction scores.  
- Sleep quality appears to play an important role in maintaining employee well-being and satisfaction.
""")

st.subheader("Conclusion")

st.write("""
The analysis reveals that employee job satisfaction is primarily influenced by
non-financial factors such as work-life balance, work environment, workload,
stress levels, and sleep quality.

Employees who experience high stress and excessive workload tend to report
significantly lower satisfaction, while those with balanced workloads,
supportive environments, and sufficient rest show higher job satisfaction.
""")

st.subheader("Recommendations")

st.markdown("""
- Strengthen policies that promote work-life balance, such as flexible working hours or remote work options.  
- Foster a positive and supportive work environment through better leadership communication and team culture.  
- Monitor and manage workload distribution to reduce employee stress and prevent burnout.  
- Implement wellness and stress management programs to support employee mental health.  
- Encourage healthy sleep habits as part of employee well-being initiatives.
""")



