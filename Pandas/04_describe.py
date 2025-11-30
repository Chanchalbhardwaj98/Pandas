# describe method

# sample dataframe using dictionary
import pandas as pd 

data = {
    "Name": ["Ram", "Shyam", "Radha", "Meera", "sita", "krishna"],
    "Age": [10, 20, 30, 40, 50, 60 ],
    "City": ["Delhi", "Noida", "Bulandshahr", "Khurja", "Agra", "Mathura"],
    "Salary": [50000, 55000, 60000, 65000, 70000, 75000],
    "Performance_score": [1, 2, 3, 2 , 3, 1]
} 

df = pd.DataFrame(data)
print(df.describe())

