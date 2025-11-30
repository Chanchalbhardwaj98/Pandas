import pandas as pd

data = {
    "time": [1, 2, 3, 4, 5],
    "value": [10, None, 30, None, 50]
}

df = pd.DataFrame(data)
print("Before interpolation")
print(df)

df['value'] = df['value'].interpolate(method="linear")
print("After Interpolation")
print(df)



# work with - time series data
            # numeric data with trends
            # avoid dropping rows
# Adv- 
# it is structured data set
# estimated(realistic) value used to fill data

# Can't work with category based data
