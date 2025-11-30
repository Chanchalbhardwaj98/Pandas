# head() and tail()   are two methods in pandas that allow you to view a subset of rows from a DataFrame.
# head() method returns first n rows , where n is specified by the user (default is 5).
# tail() method returns last n rows , where n is also specified by the user (default is 5).

import pandas as pd
df = pd.read_json("sample_Data.json")
print('Display 10 rows of first')
print(df.head(10))

print('Display 10 rows of last')
print(df.tail(10))


# by default both head() and tail() display 5 rows if no argument is passed.
# print(df.head())
# print(df.tail())
