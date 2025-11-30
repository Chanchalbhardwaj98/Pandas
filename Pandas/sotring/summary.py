# df["Column Name"].mean()
# df["Column Name"].sum()
# df["Column Name"].min()
# df["Column Name"].max()

import pandas as pd
data = {
    "Name": ['Arun', 'Varun', 'Karun',"Narun", "Marun"],
    "Age": [28, 34, 21, 34, 28],
    "Salary": [54000, 60000, 55000, 65000, 48000]
}

df = pd.DataFrame(data)
avg_salary = df["Salary"].mean()
print(avg_salary)