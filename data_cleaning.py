import pandas as pd

# Sample raw data
data = {
    "Name": ["Arun", "Priya", "Arun", "Ravi", "Meena"],
    "Age": [20, None, 20, 21, 22],
    "Marks": [85, 90, 85, None, 95]
}

df = pd.DataFrame(data)

# Save as Excel
df.to_excel("raw_data.xlsx", index=False)

print("Raw Data Created Successfully!")
print(df)




import pandas as pd

# Read the raw data
df = pd.read_excel("raw_data.xlsx")

print("Before Cleaning:")
print(df)

# Fill missing Age with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Marks with 0
df["Marks"] = df["Marks"].fillna(0)

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned data
df.to_excel("cleaned_data.xlsx", index=False)

print("\nAfter Cleaning:")
print(df)

print("\nCleaned data saved as cleaned_data.xlsx")




import pandas as pd
import matplotlib.pyplot as plt

# Read cleaned data
df = pd.read_excel("cleaned_data.xlsx")

# Report
print("----- REPORT -----")
print("Total Students :", len(df))
print("Average Marks :", df["Marks"].mean())
print("Highest Marks :", df["Marks"].max())
print("Lowest Marks :", df["Marks"].min())

# Create Bar Chart
plt.figure(figsize=(6,4))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()