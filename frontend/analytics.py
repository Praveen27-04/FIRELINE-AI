import streamlit as st
import plotly.graph_objects as go


# FIRELINE COLOUR PALETTE
BG = "#07130C"
GREEN = "#42F58A"
CYAN = "#42D9FF"
YELLOW = "#FFD447"
ORANGE = "#FF963D"
RED = "#FF4D5A"
WHITE = "#F2FFF5"
MUTED = "#A5C6AE"


def style_chart(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=BG,
        plot_bgcolor="#0B1D12",
        font=dict(
            family="Arial",
            color=WHITE,
            size=13
        ),
        title_font=dict(
            color=GREEN,
            size=19
        ),
        height=height,
        margin=dict(l=35, r=25, t=55, b=45),
        xaxis=dict(
            title_font=dict(color=CYAN, size=13),
            tickfont=dict(color=WHITE),
            gridcolor="#254532",
            zerolinecolor="#41634B"
        ),
        yaxis=dict(
            title_font=dict(color=CYAN, size=13),
            tickfont=dict(color=WHITE),
            gridcolor="#254532",
            zerolinecolor="#41634B"
        ),
        legend=dict(
            font=dict(color=WHITE),
            bgcolor="rgba(0,0,0,0)"
        )
    )
    return fig


def render_analytics(risk, temperature, humidity, wind_speed):

    st.markdown("""
    <div style="
        padding:15px 20px;
        border-left:4px solid #42F58A;
        background:linear-gradient(90deg,#102B19,#09170E);
        border-radius:8px;
        margin-bottom:18px;
    ">
        <h2 style="
            color:#42F58A;
            font-size:23px;
            margin:0;
        ">📊 INTELLIGENCE & ANALYTICS</h2>
        <p style="
            color:#A5C6AE;
            margin:5px 0 0 0;
            font-size:12px;
        ">LIVE SYNTHETIC ENVIRONMENTAL RISK ANALYSIS</p>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns(2)

    # ================= RISK DISTRIBUTION =================

    with left:

        st.markdown("""
        <h4 style="color:#FF6B6B;">
            🚨 RISK DISTRIBUTION
        </h4>
        <p style="color:#A5C6AE;font-size:12px;">
            Distribution of predicted risk scores across forest cells
        </p>
        """, unsafe_allow_html=True)

        fig = go.Figure()

        fig.add_trace(go.Histogram(
            x=risk.flatten(),
            nbinsx=20,
            marker=dict(
                color=GREEN,
                line=dict(color="#B7FFD0", width=0.6)
            ),
            name="Risk Score",
            opacity=0.9,
            hovertemplate=(
                "Risk Range: %{x}<br>"
                "Forest Cells: %{y}<extra></extra>"
            )
        ))

        fig.update_layout(
            title="🔥 FOREST RISK PROFILE",
            xaxis_title="Fire Risk Score (%)",
            yaxis_title="Number of Forest Cells",
            bargap=0.08
        )

        style_chart(fig)

        st.plotly_chart(fig, width="stretch")

    # ================= ENVIRONMENTAL CONDITIONS =================

    with right:

        st.markdown("""
        <h4 style="color:#42D9FF;">
            🌦️ ENVIRONMENTAL CONDITIONS
        </h4>
        <p style="color:#A5C6AE;font-size:12px;">
            Current simulated weather parameter levels
        </p>
        """, unsafe_allow_html=True)

        labels = [
            "🌡️ Temperature",
            "💧 Humidity",
            "💨 Wind Speed"
        ]

        values = [
            temperature / 50 * 100,
            humidity,
            wind_speed / 60 * 100
        ]

        colors = [
            ORANGE,
            CYAN,
            GREEN
        ]

        fig = go.Figure(go.Bar(
            x=values,
            y=labels,
            orientation="h",
            marker=dict(
                color=colors,
                line=dict(color=WHITE, width=0.5)
            ),
            text=[f"{v:.1f}%" for v in values],
            textposition="outside",
            textfont=dict(color=WHITE, size=12),
            hovertemplate=(
                "%{y}<br>"
                "Normalized Level: %{x:.1f}%"
                "<extra></extra>"
            )
        ))

        fig.update_layout(
            title="🌍 WEATHER INTELLIGENCE",
            xaxis_title="Normalized Level (%)",
            xaxis_range=[0, 115],
            showlegend=False
        )

        style_chart(fig)

        st.plotly_chart(fig, width="stretch")

    # ================= RISK LEGEND =================

    st.markdown("""
    <div style="
        background:#0B1D12;
        border:1px solid #254532;
        border-radius:12px;
        padding:15px;
        margin-top:10px;
    ">
        <h4 style="color:#F2FFF5;margin-top:0;">
            🎯 RISK CLASSIFICATION
        </h4>
        <div style="display:flex;flex-wrap:wrap;gap:18px;">
            <span style="color:#42F58A;">🟢 LOW: 0–39%</span>
            <span style="color:#FFD447;">🟡 MODERATE: 40–59%</span>
            <span style="color:#FF963D;">🟠 HIGH: 60–79%</span>
            <span style="color:#FF4D5A;">🔴 CRITICAL: 80–100%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

