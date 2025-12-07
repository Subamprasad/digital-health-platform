import streamlit as st
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

# Page Configuration
st.set_page_config(
    page_title="Digital Wellness Nexus",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
load_css()

# Render Sidebar
render_sidebar()

# Load Data
df = load_data()

# Main Welcome Screen
header("Digital Health Platform", "Your Mental Health & Connection Network")

# Hero Section
col_hero_1, col_hero_2 = st.columns([2, 1])

with col_hero_1:
    st.markdown("""
    ### 🚀 Unlock Your Digital Potential
    
    Social media connects us, but at what cost? This AI-powered platform analyzes global trends 
    and personal habits to help you find balance.
    
    **What you can do here:**
    *   **🌍 Explore Global Trends**: See how different countries compare.
    *   **🤖 AI Assessment**: Get a personalized addiction risk score.
    *   **🔮 Future Forecasting**: See where your habits might lead you.
    """)
    
    if st.button("Start Your Assessment Now"):
        st.switch_page("pages/3_Personal_Assessment.py")

with col_hero_2:
    # Quick Stats Card
    st.markdown("""
    <div class="custom-card">
        <h4 style="margin-top:0; color: var(--text-color);">📊 Live Insights</h4>
        <p style="color: var(--text-color);"><b>Total Students:</b> {:,}</p>
        <p style="color: var(--text-color);"><b>Avg Usage:</b> {:.1f} hrs/day</p>
        <p style="color: var(--text-color);"><b>Avg Mental Health:</b> {:.1f}/10</p>
    </div>
    """.format(len(df), df['Avg_Daily_Usage_Hours'].mean(), df['Mental_Health_Score'].mean()), unsafe_allow_html=True)

st.markdown("---")

# Feature Grid
st.subheader("🗺️ Explore the Modules")

c1, c2, c3 = st.columns(3)

with c1:
    st.info("🌍 **Global Map**\n\nVisualize addiction hotspots around the world.")
    st.info("📊 **Analytics**\n\nDeep dive into data correlations and trends.")

with c2:
    st.info("🤖 **Am I Addicted?**\n\nTake the AI-powered test to find out.")
    st.info("🎓 **Academic Predictor**\n\nWill your grades suffer? Ask the AI.")

with c3:
    st.info("❤️ **Relationships**\n\nSee how screens affect your love life.")
    st.info("🔮 **Future Forecaster**\n\nSimulate your digital future (New!).")

if 'Student_ID' in df.columns and df['Student_ID'].iloc[0] == 1:
    st.warning("⚠️ **Running on Dummy Data**: `social_media_addiction.csv` was not found. Please upload the dataset to see real insights.")

