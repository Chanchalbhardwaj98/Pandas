import pandas as pd

data = {
    "Name": ["Ram", "Shyam", "Radha", "Meera", "sita", "krishna", "Balram", "Sudama"],
    "Age": [10, 20, 30, 40, 50, 60, 65, 72],
    "City": ["Delhi", "Noida", "Bulandshahr", "Khurja", "Agra", "Mathura", "Vrindavan", "Gokul"],
    "Salary": [50000, 55000, 60000, 65000, 70000, 75000, 80000, 90000],
    "Performance_score": [1, 2, 3, 2 , 3, 1, 2, 3]
} 

df = pd.DataFrame(data)

df["Bonus"] = df['Salary']*0.1
print(df)

# using insert() method add new column at specific position/index in the dataframe

df.insert(0, "Employee_ID", [10,20,30,40,50,60,70,80])
print(df)

df = df.assign(Bonus=df['Salary'] * 0.1)
print(df)


# updating value using .loc[]

df.loc[0, "Salary"] = 58000
print(df)

df['Salary'] = df['Salary'] * 1.05
print(df)

# removing 

# df.drop(columns = ["columName"], implace = True)

print("Modified data")
# df.drop(columns=["Performance_score"], inplace=True)
# print(df)

df.drop(columns=["Performance_score", "Age"], inplace=True)
print(df)

# inplace = True - edit the existing data
# inplace = False- return a new modified dataframe
