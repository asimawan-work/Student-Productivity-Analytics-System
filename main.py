import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATA

data = pd.read_csv("student_data.csv")

print("\n===== STUDENT PRODUCTIVITY ANALYTICS =====\n")

# DISPLAY DATA

print("Student Productivity Dataset:\n")
print(data)

# BASIC ANALYSIS

average_study = data["StudyHours"].mean()
average_sleep = data["SleepHours"].mean()
average_screen = data["ScreenTime"].mean()

total_assignments = data["AssignmentsCompleted"].sum()

print("\n===== ANALYTICS REPORT =====\n")

print(f"Average Study Hours: {average_study:.2f}")
print(f"Average Sleep Hours: {average_sleep:.2f}")
print(f"Average Screen Time: {average_screen:.2f}")
print(f"Total Assignments Completed: {total_assignments}")

# MOST PRODUCTIVE DAY

most_productive = data.loc[
    data["AssignmentsCompleted"].idxmax()
]

print("\nMost Productive Day:")
print(most_productive["Day"])

# AI-STYLE INSIGHTS

print("\n===== AI INSIGHTS =====\n")

if average_sleep >= 7:
    print("✔ Students perform better with healthy sleep habits.")
else:
    print("✘ Low sleep may negatively affect productivity.")

if average_screen > 5:
    print("✘ High screen time detected. Consider reducing distractions.")
else:
    print("✔ Screen time is well managed.")

if average_study >= 5:
    print("✔ Study consistency is strong.")
else:
    print("✘ Study hours are below recommended levels.")

# VISUALIZATION

plt.figure(figsize=(10,5))

plt.plot(
    data["Day"],
    data["StudyHours"],
    marker='o',
    label="Study Hours"
)

plt.plot(
    data["Day"],
    data["SleepHours"],
    marker='o',
    label="Sleep Hours"
)

plt.title("Study Hours vs Sleep Hours")

plt.xlabel("Days")
plt.ylabel("Hours")

plt.legend()

plt.grid(True)

plt.show()

# BAR CHART

plt.figure(figsize=(10,5))

plt.bar(
    data["Day"],
    data["AssignmentsCompleted"]
)

plt.title("Assignments Completed Per Day")

plt.xlabel("Days")
plt.ylabel("Assignments")

plt.show()