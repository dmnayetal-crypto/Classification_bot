import streamlit as st
import pandas as pd
import numpy as np

# title of the application
st.title("hello this is my 1st try dude")

st.title("i love you talha")

## display a simple text
st.write("where are you my shahzady")

## desplay the dataframe
st.write("here is the dataframe")

## create a simple dataframe

df = pd.DataFrame({
    'first column' : [1,2,3,4,5],
    'second colum' : [10,20,30,40,50]
})

st.write("here is the dataframe")
st.dataframe(df)