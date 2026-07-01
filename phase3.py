import pandas as pd
# how to see all info of our dataset 

ds = pd.read_json("sample_Data.json")

print("====== Showing the info of the dataset ======")
print(ds.info())