"""FIRELINE-AI Streamlit application entry point."""

import streamlit as st

from frontend.home import render_home

st.set_page_config(
    page_title="FIRELINE | THE WIND SHIFT",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

pages = [
    st.Page(render_home, title="Home", icon="🔥", default=True),
    st.Page("frontend/dashboard.py", title="Command Center", icon="🚒"),
]

st.navigation(pages).run()
