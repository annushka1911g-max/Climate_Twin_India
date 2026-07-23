import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Setup the webpage title (what shows on the browser tab)
st.set_page_config(page_title="ClimateTwin India", layout="wide")

# 2. Add the main titles on the screen
st.title("🌍 ClimateTwin India")
st.write("### AI Climate Digital Twin for Drought + Heat Risk")
# 3. Create a dropdown selector for the districts
districts = ["Kanpur", "Lucknow", "Jhansi", "Banda", "Mahoba", "Hamipur"]
selected_district = st.selectbox("Select District", districts, index=0)

# 4. Create the 5 navigation tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Climate Dashboard", 
    "Future Prediction", 
    "What-if Simulation", 
    "Risk Map", 
    "Adaptation Planner"
])
# 5. Populate Tab 1
with tab1:
    st.subheader("Current Climate Twin State")
    
    # Create 4 side-by-side columns
    col1, col2, col3, col4 = st.columns(4)
    
    # Put a big number card (metric) in each column
    with col1:
        st.metric(label="Temperature", value="32.41 °C", delta="+ 0.75 °C")
    with col2:
        st.metric(label="Rainfall", value="6.07 mm", delta="- 3.5 mm")
    with col3:
        st.metric(label="Flood Risk", value="25")
    with col4:
        st.metric(label="Drought Risk", value="72")
        
    # Add the AI Climate Bulletin alert box
    st.info(f"""
    **AI Climate Bulletin for {selected_district}:**
    * Currently experiencing above normal temperatures and volatile rainfall.
    * Heat stress risk is increasing. Dry-spell conditions may intensify.
    * **Recommendation:** Monitor water availability and prepare heat advisories within 48 hours.
    """)
    # 6. Populate Tab 2
with tab2:
    st.subheader("AI Forecast Engine")
    
    # Create interactive slider bars
    yesterday_temp = st.slider("Yesterday Temperature (°C)", min_value=20, max_value=50, value=35)
    yesterday_rain = st.slider("Yesterday Rainfall (mm)", min_value=0, max_value=100, value=10)
    
    # A basic math formula representing our AI model logic
    predicted_rainfall = round((yesterday_temp * 0.1) + (yesterday_rain * 0.2), 2)
    
    # Display the live calculating prediction text
    st.markdown("##### Predicted Rainfall Tomorrow")
    st.write(f"## {predicted_rainfall} ± 0.94 mm")
    
    # Show a progress bar for accuracy confidence
    st.write("Confidence: 82%")
    st.progress(0.82)
    # 7. Populate Tab 3
with tab3:
    st.subheader("What-if Simulator")
    
    # Sliders for changes
    temp_change = st.slider("Temperature Change (°C)", min_value=-2, max_value=5, value=2)
    rain_change = st.slider("Rainfall Change (%)", min_value=-50, max_value=50, value=-24)
    
    # Let's calculate a dummy risk score out of 100 based on the sliders
    heat_stress_score = 40 + (temp_change * 12)
    
    st.metric("Simulated Heat Stress Score", f"{heat_stress_score} / 100")
    
    st.write("---")
    st.subheader("Decision Support System")
    
    # Smart alert boxes changing based on the score threshold
    if heat_stress_score >= 60:
        st.error("🚨 Heat Stress Risk: HIGH")
    elif heat_stress_score >= 40:
        st.warning("⚠️ Heat Stress Risk: MEDIUM")
    else:
        st.success("✅ Heat Stress Risk: LOW")
# 8. Populate Tab 4
with tab4:
    st.subheader("Uttar Pradesh Climate Risk Map")
    
    # Create a small dataset coordinates table for our map dots
    map_data = pd.DataFrame({
        'District': ["Kanpur", "Lucknow", "Jhansi"],
        'lat': [26.4499, 26.8467, 25.4484],
        'lon': [80.3319, 80.9462, 78.5685],
        'Risk': [72, 58, 85]
    })
    
    # Build a geographical scatter plot onto a dark map layout
    fig = px.scatter_mapbox(map_data, lat="lat", lon="lon", color="Risk", size="Risk",
                            color_continuous_scale="Reds", mapbox_style="carto-darkmatter", zoom=5)
    
    st.plotly_chart(fig, use_container_width=True)

# 9. Populate Tab 5
with tab5:
    st.subheader("AI Adaptation Planner")
    st.write("💡 **Recommended Actions Based on Twin Risk Models:**")
    st.markdown("""
    * **Build rainwater harvesting systems** to handle volatile downpours.
    * **Increase irrigation efficiency** across dry local farming fields.
    * **Plant more trees** to counter local heat islands.
    """)