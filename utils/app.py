
import streamlit as st

from config import (
    PROJECT_NAME,
    PROJECT_VERSION,
    PROJECT_DESCRIPTION,
    GRID_SIZE,
    TOTAL_CELLS,
)

st.set_page_config(
    page_title=f"{PROJECT_NAME} | Main Application",
    page_icon="🔥",
    layout="wide",
)


def home():

    st.title("🔥 FIRELINE")
    st.caption(PROJECT_DESCRIPTION)

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("SYSTEM STATUS", "ONLINE")
    col2.metric("FOREST GRID", f"{GRID_SIZE} × {GRID_SIZE}")
    col3.metric("TOTAL CELLS", f"{TOTAL_CELLS:,}")

    st.subheader("APPLICATION MODULES")

    st.success("FIRELINE main application initialized.")

    st.info(
        "Open COMMAND CENTER from the navigation menu "
        "to access the wildfire monitoring dashboard."
    )

    with st.expander("PROJECT INFORMATION"):
        st.write("Project:", PROJECT_NAME)
        st.write("Version:", PROJECT_VERSION)
        st.write("Grid:", f"{GRID_SIZE} × {GRID_SIZE}")
        st.write("Total cells:", TOTAL_CELLS)

    st.caption(
        "FIRELINE | Ooty Hacks 2026 | Simulation Environment"
    )


home_page = st.Page(
    home,
    title="Home",
    icon="🏠",
    default=True,
)

dashboard_page = st.Page(
    "frontend/dashboard.py",
    title="Command Center",
    icon="🔥",
)

navigation = st.navigation({
    "MAIN": [home_page],
    "MONITORING": [dashboard_page],
})

navigation.run()
