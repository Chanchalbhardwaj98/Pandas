# update or modify existing data

import pandas as pd

df = pd.DataFrame({
    'Name': ['Ram', 'Sita', 'Krishna'],
    'City': ['Delhi', 'Agra', 'Mathura'],
    'Salary': [50000, 60000, 70000]
})

# Update salary of 'Sita' to 65000
df.loc[df['Name'] == 'Sita', 'Salary'] = 65000
print(df)

# updating entire column
df['Salary'] = df['Salary'] + 5000
print(df)

# updating multiple column
df.loc[df['Name'] == 'Ram', ['City', 'Salary']] = ['Noida', 55000]
print(df)

# updating rows by index
df.loc[1] = ['Sita', 'Vrindavan', 70000]
print(df)

# updating with conditions
df.loc[df['Salary'] > 60000, 'Salary'] = df['Salary'] * 1.1
print(df)

# replacing
# df['City'] = df['City'].replace('Noida', 'Delhi NCR')
df.replace({'Delhi': 'New Delhi', 'Agra': 'Taj City'}, inplace=True)

# update  to copy values from another dataframe
df_new = pd.DataFrame({
    'Salary': [52000, 72000, 78000]
})

df.update(df_new)
print(df)

# apply() or np.where
import numpy as np
df['Category'] = np.where(df['Salary'] > 60000, 'High', 'Low')
