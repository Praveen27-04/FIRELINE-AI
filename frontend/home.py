
import os
import sys
import streamlit as st

# --------------------------------------------------
# PROJECT ROOT
# --------------------------------------------------

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from config import (
    GRID_SIZE,
    TOTAL_CELLS,
    PROJECT_VERSION
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

def render_home():

    # CUSTOM CSS
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;700;800&family=Inter:wght@400;600;700&display=swap');

    .stApp {
        background:
            radial-gradient(circle at 15% 15%, #183b27, transparent 38%),
            linear-gradient(135deg, #060e09, #101c13);
        color: #eaffed;
    }

    [data-testid="stSidebar"] {
        background: #08110b;
        border-right: 1px solid #294b32;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
    }

    .hero {
        background: linear-gradient(115deg, #07150c, #153b21);
        border: 1px solid #356b43;
        border-radius: 22px;
        padding: 55px 42px;
        box-shadow: 0 15px 55px #0008;
    }

    .eyebrow {
        color: #8ce99a;
        font-family: Inter, sans-serif;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 4px;
    }

    .brand {
        font-family: Orbitron, sans-serif;
        font-size: clamp(45px, 7vw, 78px);
        font-weight: 800;
        color: #f0fff2;
        margin-top: 18px;
        letter-spacing: 3px;
    }

    .brand span {
        color: #78e08f;
    }

    .subtitle {
        color: #b4cbb9;
        font-family: Inter, sans-serif;
        font-size: 16px;
        line-height: 1.8;
        max-width: 700px;
        margin-top: 16px;
    }

    .status {
        display: inline-block;
        margin-top: 25px;
        padding: 9px 15px;
        border: 1px solid #347849;
        border-radius: 30px;
        color: #91f5a6;
        font-size: 11px;
        letter-spacing: 2px;
    }

    .section {
        color: #83d995;
        font-family: Orbitron, sans-serif;
        font-size: 13px;
        letter-spacing: 2px;
        margin: 35px 0 17px;
    }

    .card {
        background: linear-gradient(145deg, #14271b, #0b1710);
        border: 1px solid #294d33;
        border-radius: 15px;
        padding: 23px;
        min-height: 120px;
        margin-bottom: 12px;
    }

    .card-label {
        color: #91a99a;
        font-size: 11px;
        letter-spacing: 1.5px;
        font-weight: 700;
    }

    .card-value {
        color: #eaffed;
        font-family: Orbitron, sans-serif;
        font-size: 25px;
        margin-top: 13px;
        font-weight: 700;
    }

    .module {
        min-height: 170px;
    }

    .module-icon {
        font-size: 28px;
    }

    .module-title {
        color: #eaffed;
        font-weight: 800;
        margin: 12px 0 8px;
    }

    .module-desc {
        color: #a5baaa;
        font-size: 13px;
        line-height: 1.7;
    }

    .footer {
        text-align: center;
        color: #71877a;
        border-top: 1px solid #294332;
        padding-top: 25px;
        margin-top: 35px;
        font-size: 11px;
        letter-spacing: 1px;
    }

    .stButton > button {
        background: linear-gradient(100deg, #65d77d, #a1ef83);
        color: #07140b;
        border: none;
        border-radius: 9px;
        min-height: 50px;
        font-weight: 800;
        letter-spacing: 1px;
    }

    .stButton > button:hover {
        border: 1px solid #d5ffdc;
        color: #07140b;
    }
    </style>
    """, unsafe_allow_html=True)

    # HERO SECTION
    st.html("""
    <div class="hero">
        <div class="eyebrow">
            AUTONOMOUS WILDFIRE INTELLIGENCE SYSTEM
        </div>

        <div class="brand">
            🔥 FIRE<span>LINE</span>
        </div>

        <div class="subtitle">
            Simulate wildfire scenarios. Analyze environmental risk.
            Explore simulated response strategies.
            One unified command platform.
        </div>

        <div class="status">
            ● SYSTEM ONLINE | SIMULATION MODE
        </div>
    </div>
    """)

    # SYSTEM OVERVIEW
    st.html("""
    <div class="section">
        01 / SYSTEM OVERVIEW
    </div>
    """)

    a, b = st.columns([2, 1])

    with a:
        st.html("""
        <div class="subtitle">
            <b style="color:#effff1;font-size:21px;">
                Intelligent wildfire simulation starts here.
            </b>
            <br><br>
            FIRELINE combines forest intelligence, fire-risk analysis,
            simulation and coordinated response agents in one platform.
        </div>
        """)

    with b:
        st.html("""
        <div class="card">
            <div class="card-label">PLATFORM STATUS</div>
            <div class="card-value" style="color:#8cf0a0;">
                READY
            </div>
            <div class="module-desc">
                Simulation interface initialized
            </div>
        </div>
        """)

    # COMMAND CENTER BUTTON
    if st.button(
        "🔥 OPEN COMMAND CENTER",
        use_container_width=True
    ):
        st.switch_page("frontend/dashboard.py")

    # FOREST GRID SPECIFICATIONS
    st.html("""
    <div class="section">
        02 / FOREST GRID SPECIFICATIONS
    </div>
    """)

    c1, c2, c3 = st.columns(3)

    metrics = [
        (c1, "FOREST GRID", f"{GRID_SIZE} × {GRID_SIZE}"),
        (c2, "TOTAL CELLS", f"{TOTAL_CELLS:,}"),
        (c3, "PROJECT VERSION", PROJECT_VERSION)
    ]

    for col, label, value in metrics:
        with col:
            st.html(f"""
            <div class="card">
                <div class="card-label">{label}</div>
                <div class="card-value">{value}</div>
            </div>
            """)

    # INTELLIGENCE MODULES
    st.html("""
    <div class="section">
        03 / INTELLIGENCE MODULES
    </div>
    """)

    modules = [
        (
            "🌲",
            "FOREST INTELLIGENCE",
            "Synthetic terrain and environmental monitoring."
        ),
        (
            "🧠",
            "RISK & FIRE SIMULATION",
            "Risk analysis and simulated wildfire propagation."
        ),
        (
            "🚒",
            "AGENT COORDINATION",
            "Firefighting unit coordination and resource allocation."
        )
    ]

    cols = st.columns(3)

    for col, (icon, title, desc) in zip(cols, modules):
        with col:
            st.html(f"""
            <div class="card module">
                <div class="module-icon">{icon}</div>
                <div class="module-title">{title}</div>
                <div class="module-desc">{desc}</div>
            </div>
            """)

    # FOOTER
    st.html("""
    <div class="footer">
        FIRELINE • OOTY HACKS 2026 • SIMULATION ENVIRONMENT
        <br><br>
        SYNTHETIC DEMONSTRATION |
        NOT FOR REAL-WORLD FIRE RESPONSE
    </div>
    """)

