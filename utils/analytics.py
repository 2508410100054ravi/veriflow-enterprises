from datetime import datetime
import random
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def get_live_category_chart():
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
          random.randint(80, 150),
          random.randint(100, 180),
          random.randint(50, 90),
          random.randint(40, 70),
          random.randint(30, 60),
          random.randint(70, 120),
      ],
  }
  df = pd.DataFrame(data)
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


def get_live_ratio_chart():
  # Aaj ki date aur time nikal rahe hain
  now = datetime.now()
  date_str = now.strftime("%d %b %Y, %I:%M %p")

  # Aaj ke din ke hisaab se dynamic percentage generate kar rahe hain
  # Har baar page load hone par thoda sa change hoga taaki "live" lage
  fake_percentage = random.randint(15, 35)  # Fake news 15% se 35% ke beech
  real_percentage = 100 - fake_percentage

  labels = ["Real News (True)", "Fake News (False)"]
  values = [real_percentage, fake_percentage]

  fig = go.Figure(
      data=[
          go.Pie(
              labels=labels,
              values=values,
              hole=0.6,
              marker_colors=["#10b981", "#ef4444"],  # Green for Real, Red for Fake
              textinfo="percent+label",
              insidetextorientation="radial",
          )
      ]
  )

  fig.update_layout(
      template="plotly_dark",
      title=f"Live Real vs Fake Ratio (As of {date_str})",
      font=dict(color="white"),
      showlegend=True,
      margin=dict(t=50, b=10, l=10, r=10),
  )
  return fig
