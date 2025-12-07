import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Analytics Dashboard", page_icon="📊", layout="wide")
load_css()
render_sidebar()

header("📊 Analytics Dashboard", "Deep dive into the correlations between digital habits and well-being.")

df = load_data()

# Row 1: Usage Distribution & Platform Popularity
col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribution of Daily Usage")
    fig_hist = px.histogram(
        df, 
        x="Avg_Daily_Usage_Hours", 
        nbins=20, 
        title="How many hours do students spend?",
        color_discrete_sequence=['#636EFA']
    )
    st.plotly_chart(fig_hist, use_container_width=True, theme=None)

with col2:
    st.subheader("Platform Popularity")
    fig_pie = px.pie(
        df, 
        names="Most_Used_Platform", 
        title="Which apps are dominating?",
        hole=0.4
    )
    st.plotly_chart(fig_pie, use_container_width=True, theme=None)

# Row 2: Mental Health vs Usage
st.markdown("---")
st.subheader("🧠 Mental Health vs. Social Media Usage")

fig_scatter = px.scatter(
    df, 
    x="Avg_Daily_Usage_Hours", 
    y="Mental_Health_Score", 
    color="Gender",
    size="Addicted_Score",
    hover_data=["Age", "Country"],
    title="Does more scrolling mean lower mental health?",
    # trendline="ols" removed to avoid statsmodels dependency error
)
st.plotly_chart(fig_scatter, use_container_width=True, theme=None)

# Row 3: Sleep & Academics
st.markdown("---")
col3, col4 = st.columns(2)

with col3:
    st.subheader("Sleep vs. Addiction")
    fig_box = px.box(
        df, 
        x="Addicted_Score", 
        y="Sleep_Hours_Per_Night", 
        color="Addicted_Score",
        title="Do addicted students sleep less?"
    )
    st.plotly_chart(fig_box, use_container_width=True, theme=None)

with col4:
    st.subheader("Impact on Academics")
    # Group by Academic Impact
    acad_impact = df.groupby('Affects_Academic_Performance')['Avg_Daily_Usage_Hours'].mean().reset_index()
    
    fig_bar_acad = px.bar(
        acad_impact,
        x='Affects_Academic_Performance',
        y='Avg_Daily_Usage_Hours',
        color='Affects_Academic_Performance',
        title="Avg Usage Hours by Academic Impact",
        labels={'Avg_Daily_Usage_Hours': 'Avg Hours Spent'}
    )
    st.plotly_chart(fig_bar_acad, use_container_width=True, theme=None)
