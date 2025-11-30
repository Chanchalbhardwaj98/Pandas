import pandas as pd

data = {
    "Name": ["Ram", "Shyam", "Radha", "Meera", "sita", "krishna", "Balram", "Sudama"],
    "Age": [10, 20, 30, 40, 50, 60, 65, 72],
    "City": ["Delhi", "Noida", "Bulandshahr", "Khurja", "Agra", "Mathura", "Vrindavan", "Gokul"],
    "Salary": [50000, 55000, 60000, 65000, 70000, 75000, 80000, 90000],
    "Performance_score": [1, 2, 3, 2 , 3, 1, 2, 3]
} 

df = pd.DataFrame(data)

# displaying dataframe
print("sample dataframe")
print(df)

print("Nmaes(Single column return series)")
name = df["Name"]
print(name)

# selecting multiple columns
subset = df[["Name", "Salary"]]
print("subset of dataframe")
print(subset)



# filtering rows based on condition
print("filtering rows based on single condition")

high_salary = df[df["Salary"]>60000]
print("Employees with salary greater than 60000")
print(high_salary)

filtered = df[(df['Age']>40) & (df['Salary']>60000)]
print('Employees with age > 30 and their salary > 60000')
print(filtered)

# using or condition
filtered_or = df[(df['Age']>40) | (df['Performance_score'] == 1)]
print('Employees with age > 30 or their salary > 60000')    
print(filtered_or)

# using isin() method to filter rows based on a list of values
cities = ["Delhi", "Agra", "Mathura"]   
filtered_cities = df[df["City"].isin(cities)]
print("Employees from specific cities (Delhi, Agra, Mathura)")
print(filtered_cities)

# using ~ operator to negate the condition
not_in_cities = df[~df["City"].isin(cities)]
print("Employees not from specific cities (Delhi, Agra, Mathura)")
print(not_in_cities)

# filtering using string methods
print("filtering using string methods")
starts_with_s = df[df["Name"].str.startswith("S")]
print("Employees whose names start with 'S'")
print(starts_with_s)
ends_with_a = df[df["Name"].str.endswith("a")]
print("Employees whose names end with 'a'")
print(ends_with_a)
contains_a = df[df["Name"].str.contains("a")]
print("Employees whose names contain 'a'")
print(contains_a)

# case insensitive filtering
case_insensitive = df[df["Name"].str.contains("a", case=False)]
print("Employees whose names contain 'a' (case insensitive)")   
print(case_insensitive)

# filtering using length of string
length_greater_than_4 = df[df["Name"].str.len() > 4]
print("Employees whose names have length greater than 4")
print(length_greater_than_4)

# filtering using regex
regex_filter = df[df["Name"].str.match(r'^[Rr].*a$')]
print("Employees whose names start with 'R' and end with 'a'")
print(regex_filter)

# filtering using na
print("filtering using na")
df_with_na = df.copy()
df_with_na.loc[2, "City"] = None  # introduce a NaN value   
print("DataFrame with NaN value")
print(df_with_na)
na_filter = df_with_na[df_with_na["City"].isna()]
print("Employees with NaN in City")
print(na_filter)
not_na_filter = df_with_na[df_with_na["City"].notna()]
print("Employees without NaN in City")
print(not_na_filter)
print("filtering using na")


