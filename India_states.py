import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.title("🇮🇳 Indian States Health Comparison")

df = pd.read_csv("Dataset/state_disease_data.csv")
rhs05 = pd.read_csv("Dataset/rhs_2005.csv")
rhs19 = pd.read_csv("Dataset/rhs_2019.csv")
india = pd.read_csv("Dataset/india_rural_urban_health_2022.csv")

st.write("Compare health conditions and healthcare resources across Indian States and UTs.")

st.divider()

indicator_info = {
    "diabetes_prevalence": ("Diabetes Prevalence", "%"),
    "hypertension_prevalence": ("Hypertension Prevalence", "%"),
    "obesity_prevalence": ("Obesity Prevalence", "%"),
    "anemia_women_prevalence": ("Anemia Among Women", "%"),
    "tb_incidence_per_lakh": ("TB Incidence", "cases per lakh population"),
    "infant_mortality_rate": ("Infant Mortality Rate", "deaths per 1,000 live births"),
    "sanitation_access_pct": ("Sanitation Access", "%"),
    "healthcare_access_index": ("Healthcare Access Index", "index score")
}

indicator = st.selectbox(
    "Select Health Indicator",
    list(indicator_info.keys()),
    format_func=lambda x: indicator_info[x][0]
)

indicator_name, unit = indicator_info[indicator]

state_data = (
    df.groupby("state")[indicator]
    .mean()
    .reset_index()
    .dropna()
)

st.caption(f"Values represent the mean {indicator_name.lower()} for each state. Unit: {unit}.")

st.subheader("🗺️ State-wise Health Heatmap")

heatmap_data = state_data.set_index("state")[[indicator]]

fig = px.imshow(
    heatmap_data,
    labels={
        "x": indicator_name,
        "y": "State / UT",
        "color": f"Mean {indicator_name} ({unit})"
    },
    aspect="auto",
    color_continuous_scale="RdYlGn_r",
    title=f"Mean {indicator_name} Across Indian States"
)

fig.update_traces(
    hovertemplate="State: %{y}<br>Mean value: %{z:.2f} " + unit + "<extra></extra>"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🏆 Top 10 State Ranking")

ranking = (
    state_data.sort_values(indicator, ascending=False)
    .head(10)
    .sort_values(indicator, ascending=True)
)

fig2 = px.bar(
    ranking,
    x=indicator,
    y="state",
    orientation="h",
    text=indicator,
    title=f"Top 10 States — Mean {indicator_name}"
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate="State: %{y}<br>Mean value: %{x:.2f} " + unit + "<extra></extra>"
)

fig2.update_layout(
    xaxis_title=f"Mean {indicator_name} ({unit})",
    yaxis_title="State / UT"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("🫧 Relationship Between Health Indicators")

st.write(
    "Compare diabetes, hypertension and obesity prevalence across states. "
    "Each bubble represents a state, and bubble size represents obesity prevalence."
)

bubble_data = (
    df.groupby("state")[
        [
            "diabetes_prevalence",
            "hypertension_prevalence",
            "obesity_prevalence"
        ]
    ]
    .mean()
    .reset_index()
    .dropna()
)

fig_bubble = px.scatter(
    bubble_data,
    x="diabetes_prevalence",
    y="hypertension_prevalence",
    size="obesity_prevalence",
    color="obesity_prevalence",
    hover_name="state",
    size_max=45,
    color_continuous_scale="Viridis",
    title="Diabetes vs Hypertension Across States",
    labels={
        "diabetes_prevalence": "Mean Diabetes Prevalence (%)",
        "hypertension_prevalence": "Mean Hypertension Prevalence (%)",
        "obesity_prevalence": "Mean Obesity Prevalence (%)"
    }
)

fig_bubble.update_traces(
    hovertemplate=
    "State: %{hovertext}<br>" +
    "Mean Diabetes Prevalence: %{x:.2f}%<br>" +
    "Mean Hypertension Prevalence: %{y:.2f}%<br>" +
    "Mean Obesity Prevalence: %{marker.size:.2f}%<extra></extra>"
)

st.plotly_chart(fig_bubble, use_container_width=True)

st.divider()

st.subheader("👨‍⚕️ Rural vs Urban Doctors")

doctor_data = india[
    [
        "State_UT",
        "Rural_Doctors_at_PHCs_2022",
        "Urban_Doctors_at_PHCs_2022"
    ]
].dropna()

doctor_data = doctor_data.melt(
    id_vars="State_UT",
    value_vars=[
        "Rural_Doctors_at_PHCs_2022",
        "Urban_Doctors_at_PHCs_2022"
    ],
    var_name="Region",
    value_name="Doctors"
)

doctor_data["Region"] = doctor_data["Region"].replace({
    "Rural_Doctors_at_PHCs_2022": "Rural",
    "Urban_Doctors_at_PHCs_2022": "Urban"
})

fig3 = px.bar(
    doctor_data,
    x="State_UT",
    y="Doctors",
    color="Region",
    barmode="group",
    text="Doctors",
    title="Rural vs Urban Doctors at Primary Health Centres (2022)"
)

fig3.update_traces(
    texttemplate="%{text:.0f}",
    textposition="outside",
    hovertemplate="State: %{x}<br>Region: %{legendgroup}<br>Doctors: %{y:.0f}<extra></extra>"
)

fig3.update_layout(
    xaxis_title="State / UT",
    yaxis_title="Number of Doctors",
    xaxis_tickangle=-45
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

st.subheader("🏥 Healthcare Infrastructure Change")

available_states = sorted(
    set(rhs05["State/UT"].dropna()) &
    set(rhs19["State/UT"].dropna())
)

state = st.selectbox(
    "Select State",
    available_states
)

old_data = rhs05[rhs05["State/UT"] == state]
new_data = rhs19[rhs19["State/UT"] == state]

old = old_data.iloc[0]
new = new_data.iloc[0]

infrastructure = pd.DataFrame({
    "Year": [2005, 2019],
    "Doctors": [old["Doctors"], new["Doctors"]],
    "PHCs": [old["PHCs"], new["PHCs"]],
    "CHCs": [old["CHCs"], new["CHCs"]]
})

metric = st.selectbox(
    "Select Infrastructure",
    ["Doctors", "PHCs", "CHCs"]
)

fig4 = px.line(
    infrastructure,
    x="Year",
    y=metric,
    markers=True,
    text=metric,
    title=f"{metric} in {state} (2005–2019)"
)

fig4.update_traces(
    texttemplate="%{text:.0f}",
    textposition="top center",
    hovertemplate="Year: %{x}<br>" + metric + ": %{y:.0f}<extra></extra>"
)

fig4.update_layout(
    xaxis_title="Year",
    yaxis_title=f"Number of {metric}"
)

st.plotly_chart(fig4, use_container_width=True)

st.caption(
    "Source: Datasets used in this educational project. "
    "Mean values are calculated from the available records. "
    "Infrastructure values represent the counts recorded in the respective datasets."
)