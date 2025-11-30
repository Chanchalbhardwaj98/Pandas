# Interpolation means filling missing values (NaN) using existing data (nearby data) points

#linear- preserve data integrity   - replace ,missing values with arbitaries number.
# smooth trends- follow continuity
# avoid data loss
# types- linear, polynomial , time , .... and so on....

import pandas as pd

data = {
    "Name": ["Ram", None, "Radha", "Meera", "sita", "krishna", "Balram", "Sudama"],
    "Age": [10, None, 30, 40, 50, 60, 65, 72],
    "City": ["Delhi", None, "Bulandshahr", "Khurja", "Agra", "Mathura", "Vrindavan", "Gokul"],
    "Salary": [50000, None, 60000, 65000, 70000, 75000, 80000, 90000],
    "Performance_score": [1, None, 3, 2 , 3, 1, 2, 3]
} 

df = pd.Dataframe(data)
print(df)

df.interpolate(method = "linear", axis=0, inplace = True)