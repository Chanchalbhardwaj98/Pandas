# Handling Missing Data
# NaN (Not a number)
# none ( for object data types)
#  for identify which value is missing - there is a method for it 
# isnull()
# Ṭrue - NaN is missing
# False - value is present

import pandas as pd

data = {
    "Name": ["Ram", None, "Radha", "Meera", "sita", "krishna", "Balram", "Sudama"],
    "Age": [10, None, 30, 40, 50, 60, 65, 72],
    "City": ["Delhi", None, "Bulandshahr", "Khurja", "Agra", "Mathura", "Vrindavan", "Gokul"],
    "Salary": [50000, None, 60000, 65000, 70000, 75000, 80000, 90000],
    "Performance_score": [1, None, 3, 2 , 3, 1, 2, 3]
} 

df = pd.DataFrame(data)
print(df)

print(df.isnull().sum())
print(df)


# # removing missing data

# print(df.dropna(inplace=True))
# print(df)

# fill missing data using .fillna()
# fillna(value, inplace=True)
# print('deafault 0 for missing data')
# print(df.fillna(0, inplace=True))     # 0 fill deafault value
# print(df)

# fill calculated value 
print("calculated value")
df['Age'].fillna(df["Age"].mean(), inplace=True)
print(df)

