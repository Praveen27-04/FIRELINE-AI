
import streamlit as st


def render_controls():

    if "fireline_status" not in st.session_state:
        st.session_state.fireline_status = "Ready"

    with st.sidebar:

        st.markdown("## 🎛️ COMMAND CENTER")
        st.caption("ENVIRONMENTAL CONFIGURATION")

        temperature = st.slider(
            "🌡️ Temperature",
            10, 50, 32,
            format="%d °C"
        )

        humidity = st.slider(
            "💧 Humidity",
            0, 100, 45,
            format="%d%%"
        )

        wind_speed = st.slider(
            "🌬️ Wind Speed",
            0, 60, 15,
            format="%d km/h"
        )

        wind_direction = st.selectbox(
            "🧭 Wind Direction",
            [
                "North",
                "South",
                "East",
                "West",
                "North-East",
                "North-West",
                "South-East",
                "South-West"
            ]
        )

        st.divider()
        st.markdown("### SIMULATION")

        if st.button(
            "▶ START SIMULATION",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.fireline_status = "Running"

        if st.button(
            "Ⅱ PAUSE SIMULATION",
            use_container_width=True
        ):
            st.session_state.fireline_status = "Paused"

        if st.button(
            "↻ RESET SIMULATION",
            use_container_width=True
        ):
            st.session_state.fireline_status = "Ready"

        st.divider()

        st.caption(
            f"CURRENT STATUS: {st.session_state.fireline_status.upper()}"
        )

    return {
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction,
        "status": st.session_state.fireline_status
    }
