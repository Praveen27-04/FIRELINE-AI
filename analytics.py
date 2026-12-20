
import streamlit as st
import plotly.graph_objects as go


def render_analytics(
    risk,
    temperature,
    humidity,
    wind_speed
):

    st.markdown("## 📊 INTELLIGENCE & ANALYTICS")

    st.markdown("### Risk Distribution")

    risk_chart = go.Figure()

    risk_chart.add_trace(
        go.Histogram(
            x=risk.flatten(),
            nbinsx=20,
            marker_color="#10b981",
            opacity=0.9
        )
    )

    risk_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1712",
        plot_bgcolor="#0b1712",
        height=320,
        margin=dict(l=15, r=15, t=20, b=20),
        xaxis_title="Risk Level (%)",
        yaxis_title="Forest Cells",
        showlegend=False
    )

    st.plotly_chart(
        risk_chart,
        use_container_width=True,
        config={"responsive": True}
    )

    st.divider()

    st.markdown("### Environmental Conditions")

    labels = [
        "Temperature",
        "Humidity",
        "Wind Speed"
    ]

    values = [
        temperature / 50 * 100,
        humidity,
        wind_speed / 60 * 100
    ]

    environment_chart = go.Figure(
        go.Bar(
            x=values,
            y=labels,
            orientation="h",
            marker=dict(
                color=[
                    "#f97316",
                    "#06b6d4",
                    "#a78bfa"
                ]
            )
        )
    )

    environment_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1712",
        plot_bgcolor="#0b1712",
        height=320,
        margin=dict(l=15, r=15, t=20, b=20),
        xaxis=dict(
            title="Normalized Level (%)",
            range=[0, 100]
        ),
        showlegend=False
    )

    st.plotly_chart(
        environment_chart,
        use_container_width=True,
        config={"responsive": True}
    )

    st.caption(
        "Analytics calculated from synthetic demonstration data."
    )
