import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.title("⚖️ Rural vs Urban Health Analysis")

state_df = pd.read_csv("Dataset/state_disease_data.csv")
punjab_df = pd.read_csv("Dataset/punjab_district_data.csv")
india_df = pd.read_csv("Dataset/india_rural_urban_health_2022.csv")

st.write(
    "A detailed comparison of rural and urban health conditions "
    "using state-level and Punjab-level data."
)

st.divider()

indicator_info = {
    "diabetes_prevalence": ("Diabetes Prevalence", "%"),
    "hypertension_prevalence": ("Hypertension Prevalence", "%"),
    "obesity_prevalence": ("Obesity Prevalence", "%"),
    "anemia_women_prevalence": ("Anemia Among Women", "%"),
    "tb_incidence_per_lakh": ("TB Incidence", "cases per lakh population"),
    "diarrhea_under5_prevalence": ("Diarrhea Under 5", "%"),
    "stunting_under5_prevalence": ("Stunting Under 5", "%"),
    "infant_mortality_rate": ("Infant Mortality Rate", "deaths per 1,000 live births"),
    "sanitation_access_pct": ("Sanitation Access", "%"),
    "healthcare_access_index": ("Healthcare Access Index", "index score"),
    "literacy_rate": ("Literacy Rate", "%"),
    "safe_water_access_pct": ("Safe Water Access", "%"),
    "doctor_density_per_10k": ("Doctor Density", "doctors per 10,000 people"),
    "hospital_beds_per_10k": ("Hospital Bed Density", "beds per 10,000 people"),
    "income_index": ("Income Index", "index score"),
    "cancer_incidence_per_lakh": ("Cancer Incidence", "cases per lakh population"),
    "respiratory_disease_prevalence": ("Respiratory Disease Prevalence", "%")
}

st.header("🇮🇳 India")

indicator = st.selectbox(
    "Select India Indicator",
    [
        "diabetes_prevalence",
        "hypertension_prevalence",
        "obesity_prevalence",
        "anemia_women_prevalence",
        "tb_incidence_per_lakh",
        "diarrhea_under5_prevalence",
        "stunting_under5_prevalence",
        "infant_mortality_rate",
        "sanitation_access_pct",
        "healthcare_access_index"
    ],
    format_func=lambda x: indicator_info[x][0]
)

indicator_name, unit = indicator_info[indicator]

india_comparison = (
    state_df.groupby("region")[indicator]
    .mean()
    .reset_index()
    .dropna()
)

fig = px.bar(
    india_comparison,
    x="region",
    y=indicator,
    text=indicator,
    color="region",
    title=f"India Rural vs Urban — Mean {indicator_name}"
)

fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate=
    "Region: %{x}<br>" +
    f"Mean {indicator_name}: " +
    "%{y:.2f} " + unit +
    "<extra></extra>"
)

fig.update_layout(
    xaxis_title="Region",
    yaxis_title=f"Mean {indicator_name} ({unit})"
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    f"Values represent the mean {indicator_name.lower()} "
    f"for available rural and urban records. Unit: {unit}."
)

st.divider()

st.header("📍 Punjab")

punjab_indicator = st.selectbox(
    "Select Punjab Indicator",
    [
        "literacy_rate",
        "sanitation_access_pct",
        "safe_water_access_pct",
        "doctor_density_per_10k",
        "hospital_beds_per_10k",
        "income_index",
        "diabetes_prevalence",
        "hypertension_prevalence",
        "cancer_incidence_per_lakh",
        "respiratory_disease_prevalence",
        "anemia_women_prevalence",
        "infant_mortality_rate"
    ],
    format_func=lambda x: indicator_info[x][0]
)

punjab_name, punjab_unit = indicator_info[punjab_indicator]

punjab_comparison = (
    punjab_df.groupby("region")[punjab_indicator]
    .mean()
    .reset_index()
    .dropna()
)

fig2 = px.bar(
    punjab_comparison,
    x="region",
    y=punjab_indicator,
    text=punjab_indicator,
    color="region",
    title=f"Punjab Rural vs Urban — Mean {punjab_name}"
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate=
    "Region: %{x}<br>" +
    f"Mean {punjab_name}: " +
    "%{y:.2f} " + punjab_unit +
    "<extra></extra>"
)

fig2.update_layout(
    xaxis_title="Region",
    yaxis_title=f"Mean {punjab_name} ({punjab_unit})"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    f"Values represent the mean {punjab_name.lower()} "
    f"for available rural and urban records. Unit: {punjab_unit}."
)

st.divider()

st.header("👨‍⚕️ Doctor Availability")

doctor_data = india_df[
    [
        "State_UT",
        "Rural_Doctors_at_PHCs_2022",
        "Urban_Doctors_at_PHCs_2022"
    ]
].dropna()

doctor_data["Doctor_Gap"] = (
    doctor_data["Urban_Doctors_at_PHCs_2022"]
    -
    doctor_data["Rural_Doctors_at_PHCs_2022"]
)

doctor_data = doctor_data.sort_values("Doctor_Gap")

fig3 = px.bar(
    doctor_data,
    x="State_UT",
    y="Doctor_Gap",
    text="Doctor_Gap",
    color="Doctor_Gap",
    color_continuous_scale="RdYlGn",
    title="Difference in Urban and Rural Doctors at PHCs (2022)"
)

fig3.update_traces(
    texttemplate="%{text:.0f}",
    textposition="outside",
    hovertemplate=
    "State: %{x}<br>" +
    "Urban − Rural Doctors: %{y:.0f}<br>" +
    "<extra></extra>"
)

fig3.update_layout(
    xaxis_title="State / UT",
    yaxis_title="Difference in Number of Doctors",
    xaxis_tickangle=-45
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "Doctor Gap = Urban Doctors − Rural Doctors. "
    "Positive values indicate more doctors in urban PHCs, "
    "while negative values indicate more doctors in rural PHCs."
)

st.divider()

st.header("💡 Interpretation")

st.info(
    "Rural-urban differences help identify disparities in "
    "healthcare availability and health indicators. These "
    "differences indicate patterns in the available data."
)