import streamlit as st
import numpy as np
import plotly.graph_objects as go

BACKGROUND = "#07130c"

TERRAIN_COLORS = [
    [0.00, "#123d25"],
    [0.25, "#176b36"],
    [0.50, "#218c45"],
    [0.75, "#39ad59"],
    [1.00, "#86d66b"],
]

RISK_COLORS = [
    [0.00, "#22c55e"],
    [0.40, "#a3e635"],
    [0.60, "#facc15"],
    [0.80, "#f97316"],
    [1.00, "#ef4444"],
]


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

    hotspot1 = np.exp(-((x - 25)**2 + (y - 30)**2) / 90)
    hotspot2 = np.exp(-((x - 45)**2 + (y - 42)**2) / 65)

    risk = np.clip(
        risk + hotspot1 * 38 + hotspot2 * 30,
        0,
        100
    )

    return x, y, terrain, risk


def create_terrain_chart(x, y, terrain, risk):
    fig = go.Figure()

    # Green 3D forest elevation surface
    fig.add_trace(
        go.Surface(
            x=x,
            y=y,
            z=terrain,
            surfacecolor=terrain,
            colorscale=TERRAIN_COLORS,
            showscale=False,
            opacity=1,
            lighting=dict(
                ambient=0.55,
                diffuse=0.85,
                roughness=0.85,
                specular=0.25,
                fresnel=0.15
            ),
            lightposition=dict(x=100, y=150, z=200),
            hovertemplate=(
                "<b>🌲 FOREST TERRAIN</b><br>"
                "X: %{x}<br>"
                "Y: %{y}<br>"
                "Elevation: %{z:.2f}"
                "<extra></extra>"
            ),
            name="Green Forest Terrain"
        )
    )

    # Highlight elevated-risk cells with orange/red markers
    rows, cols = np.where(risk >= 60)

    if len(rows):
        fig.add_trace(
            go.Scatter3d(
                x=cols,
                y=rows,
                z=terrain[rows, cols] + 0.7,
                mode="markers",
                marker=dict(
                    size=3.5,
                    color=risk[rows, cols],
                    colorscale=RISK_COLORS,
                    cmin=0,
                    cmax=100,
                    opacity=0.95,
                    colorbar=dict(
                        title=dict(
                            text="RISK %",
                            font=dict(color="#eaffed")
                        ),
                        tickfont=dict(color="#c5dfce"),
                        thickness=13,
                        len=0.72,
                        x=1.02
                    )
                ),
                customdata=risk[rows, cols],
                name="Elevated Risk Cells",
                hovertemplate=(
                    "<b>⚠️ SIMULATED RISK ZONE</b><br>"
                    "X: %{x}<br>"
                    "Y: %{y}<br>"
                    "Risk: %{customdata:.1f}%"
                    "<extra></extra>"
                )
            )
        )

    fig.update_layout(
        height=620,
        autosize=True,
        template="plotly_dark",
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=BACKGROUND,
        margin=dict(l=0, r=15, t=25, b=0),
        legend=dict(
            orientation="h",
            y=1.02,
            x=0,
            font=dict(color="#d9fbe2")
        ),
        scene=dict(
            bgcolor=BACKGROUND,
            xaxis_title="FOREST X",
            yaxis_title="FOREST Y",
            zaxis_title="ELEVATION",
            aspectratio=dict(x=1, y=1, z=0.38),
            camera=dict(
                eye=dict(x=1.65, y=-1.75, z=1.35)
            ),
            xaxis=dict(
                backgroundcolor=BACKGROUND,
                gridcolor="#285b38",
                zerolinecolor="#285b38",
                tickfont=dict(color="#b8d8c1")
            ),
            yaxis=dict(
                backgroundcolor=BACKGROUND,
                gridcolor="#285b38",
                zerolinecolor="#285b38",
                tickfont=dict(color="#b8d8c1")
            ),
            zaxis=dict(
                backgroundcolor=BACKGROUND,
                gridcolor="#285b38",
                zerolinecolor="#285b38",
                tickfont=dict(color="#b8d8c1")
            )
        )
    )

    return fig


def create_risk_heatmap(risk):
    fig = go.Figure(
        go.Heatmap(
            z=risk,
            x=np.arange(64),
            y=np.arange(64),
            colorscale=RISK_COLORS,
            zmin=0,
            zmax=100,
            colorbar=dict(
                title="RISK %",
                tickfont=dict(color="#d9fbe2")
            ),
            hovertemplate=(
                "<b>🌲 FOREST CELL</b><br>"
                "X: %{x}<br>"
                "Y: %{y}<br>"
                "Risk: %{z:.1f}%"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        height=540,
        template="plotly_dark",
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=BACKGROUND,
        margin=dict(l=35, r=15, t=20, b=35),
        xaxis_title="FOREST X COORDINATE",
        yaxis_title="FOREST Y COORDINATE",
        xaxis=dict(
            gridcolor="#285b38",
            dtick=8,
            tickfont=dict(color="#c5dfce")
        ),
        yaxis=dict(
            gridcolor="#285b38",
            dtick=8,
            autorange="reversed",
            scaleanchor="x",
            scaleratio=1,
            tickfont=dict(color="#c5dfce")
        )
    )

    return fig


def render_forest_map(
    temperature=32,
    humidity=45,
    wind_speed=15
):
    st.markdown("### 🌲 3D FOREST DIGITAL TERRAIN")

    st.caption(
        "🌳 64 × 64 GRID  |  🛰️ SYNTHETIC TERRAIN  |  "
        "🔥 SIMULATED RISK VISUALIZATION"
    )

    x, y, terrain, risk = generate_forest(
        temperature,
        humidity,
        wind_speed
    )

    low = int(np.sum(risk < 40))
    moderate = int(np.sum((risk >= 40) & (risk < 60)))
    high = int(np.sum((risk >= 60) & (risk < 80)))
    critical = int(np.sum(risk >= 80))

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🟢 LOW", f"{low:,}")
    c2.metric("🟡 MODERATE", f"{moderate:,}")
    c3.metric("🟠 HIGH", f"{high:,}")
    c4.metric("🔴 CRITICAL", f"{critical:,}")

    st.markdown("""
    <div style="
        display:flex;
        flex-wrap:wrap;
        gap:16px;
        padding:13px;
        background:#102719;
        border:1px solid #34764a;
        border-radius:12px;
        margin:12px 0;
        color:#edfff1;
        font-size:13px;
    ">
        <span>🟢 LOW: 0–39%</span>
        <span>🟡 MODERATE: 40–59%</span>
        <span>🟠 HIGH: 60–79%</span>
        <span>🔴 CRITICAL: 80–100%</span>
    </div>
    """, unsafe_allow_html=True)

    terrain_tab, risk_tab = st.tabs([
        "🌄 3D GREEN TERRAIN",
        "🗺️ 2D RISK HEATMAP"
    ])

    with terrain_tab:
        terrain_fig = create_terrain_chart(
            x, y, terrain, risk
        )

        st.plotly_chart(
            terrain_fig,
            width="stretch",
            config={
                "scrollZoom": True,
                "displayModeBar": True,
                "responsive": True
            }
        )

    with risk_tab:
        heatmap_fig = create_risk_heatmap(risk)

        st.plotly_chart(
            heatmap_fig,
            width="stretch",
            config={
                "scrollZoom": True,
                "displayModeBar": True,
                "responsive": True
            }
        )

    st.caption(
        "⚠️ All terrain and risk values are synthetic. "
        "Risk markers do not represent real fires or real geographic locations."
    )

    return risk
