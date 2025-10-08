"""
CSS Styles Module

This module contains all custom CSS styles for the Standardize AI application.
It provides consistent styling across all components and pages.
"""

def get_header_styles():
    """Get CSS styles specifically for the header component."""
    return """
    <style>
    /* Header container with gradient background */
    .header-container {
        background: linear-gradient(135deg, #1fa2ff, #12d8fa, #a6ffcb);
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        border: 1px solid #12d8fa;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    /* Header left section */
    .header-left {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    /* Header logo styling */
    .header-left img {
        height: 37px;
        width: 160px;
        filter: none;
    }
    
    .header-logo:hover {
        transform: scale(1.05);
    }
    
    /* Header title container */
    .header-title-container {
        display: flex;
        flex-direction: column;
        gap: 0.25rem;
    }
    
    /* Header title styling */
    .header-title {
        color: white;
        margin: 0;
        font-size: 1.8rem;
        font-weight: 700;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        line-height: 1.2;
    }
    
    .header-subtitle {
        color: rgba(255,255,255,0.9);
        margin: 0;
        font-size: 0.9rem;
        font-weight: 500;
        text-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }
    
    
    /* Responsive design */
    @media (max-width: 768px) {
        .header-container {
            flex-direction: column;
            gap: 1rem;
            text-align: center;
        }
        
        .header-title {
            font-size: 1.4rem;
        }
        
        .header-subtitle {
            font-size: 0.8rem;
        }
    }
    </style>
    """

def get_landing_page_styles():
    """Get CSS styles for the landing page."""
    return """
    <style>
    .welcome-container {
        text-align: center;
        padding: 3rem 0;
        background: transparent;
        margin-bottom: 2rem;
    }
    
    .welcome-title {
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
        color: #1a365d;
        background: linear-gradient(135deg, #1fa2ff, #12d8fa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
    }
    
    .welcome-subtitle {
        font-size: 1.3rem;
        color: #2d3748;
        margin-bottom: 0;
        font-weight: 500;
        opacity: 0.8;
    }
    
    .main-description {
        background-color: transparent;
        padding: 0;
        margin: 3rem 0;
        border: none;
        box-shadow: none;
    }
    
    .description-content {
        max-width: 900px;
        margin: 0 auto;
        text-align: center;
        padding: 0 2rem;
    }
    
    .description-text {
        font-size: 1.1rem;
        line-height: 1.7;
        color: #4a5568;
        margin: 0;
        font-weight: 400;
        background: rgba(255, 255, 255, 0.7);
        padding: 2rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
    }
    
    .button-container {
        text-align: center;
        margin: 3rem 0;
        padding: 1rem;
    }
    
    .button-wrapper {
        display: inline-block;
    }
    
    .dashboard-btn {
        background: linear-gradient(135deg, #1fa2ff 0%, #12d8fa 50%, #a6ffcb 100%);
        color: #1a365d;
        border: none;
        border-radius: 50px;
        padding: 1rem 2.5rem;
        font-size: 1.1rem;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(31, 162, 255, 0.3);
        display: flex;
        align-items: center;
        justify-content: center;
        min-width: 200px;
    }
    
    .dashboard-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(31, 162, 255, 0.5);
        background: linear-gradient(135deg, #0d8ae6 0%, #0bc4e2 50%, #8effb8 100%);
        color: #1a2035;
    }
    
    .dashboard-btn:active {
        transform: translateY(-1px);
        box-shadow: 0 4px 15px rgba(31, 162, 255, 0.4);
    }
    
    .btn-text {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        letter-spacing: 0.5px;
    }
    
    /* Enhanced Streamlit button styling */
    .stButton > button {
        background: linear-gradient(135deg, #1fa2ff 0%, #12d8fa 50%, #a6ffcb 100%) !important;
        color: #1a365d !important;
        border: none !important;
        border-radius: 50px !important;
        padding: 1rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(31, 162, 255, 0.3) !important;
        min-height: 60px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(31, 162, 255, 0.5) !important;
        background: linear-gradient(135deg, #0d8ae6 0%, #0bc4e2 50%, #8effb8 100%) !important;
        color: #1a2035 !important;
    }
    </style>
    """

def get_dashboard_styles():
    """Get CSS styles for the dashboard page."""
    return """
    <style>
    .dashboard-header {
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 2rem;
    }
    
    .dashboard-header h1 {
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    
    .dashboard-header p {
        color: #666;
        font-size: 1.1rem;
    }
    
    .metric-container {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    
    .chart-container {
        background-color: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    </style>
    """

