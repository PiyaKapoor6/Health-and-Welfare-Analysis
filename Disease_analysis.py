import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import statsmodels.api as sm

st.title("🦠 Disease Analysis")

df = pd.read_csv("Dataset/state_disease_data.csv")
punjab = pd.read_csv("Dataset/punjab_district_data.csv")

st.write(
    "Explore disease patterns and their relationship with "
    "healthcare and socio-economic indicators."
)

disease_info = {
    "diabetes_prevalence": ("Diabetes Prevalence", "%"),
    "hypertension_prevalence": ("Hypertension Prevalence", "%"),
    "obesity_prevalence": ("Obesity Prevalence", "%"),
    "anemia_women_prevalence": ("Anemia Among Women", "%"),
    "tb_incidence_per_lakh": ("TB Incidence", "cases per lakh population"),
    "diarrhea_under5_prevalence": ("Diarrhea Under 5", "%"),
    "stunting_under5_prevalence": ("Stunting Under 5", "%")
}

factor_info = {
    "doctor_density_per_10k": ("Doctor Density", "doctors per 10,000 people"),
    "hospital_beds_per_10k": ("Hospital Bed Density", "beds per 10,000 people"),
    "sanitation_access_pct": ("Sanitation Access", "%"),
    "safe_water_access_pct": ("Safe Water Access", "%"),
    "literacy_rate": ("Literacy Rate", "%"),
    "income_index": ("Income Index", "index score")
}

diseases = list(disease_info.keys())

st.divider()

st.subheader("🔥 Disease Pattern Across India")

selected = st.multiselect(
    "Select Diseases",
    diseases,
    default=diseases[:4],
    format_func=lambda x: disease_info[x][0]
)

if selected:
    heatmap_data = df.groupby("state")[selected].mean()

    heatmap_data = heatmap_data.rename(
        columns={key: disease_info[key][0] for key in selected}
    )

    fig = px.imshow(
        heatmap_data,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale="Reds",
        title="Mean Disease Indicator Values Across Indian States",
        labels={
            "x": "Disease Indicator",
            "y": "State / UT",
            "color": "Mean Value"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Each cell represents the mean value of a selected disease "
        "indicator for a state. Percentage and incidence indicators "
        "have different units, as shown in their names."
    )
else:
    st.info("Please select at least one disease to display the heatmap.")

st.divider()

st.subheader("📍 Punjab Disease Ranking")

disease = st.selectbox(
    "Select Disease",
    diseases,
    format_func=lambda x: disease_info[x][0]
)

disease_name, disease_unit = disease_info[disease]

ranking = (
    punjab.groupby("district")[disease]
    .mean()
    .reset_index()
    .dropna()
    .sort_values(disease, ascending=True)
)

fig2 = px.bar(
    ranking,
    x=disease,
    y="district",
    orientation="h",
    text=disease,
    title=f"Punjab Districts — Mean {disease_name}"
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate=
    "District: %{y}<br>" +
    f"Mean {disease_name}: " +
    "%{x:.2f} " + disease_unit +
    "<extra></extra>"
)

fig2.update_layout(
    xaxis_title=f"Mean {disease_name} ({disease_unit})",
    yaxis_title="District"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    f"Values represent the mean {disease_name.lower()} "
    f"for each Punjab district. Unit: {disease_unit}."
)

st.divider()

st.subheader("🔎 Disease and Healthcare Relationship")

factor = st.selectbox(
    "Select Healthcare or Socio-economic Factor",
    list(factor_info.keys()),
    format_func=lambda x: factor_info[x][0]
)

factor_name, factor_unit = factor_info[factor]

relationship_data = punjab[
    [factor, disease, "region", "district"]
].dropna()

fig3 = px.scatter(
    relationship_data,
    x=factor,
    y=disease,
    color="region",
    hover_name="district",
    trendline="ols",
    title=f"{disease_name} vs {factor_name}",
    labels={
        factor: f"{factor_name} ({factor_unit})",
        disease: f"{disease_name} ({disease_unit})",
        "region": "Region"
    }
)

fig3.update_traces(
    hovertemplate=
    "District: %{hovertext}<br>" +
    "Region: %{legendgroup}<br>" +
    f"{factor_name}: " + "%{x:.2f} " + factor_unit + "<br>" +
    f"{disease_name}: " + "%{y:.2f} " + disease_unit +
    "<extra></extra>",
    selector=dict(mode="markers")
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "Each point represents a Punjab district record. "
    "The trendline shows the overall linear relationship "
    "between the selected disease indicator and factor. "
    "Correlation does not necessarily imply causation."
)