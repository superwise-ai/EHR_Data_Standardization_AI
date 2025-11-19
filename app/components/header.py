"""
Header Component for EHR Data Standardization AI

This component creates the main header with logo and title.
"""

import streamlit as st
import base64

# Import global logging
from utils.logger import setup_logger
from utils.css_styles import get_header_styles

# Read and encode image as base64
with open("app/assets/superwise_logo.svg", "rb") as f:
    data = f.read()
encoded = base64.b64encode(data).decode()

logger = setup_logger(__name__)


def create_header():
    """
    Creates the main header component with logo and navigation.

    Returns:
        None: Renders the header directly to the Streamlit app
    """
    logger.info("📋 Creating application header")

    # Load header CSS styles
    st.markdown(get_header_styles(), unsafe_allow_html=True)

    # Create simple header container (same for all pages)
    st.markdown(
        f"""
    <div class="header-container">
        <div class="header-left">
            <img src="data:image/svg+xml;base64,{encoded}" alt="SUPERWISE Logo" class="header-logo">
            <div class="header-title-container">
                <h1 class="header-title">EHR Data Standardization AI</h1>
                <p class="header-subtitle">Powered by Superwise®</p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_header():
    """Wrapper function to maintain compatibility."""
    create_header()
