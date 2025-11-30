# sorting data
# SORTING DATA 1 COLUMN sort_values()
# df.sort_values(by="column Name", True/False, inplace=True)

import pandas as pd
data = {
    "Name": ['Arun', 'Varun', 'Karun'],
    "Age": [28, 34, 21],
    "Salary": [40000, 50000, 60000]
}

df = pd.DataFrame(data)
df.sort_values(by="Age", ascending=False, inplace=True)
print("sorted age in descending order")
print(df)



