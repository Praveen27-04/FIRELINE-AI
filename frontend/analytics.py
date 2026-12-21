
import streamlit as st
import plotly.graph_objects as go
import numpy as np


def render_analytics(risk, temperature, humidity, wind_speed):
    st.markdown("## 📊 INTELLIGENCE & ANALYTICS")

    risk = np.asarray(risk, dtype=float)

    if risk.shape != (64, 64) or not np.isfinite(risk).all():
        st.error("Invalid risk data received from backend.")
        return

    left, right = st.columns(2)

    with left:
        st.markdown("#### Risk Distribution")

        fig = go.Figure(
            go.Histogram(
                x=risk.flatten(),
                nbinsx=20,
                marker_color="#10b981"
            )
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1712",
            plot_bgcolor="#0b1712",
            height=350,
            xaxis_title="Fire Risk (%)",
            yaxis_title="Forest Cells"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("#### Environmental Conditions")

        fig = go.Figure(
            go.Bar(
                x=[
                    temperature / 50 * 100,
                    humidity,
                    wind_speed / 60 * 100
                ],
                y=["Temperature", "Humidity", "Wind"],
                orientation="h",
                marker_color=["#f97316", "#06b6d4", "#a78bfa"]
            )
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1712",
            plot_bgcolor="#0b1712",
            height=350,
            xaxis_title="Normalized Level (%)",
            xaxis_range=[0, 100]
        )

        st.plotly_chart(fig, use_container_width=True)