def get_about_page_styles():
    """Get CSS styles for the about page."""
    return """
    <style>
    .about-header {
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 2rem;
    }
    
    .about-header h1 {
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    
    .about-header p {
        color: #666;
        font-size: 1.1rem;
    }
    
    .info-section {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #1f77b4;
    }
    
    .info-section h3 {
        color: #1f77b4;
        margin-top: 0;
    }
    
    .status-indicator {
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
        text-align: center;
    }
    
    .status-success {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .status-warning {
        background-color: #fff3cd;
        color: #856404;
        border: 1px solid #ffeaa7;
    }
    
    .status-info {
        background-color: #d1ecf1;
        color: #0c5460;
        border: 1px solid #bee5eb;
    }
    </style>
    """

def get_standardize_page_styles():
    """Get CSS styles specifically for the standardize page."""
    return """
    <style>
    /* Data summary cards styling */
    .data-summary-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(248,249,250,0.95) 100%);
        padding: 1.5rem 1rem;
        border-radius: 12px;
        text-align: center;
        border: 1px solid rgba(31, 162, 255, 0.2);
        box-shadow: 0 4px 12px rgba(31, 162, 255, 0.1);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .data-summary-table {
        background: linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(248,249,250,0.95) 100%);
        padding: 1.5rem 1rem;
        border-radius: 12px;
        text-align: center;
        border: 1px solid rgba(31, 162, 255, 0.2);
        box-shadow: 0 4px 12px rgba(31, 162, 255, 0.1);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .data-summary-table:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(31, 162, 255, 0.15);
    }
    
    .metric-number {
        font-size: 2rem;
        font-weight: 700;
        color: #1fa2ff;
        margin-bottom: 0.5rem;
        text-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }
    
    .metric-text {
        font-size: 0.9rem;
        color: #4a5568;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Patient cards styling */
    .patient-table {
        background: rgba(255, 255, 255, 0.8);
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
        border-left: 4px solid #1fa2ff;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .patient-table:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .patient-table-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .patient-table-header h4 {
        margin: 0;
        color: #2d3748;
        font-size: 1.1rem;
        font-weight: 600;
    }
    
    .patient-id {
        background: rgba(31, 162, 255, 0.1);
        color: #1fa2ff;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-size: 0.8rem;
        font-weight: 600;
        border: 1px solid rgba(31, 162, 255, 0.2);
    }
    
    /* Standardize page header styling */
    .standardize-header {
        background: linear-gradient(135deg, #1fa2ff, #12d8fa);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(31, 162, 255, 0.3);
    }
    
    .standardize-header h1 {
        color: white;
        margin: 0 0 0.5rem 0;
        font-size: 2.2rem;
        font-weight: 700;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    
    .standardize-header p {
        color: rgba(255,255,255,0.9);
        margin: 0;
        font-size: 1.1rem;
        font-weight: 500;
        text-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }
    </style>
    """

def get_global_styles():
    """Get global CSS styles for the entire application."""
    return """
    <style>
    .main .stAppViewContainer{
        background-color: #eef9ff;
    }
    /* Global styles */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Hide Streamlit branding and sidebar completely */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Completely hide sidebar */
    section[data-testid="stSidebar"] {
        display: none !important;
    }
    
    /* Hide all sidebar CSS classes */
    .css-1d391kg {display: none !important;}
    .css-1rs6os {display: none !important;}
    .css-17eq0hr {display: none !important;}
    .css-1cypcdb {display: none !important;}
    .css-1v0mbdj {display: none !important;}
    .css-1oe5cao {display: none !important;}
    .css-1lcbmhc {display: none !important;}
    .css-1v3fvcr {display: none !important;}
    
    /* Hide sidebar navigation */
    .stApp > div:first-child > div:first-child > div:first-child {
        display: none !important;
    }
    
    .stApp > div:first-child > div:first-child {
        display: none !important;
    }
    
    /* Hide sidebar toggle button */
    .css-1v0mbdj {display: none !important;}
    
    /* Hide any remaining sidebar elements */
    [data-testid="stSidebar"] {
        display: none !important;
    }
    
    /* Force hide sidebar */
    .stApp > div:first-child {
        display: none !important;
    }
    
    .stApp > div:last-child {
        width: 100% !important;
        margin-left: 0 !important;
    }
    
    /* Ensure main content takes full width */
    .main .block-container {
        max-width: 100% !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #888;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #555;
    }
    
    /* Button hover effects - handled in enhanced section above */
    
    /* Card-like containers */
    .card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    /* Custom header styling */
    .custom-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem 0;
        margin-bottom: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """
