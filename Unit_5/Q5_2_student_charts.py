# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 5 | Question: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent
file = folder / "student_marks.csv"

# Create sample CSV if it does not exist
if not file.exists():
    data = {
        "Name": ["Animesh", "Akshay", "Mayank", "Aditya", "Manjeet",
                 "Rohan", "Rahul", "Aman", "Neha", "Priya",
                 "Riya", "Karan", "Arjun", "Vikas", "Ankit",
                 "Sneha", "Aashish", "Ranjeet", "Sahil", "Raj"],

        "Python": [95, 85, 70, 65, 35, 78, 88, 56, 92, 67,
                   45, 76, 89, 34, 60, 82, 73, 55, 90, 48],

        "DSA": [90, 80, 75, 60, 30, 72, 85, 50, 88, 65,
                40, 78, 84, 32, 62, 85, 70, 58, 92, 45],

        "Statistics": [92, 88, 72, 68, 38, 75, 90, 55, 95, 62,
                       48, 74, 86, 30, 65, 80, 75, 52, 88, 50],

        "English": [88, 82, 78, 62, 32, 70, 82, 58, 90, 68,
                    42, 72, 88, 35, 68, 84, 78, 50, 85, 42],

        "AI": [85, 90, 80, 70, 36, 80, 86, 60, 94, 64,
               50, 75, 90, 38, 70, 88, 72, 56, 91, 55]
    }

    df = pd.DataFrame(data)
    df.to_csv(file, index=False)

# Read student data
df = pd.read_csv(file)

subjects = ["Python", "DSA", "Statistics", "English", "AI"]
marks = df[subjects]

# Calculate average, total and percentage
averages = marks.mean()
df["Total"] = marks.sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Calculate grades
def grade(p):
    if p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("Student Performance Report:")
print(df.to_string(index=False))

print("\nSubject Averages:")
print(averages.round(2))

counts = df["Grade"].value_counts()

print("\nGrade Distribution:")
print(counts)

# Save student results
df.to_csv(folder / "student_results.csv", index=False)

plt.rcParams["figure.figsize"] = (9, 5.6)
colors = ["#117769", "#4369B0", "#79539F", "#AF621C", "#B63D52"]

# Save and display charts
def save(name):
    plt.tight_layout(pad=2)
    plt.savefig(folder / name, dpi=300)
    plt.show()
    plt.close()

# 1. Bar Chart
bars = plt.bar(subjects, averages, color=colors, width=0.65)

plt.bar_label(bars, fmt="%.2f", padding=4)
plt.title("Average Marks by Subject", size=16, weight="bold")
plt.xlabel("Subjects")
plt.ylabel("Average Marks out of 100")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.25)

plt.axhline(averages.mean(), color="#24364B",
            linestyle="--", label="Class Average")

plt.legend()
save("subject_averages.png")

# 2. Pie Chart
explode = [0] * len(counts)
explode[0] = 0.08

plt.pie(counts, colors=colors, autopct="%.1f%%",
        explode=explode, startangle=90,
        textprops={"color": "white"})

plt.title("Grade Distribution", size=16, weight="bold")
plt.legend(counts.index, title="Grade",
           loc="center left", bbox_to_anchor=(1, 0.5))

save("grade_distribution.png")

# 3. Histogram
plt.hist(df["Percentage"], bins=range(0, 101, 10),
         color=colors[1], edgecolor="white", label="Students")

plt.title("Overall Percentages", size=16, weight="bold")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.xticks(range(0, 101, 10))
plt.grid(axis="y", alpha=0.25)
plt.legend()

save("percentage_histogram.png")

print("\nStudent results and all three charts saved successfully.")