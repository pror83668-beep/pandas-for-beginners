# filling the missing data
import pandas as pd

dataset = {
    "name":["Raman", "Suraj","Sapna","Pawan","Nidhi"],
    "Age":[25,None,28,31,None],
    "Salary":[50000,55000,48000,65000,46000],
    "Performance_score":[90,80,88,76,94]
}

df = pd.DataFrame(dataset)
print("====== This is the dataframe ======")
print(df,"\n")

# filling th emissing values with 0 or any other value 

df["Age"] = df["Age"].fillna(df["Age"].mean())

print("\n",df)