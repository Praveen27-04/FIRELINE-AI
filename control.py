
import streamlit as st


def render_controls():

    # ------------------------------------------
    # INITIALIZE SESSION STATE
    # ------------------------------------------

    defaults = {
        "fireline_status": "Ready",
        "temperature": 32,
        "humidity": 45,
        "wind_speed": 15,
        "wind_direction": "North"
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # ------------------------------------------
    # SIDEBAR DESIGN
    # ------------------------------------------

    with st.sidebar:

        st.markdown("""
        <div style="
            text-align:center;
            padding:15px 5px;
            border-bottom:1px solid #28563b;
            margin-bottom:18px;
        ">
            <div style="font-size:36px;">🔥</div>
            <div style="
                font-family:Orbitron,sans-serif;
                font-size:21px;
                font-weight:800;
                letter-spacing:3px;
                color:#6ee7a5;
            ">
                FIRELINE
            </div>
            <div style="
                font-size:10px;
                letter-spacing:2px;
                color:#91b59f;
            ">
                COMMAND CENTER
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 🎛️ COMMAND PANEL")

        st.markdown(
            '<p style="color:#6ee7a5;'
            'font-size:11px;letter-spacing:2px;">'
            'ENVIRONMENTAL CONFIGURATION</p>',
            unsafe_allow_html=True
        )

        # --------------------------------------
        # ENVIRONMENTAL INPUTS
        # --------------------------------------

        temperature = st.slider(
            "🌡️ Temperature",
            min_value=10,
            max_value=50,
            key="temperature",
            help="Synthetic environmental temperature in °C"
        )

        humidity = st.slider(
            "💧 Humidity",
            min_value=0,
            max_value=100,
            key="humidity",
            help="Synthetic relative humidity percentage"
        )

        wind_speed = st.slider(
            "🌬️ Wind Speed",
            min_value=0,
            max_value=60,
            key="wind_speed",
            help="Synthetic wind speed in km/h"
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
            ],
            key="wind_direction"
        )

        st.markdown("---")

        # --------------------------------------
        # SIMULATION CONTROLS
        # --------------------------------------

        st.markdown("### ⚡ SIMULATION")

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "▶ START",
                use_container_width=True
            ):
                st.session_state.fireline_status = "Running"

        with col2:
            if st.button(
                "⏸ PAUSE",
                use_container_width=True
            ):
                st.session_state.fireline_status = "Paused"

        if st.button(
            "↻ RESET",
            use_container_width=True
        ):
            st.session_state.fireline_status = "Ready"

        # --------------------------------------
        # STATUS DISPLAY
        # --------------------------------------

        status = st.session_state.fireline_status

        status_colors = {
            "Ready": "#6ee7a5",
            "Running": "#facc15",
            "Paused": "#fb923c"
        }

        color = status_colors.get(status, "#6ee7a5")

        st.markdown("---")

        st.markdown(
            f"""
            <div style="
                background:#0c2116;
                border:1px solid #28563b;
                border-radius:10px;
                padding:15px;
            ">
                <div style="
                    color:#91b59f;
                    font-size:10px;
                    letter-spacing:2px;
                ">
                    SYSTEM STATUS
                </div>
                <div style="
                    color:{color};
                    font-size:20px;
                    font-weight:700;
                    margin-top:8px;
                ">
                    ● {status.upper()}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("""
        <div style="
            text-align:center;
            margin-top:25px;
            color:#779382;
            font-size:10px;
            letter-spacing:1px;
        ">
            OOTY HACKS 2026<br>
            SIMULATION INTERFACE
        </div>
        """, unsafe_allow_html=True)

    # ------------------------------------------
    # RETURN ENVIRONMENTAL SETTINGS
    # ------------------------------------------

    return {
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction,
        "status": st.session_state.fireline_status
    }
