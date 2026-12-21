
import streamlit as st

from backend.weather_manager import get_weather_data, reset_weather


DIRECTION_LABELS = {
    "N": "North",
    "NE": "North-East",
    "E": "East",
    "SE": "South-East",
    "S": "South",
    "SW": "South-West",
    "W": "West",
    "NW": "North-West",
}


def clear_mission_results():
    """Clear the completed PS1 mission from the current session."""

    keys = (
        "ps1_results",
        "ps1_events",
        "ps1_allocations",
        "ps1_comparison",
        "ps1_environment",
    )

    for key in keys:
        st.session_state.pop(key, None)

    st.session_state["fireline_status"] = "Ready"


def reset_interface():
    """Reset weather controls and clear mission results."""

    weather = reset_weather()

    st.session_state["temperature"] = int(weather["temperature"])
    st.session_state["humidity"] = int(weather["humidity"])
    st.session_state["wind_speed"] = int(weather["wind_speed"])

    st.session_state["wind_direction"] = DIRECTION_LABELS[
        weather["wind_direction"]
    ]

    clear_mission_results()


def render_controls():
    """Render environmental controls and PS1 mission actions."""

    if "fireline_status" not in st.session_state:
        st.session_state["fireline_status"] = "Ready"

    if "temperature" not in st.session_state:
        weather = get_weather_data()

        st.session_state["temperature"] = int(weather["temperature"])
        st.session_state["humidity"] = int(weather["humidity"])
        st.session_state["wind_speed"] = int(weather["wind_speed"])

        st.session_state["wind_direction"] = DIRECTION_LABELS[
            weather["wind_direction"]
        ]

    with st.sidebar:

        st.markdown("## 🎛️ COMMAND CENTER")
        st.caption("ENVIRONMENTAL CONFIGURATION")

        temperature = st.slider(
            "🌡️ Temperature",
            min_value=10,
            max_value=50,
            format="%d °C",
            key="temperature",
        )

        humidity = st.slider(
            "💧 Humidity",
            min_value=0,
            max_value=100,
            format="%d%%",
            key="humidity",
        )

        wind_speed = st.slider(
            "🌬️ Wind Speed",
            min_value=0,
            max_value=60,
            format="%d km/h",
            key="wind_speed",
        )

        wind_direction = st.selectbox(
            "🧭 Wind Direction",
            [
                "North",
                "North-East",
                "East",
                "South-East",
                "South",
                "South-West",
                "West",
                "North-West",
            ],
            key="wind_direction",
        )

        st.divider()

        st.markdown("### SIMULATION CONTROLS")

        if st.button(
            "▶ RUN PS1 MISSION",
            use_container_width=True,
            type="primary",
            key="sidebar_run_ps1",
        ):
            st.session_state["ps1_run_requested"] = True

        if st.button(
            "↻ CLEAR MISSION RESULTS",
            use_container_width=True,
            key="sidebar_clear_ps1",
        ):
            clear_mission_results()

        st.button(
            "⟲ RESET ENVIRONMENT",
            use_container_width=True,
            key="sidebar_reset_environment",
            on_click=reset_interface,
        )

        st.caption(
            f"MISSION STATUS: "
            f"{st.session_state['fireline_status'].upper()}"
        )

        # Custom dark-green sidebar information box
        st.markdown("""
        <div class="sidebar-note">
            <strong>MISSION GUIDE</strong>
            <p>▶ Run PS1 Mission executes the 15-step educational simulation.</p>
            <p>↻ Clear Mission Results removes the displayed run.</p>
            <p>⟲ Reset Environment restores the default weather settings.</p>
        </div>
        """, unsafe_allow_html=True)

    return {
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction,
        "status": st.session_state["fireline_status"],
    }
