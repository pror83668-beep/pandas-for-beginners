# INTERPLOATION
import pandas as pd

dataset = {
    "name":["Raman", "Suraj","Sapna","Pawan","Nidhi"],
    "Age":[10,None,30,None,50],
    "Salary":[50000,55000,48000,65000,46000],
    "Performance_score":[90,80,88,76,94]
}

df = pd.DataFrame(dataset)
print("====== BEFORE INTERPOLATION ======")
print(df,"\n")

df["Age"] = df["Age"].interpolate(method="linear")

print("\n ====== AFTER INTERPOLATION ======")
print(df)