import pandas as pd

data = {
    "Employee": ["Ali", "Sara", "Ahmed"],
    "Tasks Completed": [5, 7, 4]
}

df = pd.DataFrame(data)

df.to_csv("report.csv", index=False)

print("Report generated successfully.")