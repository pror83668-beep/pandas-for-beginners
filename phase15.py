# Concatination
import pandas as pd 
d1 = pd.DataFrame({
    "C_ID":[1,2,3],
    "Names":["Pawan","Gagan","Shivam"]
})
d2 = pd.DataFrame({
    "C_ID":[4,5],
    "Names":["Shivani","Navani"]
})

print(pd.concat([d1,d2], axis=0 , ignore_index=True))

print(" ")

print(pd.concat([d1,d2], axis=1 , ignore_index=True))