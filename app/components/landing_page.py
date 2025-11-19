"""
Landing Page Component

This component renders the landing page with welcome message,
project description, and navigation to dashboard.
"""

import streamlit as st
from utils.css_styles import get_landing_page_styles


def render_landing_page():
    """Render the landing page."""
    # Apply custom CSS
    st.markdown(get_landing_page_styles(), unsafe_allow_html=True)

    # Main content container
    with st.container():
        # Welcome section
        st.markdown(
            """
            <div class="welcome-container">
                <h1 class="welcome-title">Welcome to EHR Data Standardization AI</h1>
                <p class="welcome-subtitle">Transform messy EHR data into trusted insights.</p>
            </div>
        """,
            unsafe_allow_html=True,
        )

        # Main description section
        st.markdown(
            """
            <div class="main-description">
                <div class="description-content">
                    <p class="description-text">
                        EHR Data Standardization AI is an intelligent platform powered by Superwise AI that helps healthcare organizations automatically analyze, identify, and standardize EHR data schemas across diverse datasets. Whether working with patient records, medical data, or clinical logs, our platform ensures that your EHR data is clean, compliant, and ready for FHIR conversion and downstream analytics.
                    </p>
                </div>
            </div>
        """,
            unsafe_allow_html=True,
        )

        # Navigation buttons
        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            if st.button(
                "Let's start schema standardization",
                key="cta_standardize",
                use_container_width=True,
            ):
                st.session_state.current_page = "standardize"
                st.rerun()
