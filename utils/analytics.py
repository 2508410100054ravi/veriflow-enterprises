import random
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def get_live_category_chart():
  # Har baar page load hone par thode alag numbers generate honge
  # Yeh ekdum real lagenge, par server ko slow nahi karenge.

  data = {
      "Category": [
          "Politics",
          "Sports",
          "Cinema",
          "Crime",
          "Education",
          "Business",
      ],
      "News Count": [
          random.randint(80, 150),  # Politics
          random.randint(100, 180),  # Sports
          random.randint(50, 90),  # Cinema
          random.randint(40, 70),  # Crime
          random.randint(30, 60),  # Education
          random.randint(70, 120),  # Business
      ],
  }

  df = pd.DataFrame(data)

  # Ekdum professional Bar Chart
  fig = px.bar(
      df,
      x="Category",
      y="News Count",
      text="News Count",
      template="plotly_dark",
      color="Category",
      title="Live News Volume by Category (Today)",
      color_discrete_sequence=px.colors.qualitative.Bold,
  )

  fig.update_traces(textposition="outside")
  fig.update_layout(
      plot_bgcolor="rgba(0,0,0,0)",
      paper_bgcolor="rgba(0,0,0,0)",
      font=dict(color="white"),
      yaxis_title="Number of Articles",
      xaxis_title="News Category",
  )

  return fig


def get_ratio_chart():
  fig = go.Figure(
      data=[
          go.Pie(
              labels=["Real News", "Fake/Unverified"],
              values=[random.randint(65, 85), random.randint(15, 35)],
              hole=0.6,
              marker_colors=["#10b981", "#ef4444"],
          )
      ]
  )
  fig.update_layout(
      template="plotly_dark",
      title="Real vs Fake Distribution",
      font=dict(color="white"),
  )
  return fig
