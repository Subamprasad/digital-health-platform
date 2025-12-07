import streamlit as st
import pandas as pd
import numpy as np
import time
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Am I Addicted?", page_icon="🤖", layout="wide")
load_css()
render_sidebar()

header("🤖 AI Addiction Assessment", "Discover Your Risk Level")

df = load_data()

# --- Model Training (Classifier) ---
@st.cache_resource
def train_risk_model(data):
    # Create Risk Classes based on Addiction Score
    def classify(score):
        if score <= 2: return 'Low Risk'
        elif score == 3: return 'Moderate Risk'
        else: return 'High Risk'
    
    data['Risk_Level'] = data['Addicted_Score'].apply(classify)
    
    le_gender = LabelEncoder()
    le_platform = LabelEncoder()
    le_relationship = LabelEncoder()
    
    X = data[['Age', 'Gender', 'Avg_Daily_Usage_Hours', 'Most_Used_Platform', 'Sleep_Hours_Per_Night', 'Relationship_Status']]
    y = data['Risk_Level']
    
    X = X.copy()
    X['Gender'] = le_gender.fit_transform(X['Gender'])
    X['Most_Used_Platform'] = le_platform.fit_transform(X['Most_Used_Platform'])
    X['Relationship_Status'] = le_relationship.fit_transform(X['Relationship_Status'])
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    return model, le_gender, le_platform, le_relationship

model, le_gender, le_platform, le_relationship = train_risk_model(df)

# --- Premium User Input Form ---
col_main, col_vis = st.columns([1, 1])

with col_main:
    st.markdown("### 📝 Your Digital Habits")
    
    with st.container():
        age = st.slider("🎂 Age", 13, 60, 20)
        c1, c2 = st.columns(2)
        with c1:
            gender = st.selectbox("👤 Gender", le_gender.classes_)
            platform = st.selectbox("📲 Most Used Platform", le_platform.classes_)
        with c2:
            relationship = st.selectbox("❤️ Relationship Status", le_relationship.classes_)
            sleep = st.slider("😴 Sleep (Hours)", 0.0, 12.0, 7.0, 0.5)
        
        usage = st.slider("📱 Avg Daily Social Media Usage (Hours)", 0.0, 24.0, 3.0, 0.5, help="Time spent on social media apps per day")
        st.caption("ℹ️ **Note:** Enter the total hours you spend on social media apps (Instagram, TikTok, etc.) daily.")
    
    st.markdown("---")
    submitted = st.button("🚀 Analyze My Risk Level")

with col_vis:
    if submitted:
        # Simulation of AI processing
        with st.spinner("🤖 AI is analyzing your patterns..."):
            time.sleep(1.5) # Fake delay for effect
            
        # Prepare input
        input_data = pd.DataFrame({
            'Age': [age],
            'Gender': [gender],
            'Avg_Daily_Usage_Hours': [usage],
            'Most_Used_Platform': [platform],
            'Sleep_Hours_Per_Night': [sleep],
            'Relationship_Status': [relationship]
        })
        
        # Encode
        input_data['Gender'] = le_gender.transform(input_data['Gender'])
        input_data['Most_Used_Platform'] = le_platform.transform(input_data['Most_Used_Platform'])
        input_data['Relationship_Status'] = le_relationship.transform(input_data['Relationship_Status'])
        
        # Predict
        prediction = model.predict(input_data)[0]
        probs = model.predict_proba(input_data)[0]
        
        # Map prediction to value for Gauge
        risk_map = {'Low Risk': 1, 'Moderate Risk': 2, 'High Risk': 3}
        risk_val = risk_map[prediction]
        
        # Gauge Chart
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = risk_val,
            title = {'text': f"<b>{prediction}</b>", 'font': {'size': 24}},
            gauge = {
                'axis': {'range': [0, 4], 'tickwidth': 0, 'tickcolor': "rgba(0,0,0,0)"},
                'bar': {'color': "rgba(0,0,0,0)"}, # Hide default bar
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 1.5], 'color': "#00CC96"}, # Green
                    {'range': [1.5, 2.5], 'color': "#FFA15A"}, # Orange
                    {'range': [2.5, 4], 'color': "#EF553B"}], # Red
                'threshold': {
                    'line': {'color': "white", 'width': 4},
                    'thickness': 0.75,
                    'value': risk_val
                }
            }
        ))
        
        fig.update_layout(
            paper_bgcolor = "rgba(0,0,0,0)", 
            # font = {'color': "white", 'family': "Inter"},
            margin = dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig, use_container_width=True, theme=None)
        
        # Detailed Feedback
        if prediction == 'Low Risk':
            st.success("🌟 **Great Job!**\n\nYou have a healthy relationship with social media. Keep maintaining this balance!")
        elif prediction == 'Moderate Risk':
            st.warning("⚠️ **Caution Needed**\n\nYou are showing signs of dependency. Consider setting app limits or taking a digital detox on weekends.")
        else:
            st.error("🚨 **High Risk Detected**\n\nYour habits indicate a strong addiction. This may be affecting your mental health and sleep. Please consider seeking professional advice or strictly limiting usage.")
            
    else:
        # Placeholder
        st.markdown("""
        <div style="text-align: center; padding: 50px; color: #666;">
            <h3>👈 Ready to find out?</h3>
            <p>Fill in your details and let our AI assess your digital wellness.</p>
        </div>
        """, unsafe_allow_html=True)
