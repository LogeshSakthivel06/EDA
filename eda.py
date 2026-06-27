import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("students.csv")

print("DATA PREVIEW:")
print(df.head())

print("\nDATA INFO:")
print(df.info())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())

sns.countplot(x="Gender", data=df)
plt.title("Gender Distribution")
plt.show()

df[["Math", "Science", "English"]].mean().plot(kind="bar")
plt.title("Average Marks in Subjects")
plt.ylabel("Marks")
plt.show()

plt.scatter(df["Hours_Studied"], df["Math"])
plt.title("Hours Studied vs Math Score")
plt.xlabel("Hours Studied")
plt.ylabel("Math Score")
plt.show()

plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()

plt.scatter(df["Attendance"], df["Math"])
plt.title("Attendance vs Math Score")
plt.xlabel("Attendance")
plt.ylabel("Math Score")
plt.show()

