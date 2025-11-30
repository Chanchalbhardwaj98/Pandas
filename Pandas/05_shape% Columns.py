# shape & columns attribute

import pandas as pd

data = {
    'Name': ['Amit', 'Riya', 'John', 'Meena'],
    'Age': [23, 25, 21, 24],
    'Marks': [85, 90, 88, 92]
}

df = pd.DataFrame(data)
print(df)

rows = df.shape[0]   # first element → number of rows
cols = df.shape[1]   # second element → number of columns

print("Rows:", rows)
print("Columns:", cols)

print(df.shape)


# columns 

print(df.columns)

print(df.columns.tolist())

# rename column name

df.columns = ['Student_Name', 'Student_Age', 'Student_Marks']
print(df.head())

# Accessing column name

marks = df['Student_Marks']
print(marks)

# Access column with Dot Notation

markss = df.Student_Marks
print(markss)

marksss = df[['Student_Marks']]
print(marksss)

# Baasic filtering in Pandas

filtered_df = df[df['Student_Marks'] > 85]
print(filtered_df)

# by multiple conditions
filtered_df = df[(df['Student_Marks'] > 85) & (df['Student_Age'] < 25)]
print(filtered_df)

filtered_df = df[(df['Student_Marks'] > 85) | (df['Student_Age'] == 25)]
print(filtered_df)


# filter = df.Student_Marks > 85
# print(filter)

# Filtering using isin()

filtered_df = df[df['Student_Name'].isin(['Amit', 'John'])]
print(filtered_df)

# Filtering using between

filtered_df = df[df['Student_Marks'].between(85, 90)]
print(filtered_df)

# Filtyering using Strings

filtered_df = df[df['Student_Name'].str.startswith('M')]
print(filtered_df)

# using NOT operator(~)- reverse function
filtered_df = df[~(df['Student_Marks'] > 85)]
print(filtered_df)
