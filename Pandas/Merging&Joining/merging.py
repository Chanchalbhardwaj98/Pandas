# pd.merge(df1, df2, on="column_Name", how="type of join")

import pandas as pd
# customer dataframe

df_customer = pd.DataFrame({
    'CustomerID': [1,2,3],
    'Name': ['Ramesh', 'Suresh', 'Mahesh']
})

# order Dataframe

df_orders = pd.DataFrame({
    'CustomerID': [1,2,4],
    'OrderAmount':[250, 450, 350]
})

#merge

df_merged = pd.merge(df_customer, df_orders, on="CustomerID", how="inner")
print("inner join")
print(df_merged)

df_merged1 = pd.merge(df_customer, df_orders, on="CustomerID", how="left")
print("left merge")
print(df_merged1)

df_merged2 = pd.merge(df_customer, df_orders, on="CustomerID", how="outer")
print("outer join")
print(df_merged2)

df_merged3 = pd.merge(df_customer, df_orders, on="CustomerID", how="right")
print("right join")
print(df_merged3)

# cross join

"""
1df = m rows
2df = n rows
m*n rows
"""