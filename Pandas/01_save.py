import pandas as pd

data = {
    "Name": ["Sachin", "Gauri", "Jatin"],
    "Age": [11, 12, 15],
    "City": ["Khurja", "Delhi", "Bsr"],
}

df = pd.DataFrame(data)

print(df)

# df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
df.to_json("output.json", index=False)
