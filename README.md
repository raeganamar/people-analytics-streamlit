# 📊 People Analytics – Employee Survey Analysis (Streamlit App)

This project is an **interactive People Analytics dashboard** built using **Streamlit** to analyze employee survey data.  
The goal of this analysis is to understand **key factors that influence employee job satisfaction and work-life balance**, and to translate insights into actionable HR recommendations.

---

## 🚀 Live Demo
🔗 **Streamlit App:**  
(👉 https://people-analytics-app-fhm9lgc2axzvhwxmb4d45v.streamlit.app/ )

---

## 📌 Project Overview
Human Resources teams often rely on employee survey data to improve retention, productivity, and employee well-being.  
In this project, we explore employee survey data to answer questions such as:

- What factors are most correlated with job satisfaction?
- How does work-life balance differ across departments?
- Which numerical features show strong relationships with employee satisfaction?

This project focuses on **exploratory data analysis (EDA)** and **interactive visualization**, not predictive modeling.

---

## 📂 Dataset
The dataset contains anonymized employee survey data, including:

- Demographics (age, department, experience)
- Work-related factors (workload, stress, work environment)
- Lifestyle indicators (sleep hours, physical activity)
- Satisfaction metrics (work-life balance, job satisfaction)

📄 File used:  
`assignment_employee_survey.csv`

---

## 🧩 Features & Components
This Streamlit app includes **multiple basic and interactive components**, such as:

### ✅ Basic Components
- Titles & headers
- Images (profile section)
- Data tables
- Metrics (total rows, total columns)
- Text descriptions

### 🔁 Interactive Components
- Department filter (Selectbox)
- Dynamic dataframe updates
- Charts that update based on selected department

---

## 📊 Visualizations
The dashboard includes:

1. **Employee Survey Table**  
   Displays raw survey data with department-based filtering.

2. **Work-Life Balance Distribution**  
   Bar chart showing the distribution of work-life balance scores.

3. **Correlation Matrix (Numerical Features)**  
   Heatmap showing correlations between numerical variables  
   (values range from **-1 to +1**).

---

## 🔍 Key Insights
Based on the analysis:

- Job satisfaction tends to **increase** with:
  - Better work-life balance
  - Supportive work environment
  - Adequate sleep hours
- Job satisfaction tends to **decrease** with:
  - Higher stress levels
  - Higher workload
- Several numerical variables show moderate to strong correlations, highlighting areas HR teams should prioritize.

---

## 💡 Recommendations
Based on the insights, the following actions are recommended:

- Promote work-life balance through flexible working policies
- Improve workplace environment and team support
- Monitor employee workload to prevent burnout
- Encourage wellness initiatives focused on stress management and rest

---

## 🛠️ Tech Stack
- **Python**
- **Streamlit**
- **Pandas**
- **Seaborn**
- **Matplotlib**

---

## ▶️ How to Run Locally
1. Clone this repository
```bash
git clone https://github.com/your-username/your-repo-name.git
