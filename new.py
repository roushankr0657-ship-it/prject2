import pandas as pd

print(pd.DataFrame())

'''li=["Kumar","Dear","Vibhu","Mayank"]
s1=pd.Series(li)
print(s1)'''

di={"name":["saim","Gagan","Monika","Pavan"],
    "user_id":[12,13,14,15]
    }
s1=pd.DataFrame(di,[1,2,3,4])
s1.to_csv("mydear.csv")
print(s1)

