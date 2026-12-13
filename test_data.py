
import pandas as pd

# Read the CSV file
df = pd.read_csv("data/students.csv")

# Display student data
print("STUDENT DATA")
print(df)

# Count total students
print("\nTOTAL STUDENTS:", len(df))

# Calculate subject-wise averages
print("\nAVERAGE MARKS:")

subjects = ["Maths", "Python", "DBMS", "DS", "OS"]

print(df[subjects].mean())
