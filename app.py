import streamlit as st
import pandas as pd

st.title("My First Online Dashboard")

data = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr'],
    'Revenue': [1000, 1500, 1700, 1200]
})

st.line_chart(data.set_index('Month'))
