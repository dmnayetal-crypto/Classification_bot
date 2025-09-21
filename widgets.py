import streamlit as st
import pandas as pd


data = {
    "Name":["Shahzeb","Ali","Sundus","Ayesh","Eman","Mahnoor"],
    "Age":[100,110,120,130,140,150],
    "City":["Karachi" ,"Lahore", "Multan", "Sargodha", "Islamabad", "Murree"]
}

df = pd.DataFrame(data)
df.to_csv("sample.csv")

st.write(df)


uploaded_file = st.file_uploader("Choose a CSV file",type="csv")

if uploaded_file is not None:
    df= pd.read_csv(uploaded_file)

    st.write(df)


    
st.title("Streamlit Text Input")

name = st.text_input("Enter your name: ")

if name:
    st.write(f"Hello, {name}. How are you?")

