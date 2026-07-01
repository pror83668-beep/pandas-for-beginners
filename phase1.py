import pandas as pd

#creating dataframes 
data = {
    "Names":["Ram","Shyam","Suraj"],
    "Age":[10,20,30],
    "Places":["Mumbai","Chennai","Delhi"]
}

df = pd.DataFrame(data) # it also give index numbers automatically
print(df)

# saving these dataframes

# df.to_csv("my_data.csv", index=False ) # index = false will not give auto. index numbers 
# df.to_excel("my_data.xlsx", index=False )
df.to_json("my_data.json", index=False )