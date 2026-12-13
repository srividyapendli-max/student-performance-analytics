# Student Performance Analytics Dashboard 📊

A data analytics dashboard built using Python, Pandas, Plotly, and Streamlit to analyze student academic performance and attendance.

## Features

- Student-wise filtering
- Overall student performance metrics
- Subject-wise average marks analysis
- Student performance comparison
- Attendance analysis
- Performance category distribution
- Download filtered student reports as CSV
- CSV data validation and error handling

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## Project Structure

```text
student-performance-Analytics/
│
├── data/
│   └── students.csv
│
├── utils/
│
├── app.py
├── test_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd student-performance-Analytics
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the dashboard:

```bash
python -m streamlit run app.py
```

## Dataset

The project uses a CSV dataset containing student IDs, names, subject marks, and attendance percentages.

## Project Goal

To make student academic performance easier to understand through interactive data visualization and analytics.

## Author

Srividya Pendli

B.Tech – Computer Science and Engineering (Data Science)

## 📸 Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard.png)

### Student Performance Analysis
![Student Performance](screenshots/dashboard1.png)

### Student Records
![Student Records](screenshots/dashboard2.png)

### Subject Analysis
![Subject Analysis](screenshots/dashboard3.png)

### Performance Analysis
![Performance Analysis](screenshots/dashboard4.png)