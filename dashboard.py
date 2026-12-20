
import streamlit as st

from controls import render_controls
from map_view import render_forest_map
from analytics import render_analytics


# PAGE CONFIGURATION
st.set_page_config(
    page_title="FIRELINE | Command Center",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="auto"
)


# CUSTOM CSS
st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Inter:wght@400;500;600;700&display=swap'
);

.stApp {
    background:
        radial-gradient(
            ellipse at top left,
            #123b2a,
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #06100c,
            #091a13,
            #07110d
        );

    color: #e5f5eb;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0b2118,
        #06100c
    );
    border-right: 1px solid #1b5038;
}

h1 {
    font-family: 'Orbitron', sans-serif !important;
    color: #e6fff0 !important;
    letter-spacing: 2px;
}

h2, h3 {
    color: #e6fff0 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #102b1e,
        #0a1912
    );
    border: 1px solid #205d3d;
    border-radius: 14px;
    padding: 15px;
    box-shadow: 0 0 18px rgba(16,185,129,0.08);
}

.stButton > button {
    border: 1px solid #248653;
    border-radius: 9px;
    background: linear-gradient(
        100deg,
        #14532d,
        #166534
    );
    color: white;
    font-weight: 600;
    min-height: 44px;
}

.stButton > button:hover {
    border-color: #6ee7b7;
    color: white;
}

.section-label {
    color: #6ee7b7;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 12px;
}

.hero-panel {
    background: linear-gradient(
        110deg,
        #062d1d,
        #0c1c14
    );
    border: 1px solid #236443;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 20px;
}

.footer {
    color: #668675;
    text-align: center;
    font-size: 11px;
    padding: 20px;
}

/* MOBILE RESPONSIVENESS */

@media (max-width: 768px) {

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 0.7rem 2rem 0.7rem;
    }

    [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap;
        gap: 0.5rem;
    }

    [data-testid="stHorizontalBlock"] > div {
        flex: 1 1 100% !important;
        min-width: 100% !important;
    }

    [data-testid="stMetric"] {
        padding: 12px;
    }

    [data-testid="stMetricValue"] {
        font-size: 22px;
    }

    .hero-panel {
        padding: 16px;
    }

    h1 {
        font-size: 25px !important;
    }

    h2 {
        font-size: 21px !important;
    }

    .section-label {
        font-size: 10px;
    }
}

@media (max-width: 480px) {

    [data-testid="stMainBlockContainer"] {
        padding-left: 0.5rem;
        padding-right: 0.5rem;
    }

    h1 {
        font-size: 22px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 19px;
    }
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="hero-panel">',
    unsafe_allow_html=True
)

st.caption("● FIRELINE COMMAND CENTER")

st.title("🔥 FIRELINE")

st.markdown(
    "**AUTONOMOUS WILDFIRE SIMULATION**"
)

st.caption(
    "CONTAINMENT INTELLIGENCE | OOTY HACKS 2026"
)

st.markdown("</div>", unsafe_allow_html=True)


# CONTROLS
settings = render_controls()

temperature = settings["temperature"]
humidity = settings["humidity"]
wind_speed = settings["wind_speed"]
wind_direction = settings["wind_direction"]
status = settings["status"]


# SYSTEM STATUS
st.markdown("### SYSTEM STATUS")

if status == "Running":
    st.info(
        "Interface state: Running. "
        "Actual simulation engine is not connected yet."
    )

elif status == "Paused":
    st.warning(
        "Interface state: Paused. "
        "Actual simulation engine is not connected yet."
    )

else:
    st.success(
        "Interface ready. Waiting for simulation integration."
    )


# FOREST MAP
st.markdown(
    '<div class="section-label">'
    '01 / FOREST INTELLIGENCE'
    '</div>',
    unsafe_allow_html=True
)

risk = render_forest_map(
    temperature,
    humidity,
    wind_speed
)


# SYSTEM OVERVIEW
st.markdown(
    '<div class="section-label">'
    '02 / SYSTEM OVERVIEW'
    '</div>',
    unsafe_allow_html=True
)

m1, m2 = st.columns(2)
m3, m4 = st.columns(2)

m1.metric("FOREST GRID", "64 × 64")
m2.metric("TOTAL CELLS", "4,096")

m3.metric(
    "AVERAGE RISK",
    f"{risk.mean():.1f}%"
)

m4.metric(
    "HIGH-RISK CELLS",
    f"{(risk >= 70).sum():,}"
)


# ENVIRONMENT
st.divider()

st.markdown(
    '<div class="section-label">'
    '03 / ENVIRONMENTAL MONITORING'
    '</div>',
    unsafe_allow_html=True
)

e1, e2 = st.columns(2)
e3, e4 = st.columns(2)

e1.metric("TEMPERATURE", f"{temperature} °C")
e2.metric("HUMIDITY", f"{humidity}%")

e3.metric("WIND SPEED", f"{wind_speed} km/h")
e4.metric("WIND DIRECTION", wind_direction)


# ANALYTICS
st.divider()

st.markdown(
    '<div class="section-label">'
    '04 / INTELLIGENCE ANALYTICS'
    '</div>',
    unsafe_allow_html=True
)

render_analytics(
    risk,
    temperature,
    humidity,
    wind_speed
)


# FOOTER
st.divider()

st.markdown(
    """
    <div class="footer">
        FIRELINE • OOTY HACKS 2026<br>
        SYNTHETIC DEMONSTRATION<br>
        NOT FOR REAL-WORLD FIRE RESPONSE
    </div>
    """,
    unsafe_allow_html=True
)
