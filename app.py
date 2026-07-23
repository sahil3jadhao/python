import streamlit as st
import pandas as pd
import numpy as np
st.write(" My first streamlit app")
st.write("Hello, Paras!")
st.text("lets start")
name = st.text_input("Enter your name:")
if st.button("Greet"):
    st. success(f"Hello, {name}!")