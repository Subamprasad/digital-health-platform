import streamlit as st
import plotly.express as px
import pandas as pd
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Global Trends", page_icon="🌍", layout="wide")
load_css()
render_sidebar()

header("🌍 Global Social Media Trends", "Visualizing Addiction Hotspots")

df = load_data()

# Aggregating data by Country
country_stats = df.groupby('Country')[['Avg_Daily_Usage_Hours', 'Mental_Health_Score', 'Addicted_Score', 'Sleep_Hours_Per_Night']].mean().reset_index()

# Metric Selection
metric = st.selectbox(
    "Select Metric to Visualize:",
    ["Avg_Daily_Usage_Hours", "Mental_Health_Score", "Addicted_Score", "Sleep_Hours_Per_Night"],
    format_func=lambda x: x.replace("_", " ")
)

# Choropleth Map
fig = px.choropleth(
    country_stats,
    locations="Country",
    locationmode="country names",
    color=metric,
    hover_name="Country",
    color_continuous_scale=px.colors.sequential.Plasma,
    title=f"Global View: {metric.replace('_', ' ')}"
)
fig.update_layout(
    geo=dict(showframe=False, showcoastlines=False, projection_type='equirectangular'),
    margin={"r":0,"t":30,"l":0,"b":0},
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    # font=dict(color="white") # Removed to allow theme switching
)

st.plotly_chart(fig, use_container_width=True, theme=None)

# Country Profiles
st.markdown("### 🏳️ Country Profiles")
selected_country = st.selectbox("Select a Country for detailed stats:", df['Country'].unique())

if selected_country:
    country_data = df[df['Country'] == selected_country]
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg Usage", f"{country_data['Avg_Daily_Usage_Hours'].mean():.1f} hrs")
    c2.metric("Avg Sleep", f"{country_data['Sleep_Hours_Per_Night'].mean():.1f} hrs")
    c3.metric("Mental Health", f"{country_data['Mental_Health_Score'].mean():.1f}/10")
    c4.metric("Sample Size", f"{len(country_data)}")
    
    # Platform Preference in this country
    platform_counts = country_data['Most_Used_Platform'].value_counts().reset_index()
    platform_counts.columns = ['Platform', 'Count']
    
    fig_bar = px.bar(
        platform_counts, 
        x='Platform', 
        y='Count', 
        title=f"Most Popular Platforms in {selected_country}",
        color='Count',
        color_continuous_scale='Viridis'
    )
    st.plotly_chart(fig_bar, use_container_width=True, theme=None)
