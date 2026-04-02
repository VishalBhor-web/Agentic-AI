import streamlit as st
import pandas as pd
import requests
import plotly.express as px

url = "https://jsonplaceholder.typicode.com/posts"   #This is a fake api which gives us the data of posts in json format
response = requests.get(url)   #fetches data from server and stores the response in the variable response
print(response.status_code)
data=response.json()
df=pd.DataFrame(data)

# step2: data cleaning
df=df.rename(columns={"userId":"user_id"})
df=df.drop(columns=["id"])
df["post_length"]=df["body"].apply(len)
st.title("Simple Post Dashboard")
st.write("Shwoing data")
st.dataframe(df.head(20))


st.subheader("Filter by user")
user=st.selectbox("Select user",df["user_id"].unique())
user_df=df[df["user_id"]==user]
st.dataframe(user_df)














