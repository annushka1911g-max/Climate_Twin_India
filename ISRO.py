import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="ClimateTwin India | Uttar Pradesh",
    page_icon="🌏",
    layout="wide",
)

DISTRICT_DATA = pd.DataFrame(
    [
        {"District": "Banda", "Temperature": 34.2, "Rainfall": 4.8, "Heat risk": 78, "Drought risk": 82, "lat": 25.48, "lon": 80.34},
        {"District": "Hamirpur", "Temperature": 33.8, "Rainfall": 5.1, "Heat risk": 74, "Drought risk": 76, "lat": 25.95, "lon": 80.15},
        {"District": "Jhansi", "Temperature": 34.7, "Rainfall": 3.9, "Heat risk": 85, "Drought risk": 88, "lat": 25.45, "lon": 78.57},
        {"District": "Kanpur", "Temperature": 32.4, "Rainfall": 6.1, "Heat risk": 68, "Drought risk": 72, "lat": 26.45, "lon": 80.33},
        {"District": "Lucknow", "Temperature": 31.8, "Rainfall": 7.2, "Heat risk": 58, "Drought risk": 61, "lat": 26.85, "lon": 80.95},
        {"District": "Mahoba", "Temperature": 34.5, "Rainfall": 4.2, "Heat risk": 81, "Drought risk": 85, "lat": 25.29, "lon": 79.87},
    ]
)

st.title("🌏 ClimateTwin India")
st.markdown(
    "### Local climate signals. Clearer decisions."
    "\nAn interactive **heat and drought risk exploration** for selected districts in Uttar Pradesh."
)
st.caption(
    "Prototype decision-support dashboard · Sample values are illustrative, not live observations or official forecasts."
)

with st.sidebar:
    st.header("Explore a district")
    selected_district = st.selectbox(
        "District",
        DISTRICT_DATA["District"].tolist(),
        help="Choose a district to update the dashboard, scenario, and local recommendations.",
    )
    st.divider()
    st.markdown(
        "**About this prototype**\n\n"
        "This project demonstrates a climate-risk interface. Its sample data and "
        "transparent scenario formulas are not a validated prediction model."
    )

district = DISTRICT_DATA.loc[DISTRICT_DATA["District"] == selected_district].iloc[0]

tab_dashboard, tab_forecast, tab_scenario, tab_map, tab_actions = st.tabs(
    [
        "📊 Dashboard",
        "🔭 Forecast explorer",
        "🧪 What-if scenarios",
        "🗺️ District risk map",
        "🌱 Adaptation planner",
    ]
)

with tab_dashboard:
    st.subheader(f"Climate snapshot · {selected_district}")
    st.caption("Illustrative district baseline values supplied with this demo.")

    metric_columns = st.columns(4)
    metric_columns[0].metric("Temperature", f"{district['Temperature']:.1f} °C")
    metric_columns[1].metric("Rainfall", f"{district['Rainfall']:.1f} mm")
    metric_columns[2].metric("Heat risk", f"{int(district['Heat risk'])} / 100")
    metric_columns[3].metric("Drought risk", f"{int(district['Drought risk'])} / 100")

    heat_risk = int(district["Heat risk"])
    drought_risk = int(district["Drought risk"])
    if heat_risk >= 80 or drought_risk >= 80:
        st.error(
            f"**Attention for {selected_district}:** the sample baseline indicates "
            "elevated heat or drought risk. Treat this as a prompt for local assessment, "
            "not an official warning."
        )
    elif heat_risk >= 60 or drought_risk >= 60:
        st.warning(
            f"**Monitor {selected_district}:** the sample baseline indicates moderate "
            "to elevated risk. Verify conditions with trusted local sources."
        )
    else:
        st.success(
            f"**Lower relative risk in this sample:** continue routine monitoring in {selected_district}."
        )

    st.markdown("#### District comparison")
    comparison_metric = st.radio(
        "Compare districts by",
        ["Heat risk", "Drought risk", "Temperature", "Rainfall"],
        horizontal=True,
        label_visibility="collapsed",
    )
    comparison = DISTRICT_DATA.sort_values(comparison_metric, ascending=False)
    bar = px.bar(
        comparison,
        x=comparison_metric,
        y="District",
        orientation="h",
        color=comparison_metric,
        color_continuous_scale="YlOrRd",
        labels={comparison_metric: comparison_metric, "District": ""},
    )
    bar.update_layout(
        height=330,
        coloraxis_showscale=False,
        margin=dict(l=8, r=8, t=12, b=8),
        yaxis={"categoryorder": "total ascending"},
    )
    st.plotly_chart(bar, width="stretch")

with tab_forecast:
    st.subheader("Forecast explorer")
    st.write(
        "Explore a simple next-day rainfall estimate using the selected district baseline. "
        "The formula is a demonstration only; it is **not machine learning** and is not "
        "trained or validated against observed weather."
    )

    forecast_left, forecast_right = st.columns([1, 1.5])
    with forecast_left:
        temperature = st.slider(
            "Temperature input (°C)",
            min_value=15.0,
            max_value=50.0,
            value=float(district["Temperature"]),
            step=0.5,
        )
        rainfall = st.slider(
            "Recent rainfall input (mm)",
            min_value=0.0,
            max_value=100.0,
            value=float(district["Rainfall"]),
            step=0.5,
        )
        estimated_rainfall = max(0.0, round(temperature * 0.1 + rainfall * 0.2, 1))
        st.metric("Illustrative rainfall estimate", f"{estimated_rainfall:.1f} mm")
        st.caption("Toy formula: (temperature × 0.1) + (recent rainfall × 0.2).")

    with forecast_right:
        forecast_data = pd.DataFrame(
            {
                "Measure": ["Recent rainfall input", "Illustrative estimate"],
                "Rainfall (mm)": [rainfall, estimated_rainfall],
            }
        )
        forecast_chart = px.bar(
            forecast_data,
            x="Measure",
            y="Rainfall (mm)",
            color="Measure",
            color_discrete_sequence=["#4C78A8", "#F2A541"],
            text_auto=".1f",
        )
        forecast_chart.update_layout(
            height=300,
            showlegend=False,
            margin=dict(l=8, r=8, t=24, b=8),
            yaxis_title="Rainfall (mm)",
        )
        st.plotly_chart(forecast_chart, width="stretch")

