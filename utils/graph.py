import plotly.graph_objs as go

FONT_FAMILY = "Ubuntu, Helvetica, Arial, sans-serif"
INK = "#000000"
MUTED = "#606060"
GRID = "#f0f0f0"
SURFACE = "#f9f9f9"


def create_graph(x, y):
    fig = go.Figure(
        data=go.Scatter(
            x=x,
            y=y,
            mode="lines+markers",
            line={"color": INK, "width": 2},
            marker={"color": INK, "size": 6},
            hovertemplate="%{x}<br>₱%{y:.2f}<extra></extra>",
        )
    )
    fig.update_layout(
        title={
            "text": "Exchange Rate Over Time",
            "font": {"family": FONT_FAMILY, "size": 20, "color": INK},
            "x": 0.5,
            "xanchor": "center",
        },
        font={"family": FONT_FAMILY, "color": MUTED, "size": 13},
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        xaxis={
            "title": {"text": "Date/Time", "font": {"color": MUTED}},
            "tickangle": -45,
            "showgrid": False,
            "linecolor": GRID,
            "tickfont": {"color": MUTED},
        },
        yaxis={
            "title": {"text": "Rate", "font": {"color": MUTED}},
            "showgrid": True,
            "gridcolor": GRID,
            "zeroline": False,
            "linecolor": GRID,
            "tickfont": {"color": MUTED},
        },
        margin={"l": 60, "r": 30, "t": 60, "b": 80},
        width=700,
        height=350,
    )

    return fig
