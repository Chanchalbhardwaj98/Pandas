import pandas as pd

data = {
    "Name": ['Arun', 'Varun', 'Karun',"Narun", "Marun"],
    "Age": [28, 34, 21, 34, 28],
    "Salary": [54000, 60000, 55000, 65000, 48000]
}

df = pd.DataFrame(data)
grouped = df.groupby(["Age","Name"]).sum()
print(grouped)


# common aggregation functions
# 1.sum()
# 2. mean()
# 3. count()
# 4. min()
# 5. max()
# 6. std()