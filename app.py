import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:\\Users\\Ashokmep\\Desktop\\Student.csv")

print(df)

# Average marks
average_marks = df[["Math", "Science", "English"]].mean()

print(average_marks)

# Bar chart
average_marks.plot(
    kind="bar",
    color=["red", "blue", "green"]
)

# Add labels
for i, value in enumerate(average_marks):
    plt.text(i, value, str(round(value, 1)), ha='center')

plt.title("Subject Performance Analysis")

plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.show()