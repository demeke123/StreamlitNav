import streamlit as st

#st.sidebar.title("Navigation")

st.sidebar.page_link(
    "Home.py",
    label="🏠 Home"
)

st.sidebar.page_link(
    "pages/Dashboard.py",
    label="📊 Dashboard"
)

st.sidebar.page_link(
    "pages/Report.py",
    label="📄 Report"
)