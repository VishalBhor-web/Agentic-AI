import requests
import pandas as pd
import matplotlib.pyplot as plt

url="https://jsonplaceholder.typicode.com/posts"

response=requests.get(url)
data=response.json()

df=pd.DataFrame(data)
df=df.rename(columns={"userId":"user_id"})
df=df.drop(columns=["id"])

post_counts=df.groupby("user_id").size()


df["post_length"]=df["body"].apply(len)
print(df.head())

post_counts.plot(kind="bar")
plt.title("Posts per user")
plt.xlabel("User id")
plt.ylabel("Number of posts")
plt.show()


df["post_length"].hist()
plt.title("post length distribution ")
plt.xlabel("Character")
plt.ylabel("Frequency")
plt.show()
