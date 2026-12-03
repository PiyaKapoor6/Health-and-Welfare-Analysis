import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Health & Welfare Dashboard",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Health & Welfare Analysis")
st.write("A data-driven analysis of health disparities across India with a detailed focus on Punjab.")

st.divider()

df = pd.read_csv("Dataset/state_disease_data.csv")
punjab = pd.read_csv("Dataset/punjab_district_data.csv")

states = df["state"].nunique()
districts = punjab["district"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("🇮🇳 States / UTs", states)
c2.metric("📍 Punjab Districts", districts)
c3.metric("👥 Rural Records", len(df[df["region"] == "Rural"]))
c4.metric("🏙️ Urban Records", len(df[df["region"] == "Urban"]))

st.info("""
**About the Data Coverage**

This is an educational and practice-based project. The datasets currently
cover a selected number of Indian states and regions. The displayed counts
represent the records available in the datasets used for this analysis,
not the complete coverage of India. The dashboard is intended for learning,
exploration and visualization of healthcare patterns.
""")

st.divider()

st.header("📊 Health Indicator Overview")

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
    "Choose a health indicator",
    list(indicator_info.keys()),
    format_func=lambda x: indicator_info[x][0]
)

indicator_name, unit = indicator_info[indicator]

summary = (
    df.groupby("state")[indicator]
    .mean()
    .reset_index()
    .sort_values(by=indicator, ascending=False)
)

st.caption(f"Values represent the mean {indicator_name.lower()} for each state. Unit: {unit}.")

fig = px.bar(
    summary.head(10),
    x=indicator,
    y="state",
    orientation="h",
    text=indicator,
    title=f"Top 10 States — Mean {indicator_name}"
)

fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate="State: %{y}<br>Mean value: %{x:.2f} " + unit + "<extra></extra>"
)

fig.update_layout(
    yaxis_title="State / UT",
    xaxis_title=f"Mean {indicator_name} ({unit})",
    yaxis=dict(autorange="reversed")
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("🌳 Health Indicator Distribution")

st.write(
    "The Treemap displays the distribution of the selected health indicator "
    "across states. Larger blocks represent higher mean values."
)

fig_tree = px.treemap(
    summary,
    path=["state"],
    values=indicator,
    color=indicator,
    color_continuous_scale="Reds",
    title=f"State-wise Distribution of Mean {indicator_name}"
)

fig_tree.update_traces(
    hovertemplate="State: %{label}<br>Mean value: %{value:.2f} " + unit + "<extra></extra>"
)

st.plotly_chart(fig_tree, use_container_width=True)

st.divider()

st.header("🫧 Health Indicator Relationship")

st.write(
    "This interactive chart compares diabetes and hypertension prevalence "
    "across states. Each bubble represents a state, and its size represents "
    "obesity prevalence."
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

st.header("⚖️ Rural vs Urban Snapshot")

comparison = (
    df.groupby("region")[indicator]
    .mean()
    .reset_index()
)

fig2 = px.bar(
    comparison,
    x="region",
    y=indicator,
    color="region",
    text=indicator,
    title=f"Rural vs Urban — Mean {indicator_name}",
    labels={
        "region": "Region",
        indicator: f"Mean {indicator_name} ({unit})"
    }
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate="Region: %{x}<br>Mean value: %{y:.2f} " + unit + "<extra></extra>"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.header("🔄 How the Analysis Works")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.subheader("1️⃣ India")
    st.write("Compare health conditions across States and UTs.")

with col2:
    st.subheader("2️⃣ Punjab")
    st.write("Study Punjab at district level.")

with col3:
    st.subheader("3️⃣ Diseases")
    st.write("Identify disease patterns and related factors.")

with col4:
    st.subheader("4️⃣ Prediction")
    st.write("Use ML to predict health burden.")

st.divider()

st.header("💡 Welfare Perspective")

st.write(
    "The analysis can help highlight differences in healthcare "
    "conditions and identify regions that may need greater "
    "attention in healthcare planning and welfare initiatives."
)

st.success(
    "Use the navigation menu to explore the detailed analysis."
)