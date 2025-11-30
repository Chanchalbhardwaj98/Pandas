# info() method

import pandas as pd

data = {
    "Name": ["Sachin", "Gauri", "Jatin"],
    "Age": [11, 12, 15],
    "City": ["Khurja", "Delhi", "Bsr"],
}

df = pd.DataFrame(data)

# df = pd.read_json("sample_Data.json")
print("Displaying the info of dataset")
print(df.info())