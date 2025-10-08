"""
Standardize AI - Main Application Entry Point

This is the main entry point for the Standardize AI Streamlit application.
It handles page routing and application initialization.
"""

import streamlit as st
import sys
import os
from pathlib import Path

# Add the app directory to the Python path
app_dir = Path(__file__).parent
sys.path.append(str(app_dir))

# Import application components
from components.header import render_header
from components.landing_page import render_landing_page
from components.standardize import render_standardize
from config.settings import AppConfig
from utils.logger import setup_logger
from utils.css_styles import get_global_styles

# Initialize configuration and logger
config = AppConfig()
logger = setup_logger(__name__)

# Configure Streamlit page
st.set_page_config(
    page_title=config.APP_NAME,
    page_icon="app/assets/Group 11.svg",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def main():
    """Main application function."""
    try:
        # Apply global CSS styles
        st.markdown(get_global_styles(), unsafe_allow_html=True)
        
        # Initialize session state
        if 'current_page' not in st.session_state:
            st.session_state.current_page = 'landing'
        
        # Render header (always visible)
        render_header()
        
        # Route to appropriate page based on session state
        if st.session_state.current_page == 'landing':
            render_landing_page()
        elif st.session_state.current_page == 'standardize':
            render_standardize()
        else:
            # Default to landing page
            st.session_state.current_page = 'landing'
            render_landing_page()
            
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        st.error("An error occurred. Please refresh the page.")
        st.stop()

if __name__ == "__main__":
    main()
