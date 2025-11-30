# vertically - row wise
# horizontally - column wise
# pd.concat([df1, df2], axis=0, ignore=True)

# vertically

import pandas as pd

df_Region = pd.DataFrame({
    'CustomerID': [1,2],
    'Name': ['Gopal', 'Hari']
})

df_Region2 = pd.DataFrame({
    'CustomerID': [3,4],
    'Name': ['Ram', 'Shyam']
})

# concate vertically

df_concate = pd.concat([df_Region, df_Region2], axis=0, ignore_index=True)    # axis-0 (vertically)
print("vertically")
print(df_concate)

df_concate1 = pd.concat([df_Region, df_Region2], axis=1, ignore_index=True)    # axis-0 (horizontally)
print("horizontally")
print(df_concate1)
