# 🧠 Digital Health Platform

**Your Mental Health & Connection Network**
**Direct link - https://digitalhealthplatform.netlify.app/**
The Digital Health Platform is an interactive Streamlit application designed to analyze, visualize, and predict the impact of social media usage on mental health, academic performance, and relationships. Powered by Machine Learning and interactive Plotly visualizations.

---

## 🚀 Features

*   **🌍 Global Trends**: Visualize social media addiction hotspots on an interactive world map.
*   **📊 Analytics Dashboard**: Deep dive into correlations between screen time, sleep, and well-being.
*   **🤖 AI Personal Assessment**: Take a quiz and get a personalized risk score using a Random Forest model.
*   **🎓 Academic Predictor**: Predict whether your digital habits are likely to affect your grades.
*   **❤️ Relationship Insights Hub**: Analyze how social media impacts real-world connections and conflict.
*   **🔮 Future Forecaster**: Simulate your mental health trajectory over the next 12 months based on current habits.

---

## 🛠️ Installation

1.  **Clone or Download** this repository.
2.  **Install Dependencies**:
    Ensure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```

---

## ▶️ Usage

Run the application using Streamlit:

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`.

---

## 📂 Project Structure

*   `app.py`: Main entry point and hero section.
*   `pages/`: Contains the individual pages of the application.
*   `utils/`: Helper scripts for data loading (`data_loader.py`) and styling (`style.py`).
*   `social_media_addiction.csv`: The dataset used for analysis and training models.
*   `pstudy.md`: **Want to master this codebase?** Read this file for a fun, deep dive into how everything works!

---

## 🎨 Customization

*   **Theme**: Toggle between Light and Dark mode using the button in the top right corner.
*   **Data**: You can replace `social_media_addiction.csv` with your own dataset if it follows the same schema.

---

**Built with ❤️ using Streamlit, Plotly, and Scikit-Learn.**
