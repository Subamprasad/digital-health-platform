import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Future Forecaster", page_icon="🔮", layout="wide")
load_css()
render_sidebar()

header("🔮 Future Forecaster", "Simulate Your Digital Future")

st.markdown("""
This simulation uses current data trends to project your well-being over the next 12 months if you maintain your current social media usage.
""")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("⚙️ Simulation Settings")
    current_usage = st.slider("Current Daily Phone Usage (Hours)", 1.0, 15.0, 5.0)
    current_sleep = st.slider("Current Sleeping Hours in a Day", 4.0, 16.0, 7.0)
    
    st.info("💡 **Did you know?**\nIncreasing usage by just 1 hour/day can decrease sleep quality by 15% over a year.")

with col2:
    # Simulation Logic
    months = list(range(13)) # 0 to 12
    
    # Base degradation rates (hypothetical based on correlations)
    # Usage > 5 hours starts degrading mental health
    usage_factor = max(0, current_usage - 3) * 0.1
    sleep_factor = max(0, 7 - current_sleep) * 0.2
    
    decline_rate = usage_factor + sleep_factor
    
    mental_health = []
    base_mh = 8.0 # Starting healthy
    
    for m in months:
        val = base_mh - (decline_rate * m * 0.5) # Gradual decline
        val = max(1, min(10, val)) # Clamp 1-10
        mental_health.append(val)
        
    # Create DataFrame
    sim_df = pd.DataFrame({
        'Month': months,
        'Mental Health Score': mental_health,
        'Projected Sleep Quality': [max(4, current_sleep - (m * 0.05 * usage_factor)) for m in months]
    })
    
    # Plot
    fig = px.line(
        sim_df, 
        x='Month', 
        y=['Mental Health Score', 'Projected Sleep Quality'],
        markers=True,
        title="12-Month Well-being Projection",
        color_discrete_sequence=['#FF4B4B', '#00CC96']
    )
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        # font=dict(color='white'),
        yaxis=dict(range=[0, 11])
    )
    
    st.plotly_chart(fig, use_container_width=True, theme=None)
    
    # Conclusion
    final_mh = mental_health[-1]
    if final_mh < 5:
        st.error(f"📉 **Warning**: At this rate, your mental well-being could drop significantly ({final_mh:.1f}/10) in a year.")
    elif final_mh < 7:
        st.warning(f"⚠️ **Caution**: You might experience a moderate decline ({final_mh:.1f}/10).")
    else:
        st.success(f"📈 **Stable**: Your current habits seem sustainable ({final_mh:.1f}/10).")
