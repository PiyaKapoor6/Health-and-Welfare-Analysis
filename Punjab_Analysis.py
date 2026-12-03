import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.title("📍 Detailed Punjab Health Analysis")

df = pd.read_csv("Dataset/punjab_district_data.csv")

st.write(
    "Detailed analysis of health, healthcare infrastructure and welfare "
    "indicators across Punjab districts."
)

st.divider()

indicator_info = {
    "literacy_rate": ("Literacy Rate", "%"),
    "sanitation_access_pct": ("Sanitation Access", "%"),
    "safe_water_access_pct": ("Safe Water Access", "%"),
    "doctor_density_per_10k": ("Doctor Density", "doctors per 10,000 people"),
    "hospital_beds_per_10k": ("Hospital Bed Density", "beds per 10,000 people"),
    "income_index": ("Income Index", "index score")
}

district = st.selectbox(
    "Select District",
    sorted(df["district"].unique())
)

data = df[df["district"] == district]

row = data.iloc[0]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Literacy", f"{row['literacy_rate']:.1f}%")
c2.metric("Sanitation", f"{row['sanitation_access_pct']:.1f}%")
c3.metric("Safe Water", f"{row['safe_water_access_pct']:.1f}%")
c4.metric("Doctors / 10k", f"{row['doctor_density_per_10k']:.1f}")

st.divider()

st.subheader(f"📊 Health Profile of {district}")

profile = pd.DataFrame({
    "Indicator": [
        "Literacy (%)",
        "Sanitation (%)",
        "Safe Water (%)",
        "Doctors per 10,000",
        "Hospital Beds per 10,000"
    ],
    "Value": [
        row["literacy_rate"],
        row["sanitation_access_pct"],
        row["safe_water_access_pct"],
        row["doctor_density_per_10k"],
        row["hospital_beds_per_10k"]
    ]
})

fig = px.line_polar(
    profile,
    r="Value",
    theta="Indicator",
    line_close=True,
    markers=True,
    title=f"{district} Health Profile"
)

fig.update_traces(
    mode="lines+markers+text",
    text=profile["Value"].round(2),
    textposition="top center",
    hovertemplate="Indicator: %{theta}<br>Value: %{r:.2f}<extra></extra>"
)

fig.update_layout(
    polar=dict(
        radialaxis=dict(title="Recorded Value (units shown in indicators)")
    )
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "The profile combines percentage-based indicators and healthcare "
    "density values. Each indicator displays its respective unit."
)

st.divider()

st.subheader("🏆 Punjab District Comparison")

indicator = st.selectbox(
    "Select Indicator",
    list(indicator_info.keys()),
    format_func=lambda x: indicator_info[x][0]
)

indicator_name, unit = indicator_info[indicator]

districts = (
    df.groupby("district")[indicator]
    .mean()
    .reset_index()
    .dropna()
    .sort_values(indicator, ascending=True)
)

fig2 = px.bar(
    districts,
    x=indicator,
    y="district",
    orientation="h",
    text=indicator,
    title=f"Punjab Districts — Mean {indicator_name}"
)

fig2.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate=
    "District: %{y}<br>" +
    f"Mean {indicator_name}: " +
    "%{x:.2f} " + unit +
    "<extra></extra>"
)

fig2.update_layout(
    xaxis_title=f"Mean {indicator_name} ({unit})",
    yaxis_title="District",
    uniformtext_minsize=8,
    uniformtext_mode="hide"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("⚖️ Rural vs Urban")

comparison_columns = [
    "literacy_rate",
    "sanitation_access_pct",
    "safe_water_access_pct"
]

comparison = data.melt(
    id_vars="region",
    value_vars=comparison_columns,
    var_name="Indicator",
    value_name="Value"
)

comparison["Indicator"] = comparison["Indicator"].map({
    "literacy_rate": "Literacy Rate (%)",
    "sanitation_access_pct": "Sanitation Access (%)",
    "safe_water_access_pct": "Safe Water Access (%)"
})

fig3 = px.bar(
    comparison,
    x="region",
    y="Value",
    color="Indicator",
    barmode="group",
    text="Value",
    title=f"{district} — Rural vs Urban Comparison"
)

fig3.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate=
    "Region: %{x}<br>" +
    "Indicator: %{fullData.name}<br>" +
    "Value: %{y:.2f}%<extra></extra>"
)

fig3.update_layout(
    xaxis_title="Region",
    yaxis_title="Recorded Value (%)",
    legend_title="Health Indicators"
)

st.plotly_chart(fig3, use_container_width=True)