with tab_scenario:
    st.subheader("What-if scenario")
    st.write(
        "Adjust temperature and rainfall to see how a transparent illustrative risk "
        "score responds. This is a sensitivity demo, not a prediction."
    )
    scenario_left, scenario_right = st.columns([1, 1.5])
    with scenario_left:
        temperature_change = st.slider(
            "Temperature change (°C)",
            min_value=-3,
            max_value=6,
            value=2,
            help="Change applied to this district's sample temperature.",
        )
        rainfall_change = st.slider(
            "Rainfall change (%)",
            min_value=-60,
            max_value=60,
            value=-20,
            help="Change applied to this district's sample rainfall.",
        )

    simulated_heat = max(
        0, min(100, round(int(district["Heat risk"]) + temperature_change * 5))
    )
    simulated_drought = max(
        0,
        min(100, round(int(district["Drought risk"]) - rainfall_change * 0.35)),
    )
    with scenario_right:
        score_columns = st.columns(2)
        score_columns[0].metric(
            "Scenario heat risk", f"{simulated_heat} / 100", delta=f"{simulated_heat - int(district['Heat risk']):+d}"
        )
        score_columns[1].metric(
            "Scenario drought risk",
            f"{simulated_drought} / 100",
            delta=f"{simulated_drought - int(district['Drought risk']):+d}",
            delta_color="inverse",
        )
        scenario_chart = px.bar(
            pd.DataFrame(
                {
                    "Risk type": ["Heat", "Drought"],
                    "Baseline": [int(district["Heat risk"]), int(district["Drought risk"])],
                    "Scenario": [simulated_heat, simulated_drought],
                }
            ).melt(id_vars="Risk type", var_name="Case", value_name="Risk score"),
            x="Risk type",
            y="Risk score",
            color="Case",
            barmode="group",
            range_y=[0, 100],
            color_discrete_sequence=["#8A9A5B", "#E07A5F"],
        )
        scenario_chart.update_layout(height=310, margin=dict(l=8, r=8, t=20, b=8))
        st.plotly_chart(scenario_chart, width="stretch")
    st.caption(
        "Scenario formulas: heat risk changes by 5 points per °C; drought risk changes "
        "by 0.35 points per percentage-point change in rainfall."
    )

with tab_map:
    st.subheader("Uttar Pradesh district risk map")
    st.write("Compare the illustrative heat-risk values across the districts included in this demo.")
    risk_map = px.scatter_geo(
        DISTRICT_DATA,
        lat="lat",
        lon="lon",
        color="Heat risk",
        size="Heat risk",
        hover_name="District",
        hover_data={"Drought risk": True, "Temperature": ":.1f", "Rainfall": ":.1f", "lat": False, "lon": False},
        color_continuous_scale="YlOrRd",
        range_color=[0, 100],
        projection="mercator",
        scope="asia",
        center={"lat": 26.2, "lon": 80.1},
        size_max=22,
    )
    risk_map.update_geos(
        lataxis_range=[24.5, 28.0],
        lonaxis_range=[77.0, 82.5],
        showcountries=True,
        showland=True,
        landcolor="#F4F6F7",
        showocean=True,
        oceancolor="#EAF3F8",
        countrycolor="#AAB7B8",
    )
    risk_map.update_layout(height=500, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(risk_map, width="stretch")
    st.download_button(
        "Download district sample data (CSV)",
        data=DISTRICT_DATA.to_csv(index=False).encode("utf-8"),
        file_name="climatetwin_up_sample_data.csv",
        mime="text/csv",
    )

with tab_actions:
    st.subheader(f"Adaptation planner · {selected_district}")
    st.write(
        "These general ideas are matched to the selected sample risk scores. "
        "They are not site-specific engineering or agricultural advice."
    )
    if heat_risk >= 70:
        st.markdown(
            "- **Heat preparedness:** review access to shade, drinking water, and "
            "heat-health messaging for exposed communities.\n"
            "- **Local monitoring:** coordinate heat observations with local health "
            "and disaster-management teams."
        )
    else:
        st.markdown(
            "- **Heat preparedness:** maintain heat-health communication and identify "
            "cooling options for vulnerable groups.\n"
            "- **Local monitoring:** track seasonal temperature changes and review "
            "community heat plans."
        )

    if drought_risk >= 70:
        st.markdown(
            "- **Water resilience:** assess rainwater harvesting and storage options "
            "with local water authorities.\n"
            "- **Agriculture:** explore locally appropriate irrigation-efficiency and "
            "soil-moisture practices with agricultural extension services."
        )
    else:
        st.markdown(
            "- **Water resilience:** monitor water availability and protect local "
            "recharge areas.\n"
            "- **Agriculture:** discuss seasonal crop and irrigation planning with "
            "agricultural extension services."
        )
    st.info(
        "Before acting, validate the situation with current IMD advisories, district "
        "authorities, and local experts. Sample dashboard values are not official alerts."
    )

st.divider()
st.caption(
    "ClimateTwin India is an educational prototype. It currently uses bundled "
    "illustrative data; it does not connect to live weather, satellite, or government data."
)
