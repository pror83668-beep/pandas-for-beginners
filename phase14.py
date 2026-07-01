# Merging and Joining Dataframes
import pandas as pd 

customer = pd.DataFrame({
    "C_ID":[1,2,3],
    "Names":["Rames","Suresh","Pankaj"]
    
})

orders = pd.DataFrame({
    "C_ID":[1,2,4],
    "Orders":[250,352,653]
})


# merging two data frames 

#inner join
print("====== Inner Join ======")
print(pd.merge(customer , orders , on="C_ID" , how="inner"))

#outer join
print("====== Outer Join ======")
print(pd.merge(customer , orders , on="C_ID" , how="outer"))

#left join 
print("====== Left Join ======")
print(pd.merge(customer , orders , on="C_ID" , how="left"))

#right join
print("====== Right Join ======")
print(pd.merge(customer , orders , on="C_ID" , how="right"))

print("====== cross Join ====== \n")
print(pd.merge(customer , orders , on="C_ID" , how="cross"))