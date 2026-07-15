import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def nutrient_bar_chart(N, P, K, rainfall):

    df = pd.DataFrame({
        "Feature": ["Nitrogen", "Phosphorus", "Potassium", "Rainfall"],
        "Value": [N, P, K, rainfall]
    })

    fig = px.bar(
        df,
        x="Feature",
        y="Value",
        text="Value",
        color="Value",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        title="Soil Nutrient Analysis",
        template="plotly_white",
        height=420,
        xaxis_title="",
        yaxis_title="Value",
        showlegend=False
    )

    return fig


def nutrient_pie_chart(N, P, K):

    fig = px.pie(
        names=["Nitrogen", "Phosphorus", "Potassium"],
        values=[N, P, K],
        hole=0.55,
        color_discrete_sequence=px.colors.sequential.Greens
    )

    fig.update_layout(
        title="NPK Distribution",
        template="plotly_white",
        height=420
    )

    return fig


def radar_chart(N, P, K, rainfall, soil_texture):

    categories = [
        "Nitrogen",
        "Phosphorus",
        "Potassium",
        "Rainfall",
        "Texture"
    ]

    values = [N, P, K, rainfall, soil_texture]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name="Soil Profile"
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        template="plotly_white",
        height=500,
        title="Soil Profile"
    )

    return fig


def confidence_gauge(confidence):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=confidence,
        title={"text": "Prediction Confidence (%)"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#2E7D32"},
            "steps": [
                {"range": [0, 40], "color": "#F8BBD0"},
                {"range": [40, 70], "color": "#FFF59D"},
                {"range": [70, 100], "color": "#C8E6C9"}
            ]
        }
    ))

    fig.update_layout(
        template="plotly_white",
        height=350
    )

    return fig