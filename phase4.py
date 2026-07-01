# Using the DESCRIBE 
import pandas as pd

dataset = {
    "name":["Raman","Suraj","Sapna","Pawan","Nidhi"],
    "Age":[25,25,28,31,40],
    "Salary":[50000,55000,48000,65000,56000],
    "Performance_score":[90,80,88,96,74]
}

df = pd.DataFrame(dataset)
print("====== This is the dataframe ======")
print(df,"\n")

#using decribe
print("\n ====== DESCRIBE ======")
print(df.describe())

print(df.shape)