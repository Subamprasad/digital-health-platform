import streamlit as st
import plotly.express as px
import pandas as pd
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Relationship Insights", page_icon="❤️", layout="wide")
load_css()
render_sidebar()

header("❤️ Relationship Insights Hub", "How does social media affect our real-world connections?")

df = load_data()

# --- Overview Stats ---
avg_conflicts = df['Conflicts_Over_Social_Media'].mean()
st.metric("Avg Conflicts due to Social Media", f"{avg_conflicts:.1f} per student")

# --- Conflicts vs Usage ---
st.subheader("More Scrolling = More Fighting?")
fig_scatter = px.scatter(
    df,
    x="Avg_Daily_Usage_Hours",
    y="Conflicts_Over_Social_Media",
    color="Relationship_Status",
    size="Addicted_Score",
    title="Conflicts vs. Daily Usage (Colored by Relationship Status)",
    opacity=0.7
)
st.plotly_chart(fig_scatter, use_container_width=True, theme=None)

# --- Relationship Status Breakdown ---
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Who uses Social Media the most?")
    rel_usage = df.groupby('Relationship_Status')['Avg_Daily_Usage_Hours'].mean().reset_index().sort_values(by='Avg_Daily_Usage_Hours', ascending=False)
    
    fig_bar = px.bar(
        rel_usage,
        x='Relationship_Status',
        y='Avg_Daily_Usage_Hours',
        color='Relationship_Status',
        title="Avg Usage by Relationship Status"
    )
    st.plotly_chart(fig_bar, use_container_width=True, theme=None)

with col2:
    st.subheader("Who has the most conflicts?")
    rel_conflicts = df.groupby('Relationship_Status')['Conflicts_Over_Social_Media'].mean().reset_index().sort_values(by='Conflicts_Over_Social_Media', ascending=False)
    
    fig_bar_conf = px.bar(
        rel_conflicts,
        x='Relationship_Status',
        y='Conflicts_Over_Social_Media',
        color='Relationship_Status',
        title="Avg Conflicts by Relationship Status"
    )
    st.plotly_chart(fig_bar_conf, use_container_width=True, theme=None)

# --- Platform Impact on Relationships ---
st.markdown("---")
st.subheader("Which App Causes the Most Drama?")
platform_conflicts = df.groupby('Most_Used_Platform')['Conflicts_Over_Social_Media'].mean().reset_index().sort_values(by='Conflicts_Over_Social_Media', ascending=False)

fig_platform = px.bar(
    platform_conflicts,
    x='Most_Used_Platform',
    y='Conflicts_Over_Social_Media',
    color='Conflicts_Over_Social_Media',
    color_continuous_scale='Reds',
    title="Average Conflicts per Platform"
)
st.plotly_chart(fig_platform, use_container_width=True, theme=None)

# --- AI Relationship Prediction ---
st.markdown("---")
st.subheader("🤖 AI Relationship Risk Predictor")
st.markdown("Will social media cause drama in your relationship? Let's predict.")

# Train Model on the fly (lightweight)
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# Prepare data
le_rel = LabelEncoder()
df['Rel_Code'] = le_rel.fit_transform(df['Relationship_Status'])

X_rel = df[['Avg_Daily_Usage_Hours', 'Addicted_Score', 'Rel_Code']]
y_rel = df['Conflicts_Over_Social_Media']

model_rel = RandomForestRegressor(n_estimators=50, random_state=42)
model_rel.fit(X_rel, y_rel)

c1, c2 = st.columns(2)
with c1:
    u_input = st.slider("Daily Social Media Usage (Hours)", 0.0, 15.0, 4.0, key="rel_usage", help="Time spent on social media apps per day")
    st.caption("ℹ️ **Note:** Enter the total hours you spend on social media daily.")
    
    a_input = st.slider("Social Media Addiction Level (1-5)", 1, 5, 2, key="rel_addict", help="1 = Low, 5 = High/Dependent")
    st.caption("ℹ️ **Note:** 1 = No addiction, 5 = Highly addicted/dependent.")
    
    r_input = st.selectbox("Relationship Status", le_rel.classes_, key="rel_status")

with c2:
    if st.button("Predict Conflict Risk"):
        r_code = le_rel.transform([r_input])[0]
        pred_conflicts = model_rel.predict([[u_input, a_input, r_code]])[0]
        
        st.metric("Predicted Conflicts/Month", f"{pred_conflicts:.1f}")
        
        if pred_conflicts < 2:
            st.success("✅ **Low Risk**: Your usage is unlikely to cause major issues.")
        elif pred_conflicts < 5:
            st.warning("⚠️ **Moderate Risk**: Expect some disagreements.")
        else:
            st.error("🚨 **High Risk**: High potential for conflict. Communication is key!")
