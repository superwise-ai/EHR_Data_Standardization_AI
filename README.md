<div align="left">

<a href="https://superwise.ai/" target="_blank">
<img src="app/assets/superwise_logo.svg" alt="SUPERWISE® Logo" width="350"/></a>

**Powered by SUPERWISE® — Leading Agentic Governance & Operations Solutions**

[![Powered by SUPERWISE®](https://img.shields.io/badge/Powered%20by-SUPERWISE®-0052CC?style=for-the-badge&logo=superuser)](https://superwise.ai)
[![AI Data Standardization](https://img.shields.io/badge/AI%20Data-Standardization-00A86B?style=for-the-badge&logo=ai)](https://superwise.ai)
[![Enterprise Ready](https://img.shields.io/badge/Enterprise-Ready-gold?style=for-the-badge&logo=enterprise)](https://superwise.ai)

</div>

# EHR Data Standardization AI

A modern AI-powered EHR Data Standardization System built with Streamlit, featuring intelligent schema identification and standardization using Superwise AI integration for healthcare data processing.

## What You're Seeing

This demo shows how two AI agents work together to transform messy, unstandardized Electronic Health Record (EHR) data into clean, privacy‑safe, FHIR‑formatted data that can be safely shared or analyzed.

**Step 1 – Schema Identification:**
The first agent reviews only the structure of the incoming dataset—just the field names, not the patient data itself. It automatically detects which fields contain protected health information (PHI/PII) such as names, phone numbers, or addresses and flags them for removal. Date fields are marked for transformation so that only the year is retained, keeping the data HIPAA compliant.

**Step 2 – Data Standardization:**
After sensitive fields are removed, the second agent reformats the cleaned records into the international FHIR (Fast Healthcare Interoperability Resources) standard. This produces a consistent, machine‑readable bundle where patients, encounters, diagnoses, labs, and medications are structured according to modern healthcare data exchange standards.

Together, these steps illustrate how AI can automate HIPAA‑compliant data cleaning and standardization—unlocking the ability to use real‑world health data safely for research, analytics, or interoperability.

## 🏢 **Ready for Business?**

**Transform your healthcare data operations with Superwise AI**: [Get Started with Superwise](https://docs.superwise.ai/docs/introduction-to-superwise) - Enterprise-grade AI governance, risk & compliance solutions for healthcare and other businesses.

## 🚀 Quick Start

### Prerequisites

- **Superwise Account**: Create account and application (see [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md#prerequisites--account-setup))

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ehr_data_standardization_ai
   ```

2. **Set up environment variables**:
   
   **Linux/Mac:**
   ```bash
   cp env.example .env
   ```
   
   **Windows (Command Prompt):**
   ```cmd
   copy env.example .env
   ```
   
   **Windows (PowerShell):**
   ```powershell
   Copy-Item env.example .env
   ```
   
   **All Systems:** Edit the `.env` file with your Superwise Agent credentials (see [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md))

### Option 1: Docker (Recommended)

1. **Prerequisites**: 
   - Install [Docker Desktop](https://www.docker.com/products/docker-desktop/)

2. **Quick Launch**:
   ```bash
   # Build and run
   docker-compose up --build
   
   # Run in background
   docker-compose up -d
   
   # Stop
   docker-compose down
   ```

3. Open your browser and navigate to `http://localhost:9001`

### Option 2: Local Python Installation

1. **Prerequisites**:
   - Python 3.8+ installed

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app/main.py --server.port 9001
   ```

4. Open your browser and navigate to `http://localhost:9001`

## ✨ Features

- **📋 Schema Identification**: AI-powered analysis of EHR data structure and field mapping
- **🔄 Data Standardization**: Automated conversion of EHR data to FHIR-compliant format
- **📊 Field Analysis**: Comprehensive field-by-field analysis with AI recommendations
- **📈 Interactive Dashboard**: Modern, responsive interface with real-time processing
- **🤖 AI Integration**: Superwise AI-powered data processing and standardization
- **📱 Responsive Design**: Clean, professional UI with header-based navigation
- **🔧 Docker Support**: Full containerization for easy deployment

## 📊 Compliance & Monitoring

### **Compliance System**
- **Real-time Compliance Detection**: Automated monitoring of data compliance and standardization rules
- **Compliance Tracking**: Visual compliance status indicators and violation counts
- **Risk Assessment**: Data quality scoring with critical alert prioritization
- **Activity Monitoring**: Compliance violations appear in real-time processing feedback

**Where to Find Compliance:**
- **Standardization Results**: View compliance violations in processing results
- **Field Analysis**: Check individual field compliance status
- **Processing Feedback**: Monitor real-time compliance alerts during data processing
- **AI Recommendations**: Analyze compliance recommendations from Superwise AI

### **Telemetry & Monitoring**
- **Performance Metrics**: Application response times and system health monitoring
- **User Analytics**: Session tracking and user behavior monitoring
- **Logging System**: Comprehensive logging with file and console output
- **Health Checks**: Docker health monitoring with Streamlit health endpoints

**Where to Find Telemetry:**
- **Logs**: Check `logs/` directory for detailed application logs
- **Docker Health**: Monitor container health via `docker-compose ps`
- **Processing Metrics**: View performance metrics in processing results
- **Activity Feed**: Monitor system events and processing activities

## 🏗️ Project Structure

```
ehr_data_standardization_ai/
├── app/
│   ├── components/              # Reusable UI components
│   │   ├── header.py            # Application header with navigation
│   │   ├── landing_page.py      # Landing page component
│   │   ├── standardize.py       # Data standardization component
│   │   └── api_client.py        # Superwise API client
│   ├── config/                  # Configuration settings
│   │   └── settings.py          # Application settings and environment variables
│   ├── utils/                   # Utility functions
│   │   ├── css_styles.py        # Custom CSS styles
│   │   └── logger.py            # Logging utilities
│   ├── assets/                  # Static assets
│   │   ├── superwise_logo.svg   # Superwise logo
│   │   ├── Group 11.svg         # Application icon
│   │   └── ehr_standardization_demo_data.json # Demo EHR data
│   └── main.py                  # Main application entry point
├── synthetic_data/              # Synthetic EHR data files
│   └── ehr_standardization_demo_data.json # Demo data (JSON)
├── tests/                       # Test files
│   ├── __init__.py             # Test package initialization
│   ├── conftest.py             # Pytest fixtures and configuration
│   ├── test_main.py            # Main application tests
│   ├── test_api_client.py      # API client tests
│   └── test_standardize.py     # Standardization component tests
├── docs/                        # Documentation files
│   ├── DOCKER_README.md         # Docker setup guide
│   ├── PROJECT_OVERVIEW.md      # Project architecture overview
│   └── SUPERWISE_AGENT_SETUP_GUIDE.md # Superwise Agent setup guide
├── requirements.txt             # Python dependencies
├── docker-compose.yml          # Docker configuration
├── Dockerfile                  # Docker image definition
├── .flake8                     # Linting configuration
├── pyproject.toml             # Black formatting and pytest configuration
├── env.example                 # Environment variables template
├── LICENSE                     # MIT License file
├── PROJECT_OVERVIEW.md         # Project architecture overview
└── README.md                   # This file
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **AI Integration**: Superwise API
- **Styling**: Custom CSS with Streamlit components
- **Containerization**: Docker & Docker Compose
- **Configuration**: Pydantic settings with environment variables
- **Environment**: Python 3.8+

## 📚 Documentation

For detailed information about specific aspects of the project, please refer to:

- **[Project Overview](PROJECT_OVERVIEW.md)** - Detailed architecture and feature descriptions
- **[Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md)** - AI integration setup and usage

## 🔧 Configuration

### Environment Variables

Copy `env.example` to `.env` and configure:

```bash
# Application Configuration
APP_NAME=Standardize AI
APP_VERSION=1.0.0
APP_PORT=9001
APP_HOST=0.0.0.0

# Logging Configuration
LOG_LEVEL=INFO
LOG_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(message)s

# Development Configuration
DEBUG=False

# API Configuration (Required for AI features)
API_BASE_URL=https://api.superwise.ai/v1/
API_TIMEOUT=60
SUPERWISE_AGENT_ID_1=your_superwise_agent_id_1
SUPERWISE_AGENT_ID_2=your_superwise_agent_id_2

# Security Configuration
SESSION_TIMEOUT=3600
```

**Note**: The Superwise API configuration is required for AI features to work properly.

## 🔒 Data Privacy & Compliance

### **Important Disclaimers**

⚠️ **This application uses SYNTHETIC DUMMY DATA for demonstration purposes only.**

- **No Real Patient Data**: All patient information in this application is artificially generated
- **Educational Purpose**: This is a demonstration/educational project, not a production healthcare system
- **Data Sources**: Patient data comes from `ehr_standardization_demo_data.json`

🚨 **CRITICAL SECURITY LIMITATIONS - NOT PRODUCTION READY:**

- **No Authentication**: Application has no user login or authentication system
- **No Authorization**: No access controls or user permission management
- **No Data Encryption**: Patient data is stored and transmitted without encryption
- **No Session Management**: No secure session handling or user state management
- **No Access Logging**: No audit trails for data access or user activities
- **No Input Validation**: Limited input sanitization and validation
- **No HTTPS Enforcement**: No SSL/TLS encryption for data transmission

**⚠️ DO NOT USE WITH REAL PATIENT DATA - FOR DEMONSTRATION ONLY**

### **HIPAA & PHI Considerations**

**For Production Use:**
- **HIPAA Compliance**: Ensure proper HIPAA compliance before handling real patient data
- **PHI Protection**: Implement proper safeguards for Protected Health Information (PHI)
- **Data Encryption**: Use encryption for data at rest and in transit
- **Access Controls**: Implement proper user authentication and authorization
- **Audit Logging**: Maintain comprehensive audit trails for all data access
- **Business Associate Agreements**: Ensure all third-party services (like Superwise API) have proper BAAs

**Current Implementation:**
- ✅ **Synthetic Data Only**: No real patient data is processed
- ✅ **Local Processing**: Data stays within your local environment
- ✅ **No External Storage**: No data is sent to external databases
- ⚠️ **API Integration**: Superwise API calls may transmit synthetic data (configure accordingly)

### **Security Best Practices**

1. **Environment Variables**: Never commit real API keys or sensitive data
2. **Data Validation**: Implement proper input validation and sanitization
3. **Error Handling**: Avoid exposing sensitive information in error messages
4. **Logging**: Be cautious about logging sensitive data
5. **Network Security**: Use HTTPS in production environments

**Note**: This application is for educational/demonstration purposes. For production healthcare applications, consult with legal and compliance experts regarding HIPAA requirements.

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_main.py
```

## 🔍 Code Quality & Linting

### **Docker-Based Linting (Recommended)**

Use Docker for consistent linting across different environments:

```bash
# Check for linting issues
docker-compose run --rm standardize-ai python -m flake8 app/

# Auto-fix formatting issues
docker-compose run --rm standardize-ai python -m black app/

# Check with detailed statistics
docker-compose run --rm standardize-ai python -m flake8 app/ --count --statistics

# Check specific files
docker-compose run --rm standardize-ai python -m flake8 app/components/standardize.py

# Run tests in Docker
docker-compose run --rm standardize-ai python -m pytest
```

### **Local Linting (Alternative)**

If you prefer to run linting locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Check for linting issues
python -m flake8 app/

# Auto-fix formatting issues
python -m black app/

# Run tests
python -m pytest
```

### **Common Linting Issues**

- **E501**: Line too long (>79 characters)
- **W293**: Blank line contains whitespace
- **F401**: Unused imports
- **E402**: Module level import not at top of file
- **E722**: Bare except statements

**Note**: Docker-based linting ensures consistency across different environments and is recommended for team development.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Check the [documentation files](#documentation) above
- Review the [Project Overview](PROJECT_OVERVIEW.md) for architecture details
- Consult the [Superwise Agent Setup Guide](docs/SUPERWISE_AGENT_SETUP_GUIDE.md) for AI integration help

## 🚀 Future Enhancements

- Additional data format support (HL7, DICOM)
- User authentication system
- Data export capabilities
- Advanced analytics and reporting
- Real-time data processing
- Batch processing capabilities
- Custom schema validation rules
- Integration with additional AI models