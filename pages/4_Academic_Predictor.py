import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from utils.data_loader import load_data
from utils.style import load_css, header, render_sidebar

st.set_page_config(page_title="Academic Predictor", page_icon="🎓", layout="wide")
load_css()
render_sidebar()

header("🎓 Academic Performance Predictor", "Will Social Media Affect Your Grades?")

df = load_data()

# --- Model Training ---
@st.cache_resource
def train_academic_model(data):
    # Preprocessing
    le_gender = LabelEncoder()
    le_platform = LabelEncoder()
    
    # Target: Affects_Academic_Performance (Yes/No)
    # We need to ensure it's binary for classification
    
    X = data[['Avg_Daily_Usage_Hours', 'Sleep_Hours_Per_Night', 'Addicted_Score', 'Mental_Health_Score']]
    y = data['Affects_Academic_Performance']
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    return model

model = train_academic_model(df)

# --- Feature Importance (Educational) ---
st.subheader("What impacts grades the most?")
importances = model.feature_importances_
feature_names = ['Avg_Daily_Usage_Hours', 'Sleep_Hours_Per_Night', 'Addicted_Score', 'Mental_Health_Score']
feat_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances}).sort_values(by='Importance', ascending=False)

fig = px.bar(feat_df, x='Importance', y='Feature', orientation='h', title="Feature Importance Analysis")
st.plotly_chart(fig, use_container_width=True, theme=None)

# --- Prediction Form ---
st.markdown("---")
st.subheader("Predict Your Risk")

c1, c2 = st.columns(2)
with c1:
    usage = st.slider("Daily Social Media Usage (Hours)", 0.0, 20.0, 5.0, help="Time spent on phone/apps (Instagram, TikTok, etc.)")
    st.caption("ℹ️ **Note:** Count your time scrolling on the phone. Do **not** include time spent reading books or studying.")
    addiction = st.slider("Self-Perceived Addiction (1-5)", 1, 5, 3, help="Rate your addiction level: 1 = Not Addicted, 5 = Highly Addicted")
    st.caption("ℹ️ **Note:** 1 means you have full control, while 5 means you feel dependent on social media.")
with c2:
    sleep = st.slider("Sleep Hours (Per Day)", 0.0, 12.0, 7.0, help="Average number of hours you sleep each night")
    st.caption("ℹ️ **Note:** Enter your average daily sleep duration.")
    mental = st.slider("Mental Health Score (1-10)", 1, 10, 7, help="Rate your mental well-being: 1 = Very Poor, 10 = Excellent")
    st.caption("ℹ️ **Note:** 1 indicates severe stress/anxiety, while 10 indicates excellent mental state.")

if st.button("Predict Academic Impact"):
    input_data = pd.DataFrame({
        'Avg_Daily_Usage_Hours': [usage],
        'Sleep_Hours_Per_Night': [sleep],
        'Addicted_Score': [addiction],
        'Mental_Health_Score': [mental]
    })
    
    prediction = model.predict(input_data)[0]
    probs = model.predict_proba(input_data)[0]
    
    # Assuming classes are ['No', 'Yes'] or similar. Let's check probability of 'Yes'
    # We need to know the class order. 
    class_labels = model.classes_
    
    st.markdown("### Prediction Result")
    if prediction == 'Yes':
        st.error(f"🚨 **High Risk**: The model predicts that your habits are LIKELY to negatively affect your grades.")
    else:
        st.success(f"✅ **Low Risk**: The model predicts that your habits are UNLIKELY to negatively affect your grades.")
        
    st.write(f"Confidence: **{max(probs)*100:.1f}%**")
