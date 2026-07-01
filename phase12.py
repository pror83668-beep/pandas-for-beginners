# Sorting and Aggregation 
import pandas as pd

data = {
    "Name":["Arun","Raman","Harsh","Zoya"],
    "Age":[21,35,46,28],
    "Salary":[25000,20000,30000,40000]
}

df = pd.DataFrame(data)
print(df,"\n")

# by single column 
df.sort_values(by="Age", ascending=True, inplace=True)
print(df)

# by multiple columns 
df.sort_values(by=["Age","Salary"], ascending=[False,False], inplace= True)
print("\n",df)