# 1- how big is your dataset
# 2- how many rows and columns
# 3- what are the names of column 
# shapes and coloumns

import pandas as pd

data = {
    "Name": ["Ram", "Shyam", "Radha", "Meera", "sita", "krishna"],
    "Age": [10, 20, 30, 40, 50, 60 ],
    "City": ["Delhi", "Noida", "Bulandshahr", "Khurja", "Agra", "Mathura"],
    "Salary": [50000, 55000, 60000, 65000, 70000, 75000],
    "Performance_score": [1, 2, 3, 2 , 3, 1]
} 

df = pd.DataFrame(data)
# print(df.describe())

# displaying dataframe
# print(df)


# shape and column attributes 
# shape-   it returns a tuple (rows and columns) representing the dimensuins of your dataframe 
# tells us how many rows and columns in your dataframe
# column - it returns the name of columns



print("shape of dataframe:", df.shape)
print("column names:", df.columns)
# print("number of rows:", df.shape[0])
# print("number of columns:", df.shape[1])


# print("number of rows and columns:", df.shape)
# print("number of rows:", len(df))
# print("number of columns:", len(df.columns))
# print("number of columns:", df.columns.size)
# print("number of columns:", df.axes[1].size)
# print("number of rows:", df.axes[0].size)
# print("size of dataframe:", df.size)  # total number of elements (rows * columns)
# print("ndim of dataframe:", df.ndim)  # number of dimensions (2 for DataFrame)
# print("info of dataframe:", df.info())  # concise summary of the DataFrame  
# print("values of dataframe:", df.values)  # numpy array of the DataFrame values 
# print("values of dataframe:", df.to_numpy())  # numpy array of the DataFrame values
# print("transpose of dataframe:", df.T)  # transpose of the DataFrame
# print("axes of dataframe:", df.axes)  # list of row axis and column axis
# print("axes of dataframe:", df.axes[0])  # row axis
# print("axes of dataframe:", df.axes[1])  # column axis
# print("dtypes of dataframe:", df.dtypes)  # data types of each column
# print("memory usage of dataframe:", df.memory_usage())  # memory usage of each column
# print("memory usage of dataframe:", df.memory_usage(deep=True))  # memory usage of
# print("memory usage of dataframe:", df.memory_usage().sum())  # total memory usage
# print("memory usage of dataframe:", df.memory_usage(deep=True).sum())  # total memory usage

