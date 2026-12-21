
import streamlit as st
import numpy as np
import plotly.graph_objects as go

from backend.simulation_manager import get_forest_data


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


def load_forest_data():
    """Load and validate forest data from the backend."""

    forest = get_forest_data()

    required_fields = [
        "row",
        "col",
        "elevation",
        "fire_risk"
    ]

    for field in required_fields:
        if field not in forest:
            raise ValueError(
                f"Backend forest data is missing: {field}"
            )

    x = np.asarray(forest["col"])
    y = np.asarray(forest["row"])

    terrain = np.asarray(
        forest["elevation"],
        dtype=float
    )

    risk = np.asarray(
        forest["fire_risk"],
        dtype=float
    )

    expected_shape = (64, 64)

    for name, array in [
        ("X coordinates", x),
        ("Y coordinates", y),
        ("Elevation", terrain),
        ("Fire risk", risk)
    ]:
        if array.shape != expected_shape:
            raise ValueError(
                f"{name} must have shape {expected_shape}, "
                f"received {array.shape}"
            )

    if not np.isfinite(terrain).all():
        raise ValueError("Elevation data contains invalid values.")

    if not np.isfinite(risk).all():
        raise ValueError("Fire risk data contains invalid values.")

    if np.any((risk < 0) | (risk > 100)):
        raise ValueError("Fire risk must be between 0 and 100.")

    return x, y, terrain, risk


def create_terrain_chart(x, y, terrain, risk):

    fig = go.Figure()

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
            lightposition=dict(
                x=100,
                y=150,
                z=200
            ),
            hovertemplate=(
                "<b>🌲 FOREST TERRAIN</b><br>"
                "X: %{x}<br>"
                "Y: %{y}<br>"
                "Elevation: %{z:.2f}"
                "<extra></extra>"
            ),
            name="Forest Terrain"
        )
    )

    rows, cols = np.where(risk >= 60)

    if len(rows):

        fig.add_trace(
            go.Scatter3d(
                x=cols,
                y=rows,
                z=terrain[rows, cols] + 5,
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
                            text="RISK SCORE",
                            font=dict(color="#eaffed")
                        ),
                        tickfont=dict(color="#c5dfce"),
                        thickness=13,
                        len=0.72,
                        x=1.02
                    )
                ),
                customdata=risk[rows, cols],
                name="High Risk Cells",
                hovertemplate=(
                    "<b>⚠️ SIMULATED RISK ZONE</b><br>"
                    "X: %{x}<br>"
                    "Y: %{y}<br>"
                    "Risk: %{customdata:.1f}/100"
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
                title="RISK SCORE",
                tickfont=dict(color="#d9fbe2")
            ),
            hovertemplate=(
                "<b>🌲 FOREST CELL</b><br>"
                "X: %{x}<br>"
                "Y: %{y}<br>"
                "Risk: %{z:.1f}/100"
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



def create_simulation_heatmap(grid, step):
    """Display the abstract PS1 simulation grid."""
    fig = go.Figure(
        data=go.Heatmap(
            z=grid,
            colorscale=[
                [0.00, "#174D32"],
                [0.33, "#174D32"],
                [0.34, "#FF9D36"],
                [0.66, "#FF9D36"],
                [0.67, "#626B78"],
                [1.00, "#626B78"]
            ],
            zmin=0,
            zmax=2,
            showscale=False,
            hovertemplate="Row: %{y}<br>Column: %{x}<br>State: %{z}<extra></extra>"
        )
    )

    fig.update_layout(
        title=f"PS1 Simulation Grid — Step {step}",
        height=550,
        margin=dict(l=10, r=10, t=55, b=10),
        xaxis_title="Grid Column",
        yaxis_title="Grid Row",
        template="plotly_dark"
    )

    return fig

def render_forest_map():

    st.markdown("### 🌲 3D FOREST DIGITAL TERRAIN")

    st.caption(
        "🌳 64 × 64 GRID  |  🛰️ BACKEND FOREST DATA  |  "
        "🔥 SIMULATED RISK VISUALIZATION"
    )

    x, y, terrain, risk = load_forest_data()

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
        <span>🟢 LOW: 0–39</span>
        <span>🟡 MODERATE: 40–59</span>
        <span>🟠 HIGH: 60–79</span>
        <span>🔴 CRITICAL: 80–100</span>
    </div>
    """, unsafe_allow_html=True)

    terrain_tab, risk_tab, simulation_tab = st.tabs([
        "🌄 3D GREEN TERRAIN",
        "🗺️ 2D RISK HEATMAP",
        "🔥 PS1 SIMULATION GRID"
    ])

    with terrain_tab:

        terrain_fig = create_terrain_chart(
            x, y, terrain, risk
        )

        st.plotly_chart(
            terrain_fig,
            use_container_width=True,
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
            use_container_width=True,
            config={
                "scrollZoom": True,
                "displayModeBar": True,
                "responsive": True
            }
        )

    st.caption(
        "⚠️ Forest terrain and risk values are synthetic "
        "backend-generated data. They do not represent "
        "real fires or geographic locations."
    )

    with simulation_tab:
        ps1_results = st.session_state.get("ps1_results", [])

        if not ps1_results:
            st.info("Run the PS1 mission from the Simulation Controls to view the simulation grid.")
        else:
            valid_steps = [
                item for item in ps1_results
                if isinstance(item, dict) and "grid" in item
            ]

            if not valid_steps:
                st.warning("Grid snapshots are unavailable. Run the PS1 mission again.")
            else:
                selected_step = st.slider(
                    "Select simulation step",
                    min_value=0,
                    max_value=len(valid_steps) - 1,
                    value=len(valid_steps) - 1,
                    key="ps1_grid_step"
                )

                selected_result = valid_steps[selected_step]
                grid = selected_result["grid"]

                st.caption(
                    "Abstract educational simulation — "
                    "not a real-world wildfire map."
                )

                st.plotly_chart(
                    create_simulation_heatmap(
                        grid,
                        selected_result.get("step", selected_step + 1)
                    ),
                    use_container_width=True
                )

                st.markdown(
                    "**Grid legend:** 🟩 Unburned | 🟧 Burning | ⬛ Burned"
                )

    return risk

