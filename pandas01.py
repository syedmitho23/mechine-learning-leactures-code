import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara"],
    "Age": [20, 22, 17],
    "City": ["Lahore", "Karachi", "Islamabad"]
}

df = pd.DataFrame(data)

#print(df)
#print("")
#print(df[df["Age"] > 20])

#df["Status"] = "young"

df.loc[df["Age"] > 18, "Status"] = "adults"
df.loc[df["Age"] < 18, "Status"] = "child"
df.to_csv("output.csv", index=False)

print(df)