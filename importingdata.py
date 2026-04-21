import pandas as pd

stu_data = pd.read_csv("students_messy_data.csv")

print(stu_data)
# fill data  bymean() ,by median() ,by mode() ,by forward fill() ,by backward fill()
stu_data['age'].fillna(stu_data['age'].mean(), inplace=True)






# print("*** Original Data ***")
# print(stu_data)

# print("*** Manipulated Data ***")
# print(stu_data.drop( 4,axis=0))  # drop row with index 4
# print(stu_data.drop("remarks", axis=1))  # drop column "remarks"

# print(stu_data['fee_paid'].max())

# print(stu_data['fee_paid'].min())    
# print(stu_data.dropna(subset=["remarks" , 'age' , 'fee_paid']))


# print(stu_data)
# print(stu_data['remarks'].isna().sum())


# print("")
# print(stu_data['remarks'].dropna())

# print(stu_data.dropna())

# print(stu_data['age'].isna().sum())  




# columns renaming
#stu_data.rename(columns={"fee_paid": "fees"}, inplace=True)
# stu_data.to_csv("students_updated.csv", index=False)
# print(stu_data.iloc[11, stu_data.columns.get_loc("attendance")])
# print(stu_data)


# data show top and bottom
#print(stu_data.head(3))
#print(stu_data.tail(3))


#data types and shape
#print(stu_data.shape)

#data types and information 
#print(stu_data.info())