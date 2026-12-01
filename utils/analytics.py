import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def get_category_chart():
    df = pd.DataFrame({
        "Category": ["Politics", "Sports", "Cinema", "Crime", "Education", "Business"],
        "Real": [120, 110, 60, 40, 35, 80],
        "Fake": [30, 10, 25, 40, 5, 15],
    })
    fig = px.bar(
        df,
        x="Category",
        y=["Real", "Fake"],
        barmode="group",
        template="plotly_dark",
        color_discrete_sequence=["#10b981", "#ef4444"],
    )
    return fig


def get_ratio_chart():
    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Real", "Fake"],
                values=[78, 22],
                hole=0.6,
                marker_colors=["#10b981", "#ef4444"],
            )
        ]
    )
    fig.update_layout(template="plotly_dark")
    return fig
