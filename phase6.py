# filtering rows 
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

# single condition
print("\n ====== single conditions =======")
high_salary = df[df["Salary"] >= 50000]
print(high_salary)

# multiple conditions 

multiple = df[(df["Salary"]>50000) & (df["Age"]>30)]
print("\n ====== with multiple conditions ======")
print(multiple)

# OR condition 

condition = df[(df["Salary"]>50000) | (df["Performance_score"]>90)]
print("\n ====== the or condition ======")
print(condition)