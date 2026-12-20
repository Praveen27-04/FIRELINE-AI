
import streamlit as st
import numpy as np
import plotly.graph_objects as go


def generate_forest(temperature=32, humidity=45, wind_speed=15):

    rng = np.random.default_rng(42)

    size = 64
    y, x = np.mgrid[0:size, 0:size]

    terrain = (
        8 * np.sin(x / 8)
        + 6 * np.cos(y / 10)
        + 3 * np.sin((x + y) / 7)
        + rng.normal(0, 1.2, (size, size))
    )

    vegetation = rng.uniform(25, 95, (size, size))
    moisture = rng.uniform(15, 85, (size, size))

    risk = (
        temperature * 0.9
        + (100 - humidity) * 0.35
        + wind_speed * 0.45
        + vegetation * 0.15
        - moisture * 0.12
    )

    hotspot1 = np.exp(
        -((x - 25) ** 2 + (y - 30) ** 2) / 90
    )

    hotspot2 = np.exp(
        -((x - 45) ** 2 + (y - 42) ** 2) / 65
    )

    risk = np.clip(
        risk + hotspot1 * 38 + hotspot2 * 30,
        0,
        100
    )

    return x, y, terrain, risk


def render_forest_map(
    temperature=32,
    humidity=45,
    wind_speed=15
):

    st.markdown("### 🌲 3D FOREST TERRAIN")

    st.caption(
        "64 × 64 GRID | SYNTHETIC RISK VISUALIZATION"
    )

    x, y, terrain, risk = generate_forest(
        temperature,
        humidity,
        wind_speed
    )

    hotspot_rows, hotspot_cols = np.where(risk >= 82)

    fig = go.Figure()

    fig.add_trace(
        go.Surface(
            x=x,
            y=y,
            z=terrain,
            surfacecolor=risk,
            colorscale=[
                [0.0, "#064e3b"],
                [0.25, "#16a34a"],
                [0.50, "#eab308"],
                [0.75, "#f97316"],
                [1.0, "#dc2626"]
            ],
            cmin=0,
            cmax=100,
            colorbar=dict(
                title=dict(
                    text="Risk %",
                    font=dict(color="white")
                ),
                tickfont=dict(color="white")
            ),
            name="Forest Terrain",
            hovertemplate=(
                "X: %{x}<br>"
                "Y: %{y}<br>"
                "Elevation: %{z:.2f}"
                "<extra></extra>"
            )
        )
    )

    if len(hotspot_rows) > 0:

        fig.add_trace(
            go.Scatter3d(
                x=hotspot_cols,
                y=hotspot_rows,
                z=terrain[hotspot_rows, hotspot_cols] + 1.5,
                mode="markers",
                marker=dict(
                    size=3,
                    color="#ff3030",
                    opacity=0.95
                ),
                name="High Risk Zones"
            )
        )

    fig.update_layout(
        height=500,
        autosize=True,
        template="plotly_dark",
        paper_bgcolor="#07130f",
        plot_bgcolor="#07130f",
        margin=dict(l=0, r=0, t=10, b=0),
        scene=dict(
            bgcolor="#07130f",
            xaxis_title="Forest X",
            yaxis_title="Forest Y",
            zaxis_title="Elevation",
            aspectratio=dict(
                x=1,
                y=1,
                z=0.35
            ),
            camera=dict(
                eye=dict(
                    x=1.6,
                    y=-1.7,
                    z=1.25
                )
            )
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "responsive": True,
            "scrollZoom": True,
            "displayModeBar": True
        }
    )

    st.caption(
        "Synthetic terrain and hotspots only. "
        "Not a real geographic map or fire prediction."
    )

    return risk
