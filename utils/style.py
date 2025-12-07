import streamlit as st

def theme_manager():
    # Initialize theme in session state
    if 'theme' not in st.session_state:
        st.session_state.theme = 'Dark'

    # Define Colors based on Theme
    if st.session_state.theme == 'Dark':
        bg_color = "#0e1117"
        sec_bg_color = "#262730"
        text_color = "#FFFFFF" # Pure White for maximum contrast
        card_border = "rgba(255, 255, 255, 0.2)"
        btn_gradient = "linear-gradient(90deg, #4B7BFF 0%, #914DFF 100%)" # Blue-Purple for Dark Mode
        plotly_template = "plotly_dark"
    else:
        bg_color = "#FFFFFF"
        sec_bg_color = "#F0F2F6"
        text_color = "#31333F"
        card_border = "rgba(49, 51, 63, 0.2)"
        btn_gradient = "linear-gradient(90deg, #FF4B4B 0%, #FF914D 100%)" # Red-Orange for Light Mode
        plotly_template = "plotly_white"
    
    # Set Plotly Template
    try:
        import plotly.io as pio
        pio.templates.default = plotly_template
    except ImportError:
        pass

    # Inject CSS with Variables FIRST
    st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        
        :root {{
            --primary-color: #FF4B4B;
            --background-color: {bg_color};
            --secondary-background-color: {sec_bg_color};
            --text-color: {text_color};
            --font: 'Inter', sans-serif;
        }}
        
        /* Force Theme Colors */
        .stApp {{
            background-color: var(--background-color);
            color: var(--text-color);
        }}
        
        /* Global Font */
        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
            color: var(--text-color);
        }}
        
        /* Headings */
        h1, h2, h3, h4, h5, h6 {{
            font-weight: 800;
            color: var(--text-color) !important;
        }}

        /* Sidebar Navigation & Text Visibility */
        [data-testid="stSidebarNav"] {{
            color: var(--text-color) !important;
        }}
        [data-testid="stSidebarNav"] span {{
            color: var(--text-color) !important;
            font-weight: 500;
        }}
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, 
        [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] div {{
            color: var(--text-color) !important;
        }}
        
        /* Fix Sidebar Info Box */
        [data-testid="stSidebar"] .stAlert {{
            background-color: #1E2130 !important;
            color: #FFFFFF !important;
            border: 1px solid rgba(255,255,255,0.1);
        }}
        [data-testid="stSidebar"] .stAlert p {{
            color: #FFFFFF !important;
        }}

        /* Metrics */
        .stMetric {{
            background-color: var(--secondary-background-color);
            padding: 15px;
            border-radius: 10px;
            border: 1px solid {card_border};
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }}
        
        [data-testid="stMetricValue"] {{
            color: var(--text-color) !important;
        }}
        
        [data-testid="stMetricLabel"] {{
            color: var(--text-color) !important;
            opacity: 0.8;
        }}
        
        /* Buttons */
        .stButton>button, div[data-testid="stButton"] > button {{
            width: 100%;
            background: {btn_gradient} !important;
            color: white !important;
            font-weight: 600;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            transition: all 0.3s ease;
        }}
        .stButton>button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0, 0.3);
            color: white !important;
        }}
        .custom-card {{
            background-color: var(--secondary-background-color);
            padding: 20px;
            border-radius: 10px;
            border: 1px solid {card_border};
            color: var(--text-color);
        }}
        
        /* Inputs */
        .stTextInput>div>div>input, .stSelectbox>div>div>div {{
            color: var(--text-color);
            background-color: var(--secondary-background-color);
        }}
        
        /* Ensure labels for inputs are visible */
        .stSelectbox label, .stSlider label, .stTextInput label {{
            color: var(--text-color) !important;
        }}
        
        /* Sidebar Background Override */
        [data-testid="stSidebar"] {{
            background-color: var(--secondary-background-color);
        }}

        /* Remove Top White Bar (Header) & Padding */
        [data-testid="stHeader"] {{
            background-color: rgba(0,0,0,0); /* Transparent to show app bg */
            color: var(--text-color);
        }}
        
        .block-container {{
            padding-top: 1rem; /* Reduce top padding */
        }}
        
        /* Hide the decoration bar if needed */
        header[data-testid="stHeader"] {{
            z-index: 1;
        }}
        
        </style>
    """, unsafe_allow_html=True)

    # Theme Toggle - Top Right Corner
    # Using columns to position the button
    col_spacer, col_toggle = st.columns([6, 1])
    with col_toggle:
        current_theme = st.session_state.theme
        # Icon changes based on NEXT state
        btn_icon = "☀️" if current_theme == 'Dark' else "🌙"
        btn_label = "Light" if current_theme == 'Dark' else "Dark"
        
        # Unique key based on theme to prevent state issues
        if st.button(f"{btn_icon} {btn_label}", key=f"theme_btn_{current_theme}", help="Switch Theme"):
            st.session_state.theme = 'Light' if current_theme == 'Dark' else 'Dark'
            st.rerun()

# Backward compatibility alias
load_css = theme_manager

def header(title, subtitle=None):
    st.markdown(f"<h1 style='text-align: center; margin-bottom: 0; color: var(--text-color);'>{title}</h1>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<p style='text-align: center; opacity: 0.7; margin-top: 5px; color: var(--text-color);'>{subtitle}</p>", unsafe_allow_html=True)
    st.markdown("---")

def render_sidebar():
    """Renders the consistent sidebar content across all pages."""
    with st.sidebar:
        st.title("🧠 Digital Health Platform")
        st.info("Exploring the impact of social media on mental health, academics, and relationships.")
        st.markdown("---")
        st.markdown("**Navigation Tips:**\nSelect a page above to dive deep into specific insights.")
