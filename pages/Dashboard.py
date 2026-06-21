import streamlit as st
from Nav import *
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
st.title("Welcome to the Dashboard Page!")
st.write("This is the dashboard page of our Streamlit application. Here you can find various metrics and visualizations related to the app's data. Use the navigation menu to explore different sections of the app.")