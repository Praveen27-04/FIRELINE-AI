import streamlit as st

from config import PROJECT_NAME, PROJECT_VERSION
from frontend.home import render_home

st.set_page_config(
    page_title=f"{PROJECT_NAME} | FIRELINE",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

home_page = st.Page(
    render_home,
    title="Home",
    icon="🏠",
    default=True,
)

dashboard_page = st.Page(
    "frontend/dashboard.py",
    title="Command Center",
    icon="🔥",
)

navigation = st.navigation([home_page, dashboard_page])
navigation.run()
