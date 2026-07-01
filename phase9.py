# Finding and handling the missing values 

import pandas as pd

dataset = {
    "name":["Raman",None, "Suraj","Sapna","Pawan","Nidhi"],
    "Age":[25,None,25,28,31,40],
    "Salary":[50000,None,55000,48000,65000,46000],
    "Performance_score":[90,None,80,88,76,94]
}

df = pd.DataFrame(dataset)
print("====== This is the dataframe ======")
print(df,"\n")

print(df.isnull()) # shows true where values are null 
print(df.isnull().sum())

# Droping all the the rows where there is null values

df.dropna(axis=0, inplace=True) # 0= rows , 1= columns
print(df,"\n")