import pandas as pd

#reading files

# dataframe = pd.read_csv("sales_data.csv" , encoding="latin1")
# dataframe = pd.read_excel("SampleSuperstore.xlsx")
dataframe = pd.read_json("sample_data.json")

# display n rows of dataframe both from first and last 

print("Show first 4 rows :")
print(dataframe.head(4))

print("\n")

print("Show last 4 rows :")
print(dataframe.tail(4))
