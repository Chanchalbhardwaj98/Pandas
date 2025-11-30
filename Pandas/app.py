import pandas as pd

# read data from CSV file
# data = pd.read_csv("sales_data_sample.csv", encoding='latin1') 
# print(data)

# df = pd.read_excel("SampleSuperstore.xlsx")
# print(df)

datadf = pd.read_json('sample_Data.json')
print(datadf)