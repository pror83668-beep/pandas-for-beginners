#Grouping data
import pandas as pd

dataset = {
    "name":["Raman","Suraj","Sapna","Pawan","Nidhi"],
    "Age":[25,31,40,31,40],
    "Salary":[50000,55000,48000,65000,56000],
    "Performance_score":[90,80,88,96,74]
}

df = pd.DataFrame(dataset)
print("====== This is the dataframe ======")
print(df,"\n")

# grouing data by AGE
grouped = df.groupby("Age")["Salary"].sum()
print(grouped)

# grouping by multiple columns
grouped_new = df.groupby(["Age","name"])["Salary"].sum()
print("\n",grouped_new)