
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

BACKGROUND = "#09150e"
PANEL = "#0c2116"

COLORS = {
    "Low": "#16a34a",
    "Moderate": "#eab308",
    "High": "#f97316",
    "Critical": "#dc2626"
}


def chart_layout(fig, height=350):

    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=PANEL,
        margin=dict(l=25, r=25, t=45, b=35),
        font=dict(
            family="Inter, sans-serif",
            color="#d1fae5"
        ),
        legend=dict(
            font=dict(color="#a7cbb4")
        )
    )

    return fig


def render_analytics(
    risk,
    temperature=32,
    humidity=45,
    wind_speed=15
):

    risk = np.asarray(risk)

    if risk.size == 0:
        st.warning("No risk data available.")
        return

    flat = risk.flatten()

    # Risk categories
    low = int(np.sum(flat < 40))
    moderate = int(np.sum((flat >= 40) & (flat < 60)))
    high = int(np.sum((flat >= 60) & (flat < 80)))
    critical = int(np.sum(flat >= 80))

    total = flat.size

    st.markdown("### 📊 INTELLIGENCE & ANALYTICS")

    st.caption(
        "SYNTHETIC RISK ANALYSIS | "
        "ENVIRONMENTAL CONDITIONS | FOREST GRID"
    )

    # --------------------------------------------------
    # RISK SUMMARY
    # --------------------------------------------------

    st.markdown("#### RISK CLASSIFICATION")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("LOW", f"{low:,}")
    c2.metric("MODERATE", f"{moderate:,}")
    c3.metric("HIGH", f"{high:,}")
    c4.metric("CRITICAL", f"{critical:,}")

    # --------------------------------------------------
    # RISK DISTRIBUTION
    # --------------------------------------------------

    st.markdown("#### RISK DISTRIBUTION")

    col1, col2 = st.columns(2)

    with col1:

        donut = go.Figure(
            go.Pie(
                labels=[
                    "Low",
                    "Moderate",
                    "High",
                    "Critical"
                ],
                values=[
                    low,
                    moderate,
                    high,
                    critical
                ],
                hole=0.65,
                marker=dict(
                    colors=[
                        COLORS["Low"],
                        COLORS["Moderate"],
                        COLORS["High"],
                        COLORS["Critical"]
                    ]
                ),
                textinfo="label+percent",
                hovertemplate=(
                    "%{label}<br>"
                    "Cells: %{value}<br>"
                    "%{percent}"
                    "<extra></extra>"
                )
            )
        )

        donut.add_annotation(
            text=f"{total:,}<br>CELLS",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(
                size=18,
                color="#e5fff0"
            )
        )

        chart_layout(donut)

        st.plotly_chart(
            donut,
            use_container_width=True
        )

    with col2:

        bar = go.Figure()

        labels = [
            "Low",
            "Moderate",
            "High",
            "Critical"
        ]

        values = [
            low,
            moderate,
            high,
            critical
        ]

        bar.add_trace(
            go.Bar(
                x=labels,
                y=values,
                marker_color=[
                    COLORS[name] for name in labels
                ],
                text=values,
                textposition="outside",
                hovertemplate=(
                    "%{x}<br>"
                    "Cells: %{y}"
                    "<extra></extra>"
                )
            )
        )

        bar.update_layout(
            showlegend=False,
            yaxis_title="NUMBER OF CELLS",
            xaxis_title="RISK CATEGORY"
        )

        chart_layout(bar)

        st.plotly_chart(
            bar,
            use_container_width=True
        )

    # --------------------------------------------------
    # ENVIRONMENTAL CONDITIONS
    # --------------------------------------------------

    st.markdown("#### ENVIRONMENTAL CONDITIONS")

    env = go.Figure()

    env.add_trace(
        go.Bar(
            x=[
                "Temperature",
                "Humidity",
                "Wind Speed"
            ],
            y=[
                temperature,
                humidity,
                wind_speed
            ],
            marker_color=[
                "#f97316",
                "#38bdf8",
                "#a78bfa"
            ],
            text=[
                f"{temperature} °C",
                f"{humidity}%",
                f"{wind_speed} km/h"
            ],
            textposition="outside",
            hovertemplate=(
                "%{x}<br>"
                "Value: %{y}"
                "<extra></extra>"
            )
        )
    )

    env.update_layout(
        showlegend=False,
        yaxis_title="INPUT VALUE",
        xaxis_title="ENVIRONMENTAL FACTOR"
    )

    chart_layout(env)

    st.plotly_chart(
        env,
        use_container_width=True
    )

    # --------------------------------------------------
    # RISK INSIGHTS
    # --------------------------------------------------

    st.markdown("#### SYSTEM INSIGHTS")

    average = float(np.mean(flat))
    maximum = float(np.max(flat))
    high_percentage = (
        (high + critical) / total
    ) * 100

    a, b, c = st.columns(3)

    a.metric(
        "AVERAGE RISK",
        f"{average:.1f}%"
    )

    b.metric(
        "MAXIMUM RISK",
        f"{maximum:.1f}%"
    )

    c.metric(
        "HIGH + CRITICAL",
        f"{high_percentage:.1f}%"
    )

    st.caption(
        "All statistics are calculated from the supplied "
        "risk array. They are not real-world fire predictions."
    )
s