import streamlit as st
from screener_core import screen
st.title('AI Resume Screener')
r=st.text_area('Resume','Python pandas numpy scikit-learn machine learning sql git streamlit')
j=st.text_area('Job description','Need python sql machine learning pandas data analysis aws docker')
if st.button('Screen'): st.json(screen(r,j))
