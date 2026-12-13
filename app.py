import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Student Performance Analytics Dashboard")
st.write("Analyze student marks and attendance easily.")

# Load student data safely
DATA_FILE = Path(__file__).parent / "data" / "students.csv"

if not DATA_FILE.exists():
    st.error("Error: students.csv file not found!")
    st.stop()

try:
    df = pd.read_csv(DATA_FILE)

except pd.errors.EmptyDataError:
    st.error("Error: The CSV file is empty!")
    st.stop()

except pd.errors.ParserError:
    st.error("Error: The CSV file format is invalid!")
    st.stop()

# Check required columns
required_columns = [
    "Student_ID", "Name", "Maths",
    "Python", "DBMS", "DS", "OS", "Attendance"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

if df.empty:
    st.error("Error: No student records found!")
    st.stop()

# Validate numeric data
subjects = ["Maths", "Python", "DBMS", "DS", "OS"]

numeric_columns = subjects + ["Attendance"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

if df[numeric_columns].isna().any().any():
    st.error("Some marks or attendance values are missing or invalid.")
    st.stop()

if ((df[numeric_columns] < 0) |
        (df[numeric_columns] > 100)).any().any():
    st.error("Marks and attendance must be between 0 and 100.")
    st.stop()

if df["Name"].isna().any():
    st.error("Some student names are missing.")
    st.stop()

# Calculate overall average
df["Average"] = df[subjects].mean(axis=1)

# Performance category
def performance_category(mark):

    if mark >= 85:
        return "Excellent"

    elif mark >= 70:
        return "Good"

    elif mark >= 50:
        return "Average"

    else:
        return "Needs Improvement"


df["Performance"] = df["Average"].apply(performance_category)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_students = st.sidebar.multiselect(
    "Select Students",
    options=df["Name"].tolist(),
    default=df["Name"].tolist()
)

filtered_df = df[df["Name"].isin(selected_students)]

# Dashboard overview
st.subheader("📌 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    average_marks = (
        round(filtered_df["Average"].mean(), 2)
        if not filtered_df.empty else 0
    )
    st.metric("Average Marks", average_marks)

with col3:
    top_performer = (
        filtered_df.loc[
            filtered_df["Average"].idxmax(), "Name"
        ]
        if not filtered_df.empty else "N/A"
    )
    st.metric("Top Performer", top_performer)

with col4:
    attendance = (
        f"{filtered_df['Attendance'].mean():.1f}%"
        if not filtered_df.empty else "0%"
    )
    st.metric("Average Attendance", attendance)

# Display records and charts
if filtered_df.empty:

    st.info("Please select at least one student to view analytics.")

else:

    # Student records
    st.subheader("👩‍🎓 Student Records")
    st.dataframe(filtered_df, width="stretch")

    # Subject-wise analysis
    st.subheader("📚 Subject-wise Average Marks")

    subject_average = filtered_df[subjects].mean().reset_index()
    subject_average.columns = ["Subject", "Average Marks"]

    fig1 = px.bar(
        subject_average,
        x="Subject",
        y="Average Marks",
        color="Subject",
        title="Average Marks by Subject"
    )

    st.plotly_chart(fig1, width="stretch")

    # Student performance comparison
    st.subheader("📈 Student Performance Comparison")

    fig2 = px.bar(
        filtered_df,
        x="Name",
        y="Average",
        color="Performance",
        title="Student-wise Average Marks"
    )

    st.plotly_chart(fig2, width="stretch")

    # Attendance analysis
    st.subheader("📅 Attendance Analysis")

    fig3 = px.scatter(
        filtered_df,
        x="Attendance",
        y="Average",
        hover_name="Name",
        title="Attendance vs Average Marks",
        labels={
            "Attendance": "Attendance (%)",
            "Average": "Average Marks"
        }
    )

    st.plotly_chart(fig3, width="stretch")

    # Performance distribution
    st.subheader("🏆 Performance Distribution")

    fig4 = px.pie(
        filtered_df,
        names="Performance",
        title="Student Performance Categories"
    )

    st.plotly_chart(fig4, width="stretch")

# Download report
st.subheader("📥 Download Student Report")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="student_performance_report.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")