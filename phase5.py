'''
1 - how to select a specific column
2 - how to apply conditions
3 - how to combine conditions

'''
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

#selecting single column  --- it gives series 
name = df["name"]
print(name)

# selecting multiple columns --- it gives a dataframe

multiple = df[["name","Salary"]]
print("\n",multiple)