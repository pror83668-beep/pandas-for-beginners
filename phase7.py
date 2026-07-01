'''
adding colums in data
'''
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

# easy way of inserting 
# adding new column Bonus which have 10% of salary

df["Bonus"] = df["Salary"] * 0.1

print(df)

# inserting a column at a particular index number ( professional way of doing that / recommended way )
# df.insert( index_no , " name of the column " , dataset you want to feed )

df.insert(0,"E_ID",[10,20,30,40,50])

print("\n",df)


# updating new value in a column

df.loc[1,"Salary"] = 56000

print("\n",df)