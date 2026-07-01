# deleting columns
import pandas as pd

dataset = {
    "name":["Raman","Suraj","Sapna","Pawan","Nidhi"],
    "Age":[25,25,28,31,40],
    "Salary":[50000,55000,48000,65000,46000],
    "Performance_score":[90,80,88,76,94]
}

df = pd.DataFrame(dataset)
print("====== This is the dataframe ======")
print(df,"\n")

df.drop(columns=["Performance_score"] , inplace=True) # TRUE change the original data , FALSE gives copy of the data
print(df)