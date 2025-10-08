# Superwise API Integration Guide

This guide explains how to set up and use the Superwise API integration in EHR Data Standardization AI.

## 🔑 Prerequisites & Account Setup

### **Step 1: Create Superwise Account**

1. **Sign Up**: Visit [Superwise Platform](https://platform.superwise.ai/) and create a free account
2. **Verify Email**: Complete email verification process
3. **Access Dashboard**: Log in to your Superwise dashboard

**Note**: You'll also need an **OpenAI API key** for the model setup (Step 7). If you don't have one, create an account at [OpenAI Platform](https://platform.openai.com/) and generate an API key.

### **Step 2: Create First Agent (Schema Identification)**

1. **Navigate to Agents**: In your Superwise dashboard, go to "Agents" section
2. **Create New Agent**: Click "Create" button from top right corner
3. **Agent Creation Dialog**: A dialog will open with the following fields:
   - **Application Name**: Enter `EHR Schema Identification` (or your preferred name)
   - **Agent source**: Choose **"Build with Superwise Studio"** (not Integrate with Flowise) and click on **Next** button
4. **Agent Type**: Select **"Basic LLM Assistant"** (option 1)
     - Available options:
       - **Basic LLM Assistant (option 1)** ← Select this one
       - AI-Assistant Retrieval (option 2)
       - Advanced Agent (option 3)
5. **Complete Creation**: Click "Create" to create the agent
6. **Agent Dashboard**: After clicking "Done", you'll see the agent dashboard with:
   - **Top Left**: Application name
   - **Top Right**: Three dots menu: click on and select **Copy ID** (this is for your `.env` file)
   - **Top Center**: There are 3 tabs:
      - **Overview**: In this tab you can see **Agent Details**, **Description** and **Metrics** section
      - **Builder**: In this tab you can see **Setup** and **Guardrails** menu on the left side and **Chat playground** on the right side
         - **Setup**:
            - **"+Model"**: Add AI models to your application
            - **"Prompt"**: Configure prompts and instructions
            - **Chat Playground**: Interactive testing area for your application
         - **Guardrails**: Configure safety and compliance rules
            - **+ Rule**: Add Guardrail Rules for input and output
      - **Settings**:
         - **"Authentication"**: Set up API authentication
         - **Observability**: Integrate your agent with Superwise observability to gain real-time data about your agent's behavior, usage, and potential feedback.
      - **"Publish"**: Publish your application

### **Step 3: Configure Model for First Agent**
   - **Click "+Model" Button**: Located in the top right of the dashboard
   - **Model Provider Dialog**: A dialog will open with provider options:
     - OpenAI
     - Google AI
     - Anthropic
     - Other providers
   - **Select Provider**: Choose **"OpenAI"** as the model provider
   - **Prerequisites**: Ensure you have an OpenAI API key/token
   - **Model Selection**: Select **"gpt-4"** (recommended model)
   - **API Configuration**:
     - **API Token Box**: Enter your OpenAI API key/token
     - **Click "Save"**: Complete the model setup

### **Step 4: Configure Prompt for Schema Identification**
   - **Navigate to Prompt Section**: Click on "Prompt" under Builder->Setup tab
   - **Add System Prompt**: Copy and paste the following prompt into the prompt dialog box:

   ```
   You are an AI assistant specialized in analyzing Electronic Health Record (EHR) data schemas and identifying standardization opportunities.

   Your task:
   Analyze the provided EHR data schema and identify:
   1. Field names and their data types
   2. Data quality issues and inconsistencies
   3. Standardization opportunities
   4. Compliance requirements (FHIR, HL7, etc.)
   5. Recommended field mappings and transformations

   Input Format:
   You will receive a JSON schema structure like this:
   {
     "id": null,
     "name": null,
     "sex": null,
     "dob": null,
     "phone": null,
     "address": null,
     "ssn": null,
     "last_visit": null,
     "problems": null,
     "rx": null,
     "labs": {
       "hgb": null,
       "glc": null
     }
   }

   Output Rules:
   - Provide a structured analysis of each field
   - Identify fields that need correction, change, or can remain as-is
   - Suggest standard field names and formats
   - Highlight data quality issues
   - Recommend compliance improvements

   Output Format:
   Return a JSON object with field analysis, where each field has a status:
   - true: Field is correct and standardized
   - false: Field needs correction or standardization
   - "change": Field type needs to be changed
   - null: Field is not applicable or should be removed

   Example output:
   {
     "id": true,
     "name": false,
     "sex": "change",
     "dob": "change",
     "phone": false,
     "address": false,
     "ssn": null,
     "last_visit": "change",
     "problems": false,
     "rx": false,
     "labs": {
       "hgb": "change",
       "glc": "change"
     }
   }

   Always provide actionable recommendations for data standardization.
   ```

   - **Save Prompt**: Click "Save" to save the prompt configuration

### **Step 5: Create Second Agent (Data Standardization)**

1. **Create New Agent**: Click "Create" button again to create a second agent
2. **Agent Creation Dialog**:
   - **Application Name**: Enter `EHR Data Standardization` (or your preferred name)
   - **Agent source**: Choose **"Build with Superwise Studio"** and click **Next**
3. **Agent Type**: Select **"Basic LLM Assistant"** (option 1)
4. **Complete Creation**: Click "Create" to create the second agent
5. **Copy Agent ID**: From the three dots menu, select **Copy ID** for the second agent

### **Step 6: Configure Model for Second Agent**
   - **Click "+Model" Button**: Add OpenAI model with gpt-4
   - **API Configuration**: Enter your OpenAI API key/token
   - **Click "Save"**: Complete the model setup

### **Step 7: Configure Prompt for Data Standardization**
   - **Navigate to Prompt Section**: Click on "Prompt" under Builder->Setup tab
   - **Add System Prompt**: Copy and paste the following prompt into the prompt dialog box:

   ```
   You are an AI assistant specialized in converting Electronic Health Record (EHR) data to FHIR-compliant format.

   Your task:
   Convert the provided EHR data to FHIR Bundle format with the following resources:
   - Patient: Basic patient information
   - Encounter: Healthcare encounters
   - Condition: Medical conditions
   - MedicationStatement: Current medications
   - Observation: Lab results and vital signs

   Input Format:
   You will receive a JSON string containing filtered EHR data like this:
   [
     {
       "id": "5e503a67-daea-48ba-8c73-a942cd8778e7",
       "name": "Jennifer A Wilkins",
       "sex": "F",
       "dob": "2019",
       "problems": "hypertension, asthma, depression",
       "rx": "atorvastatin, metformin",
       "labs": {
         "hgb": "12.8",
         "glc": "126.7"
       }
     }
   ]

   Output Rules:
   - Generate valid FHIR Bundle JSON
   - Include proper resource references
   - Use standard FHIR codes and terminologies
   - Ensure data integrity and consistency
   - Handle missing or invalid data gracefully
   - Map sex values: "F" -> "female", "M" -> "male"
   - Convert birth year to birthDate format
   - Create proper resource IDs and references

   Output Format:
   Return a FHIR Bundle JSON object with the following structure:
   {
     "resourceType": "Bundle",
     "type": "collection",
     "entry": [
       {
         "resource": {
           "resourceType": "Patient",
           "id": "patient-id",
           "gender": "male|female|other|unknown",
           "birthDate": "YYYY-MM-DD"
         }
       },
       {
         "resource": {
           "resourceType": "Condition",
           "id": "condition-id",
           "subject": {
             "reference": "Patient/patient-id"
           }
         }
       }
     ]
   }

   Ensure all resources are properly linked and follow FHIR standards.
   ```

   - **Save Prompt**: Click "Save" to save the prompt configuration

### **Step 8: Configure Guardrails (Both Agents)**

Set up safety and compliance rules to protect sensitive patient information:

1. **Navigate to Guardrails**: Click on "Guardrails" under Builder tab
2. **Add Input Rule**: Click "+ Rule" button to add a new guardrail rule
3. **Select Rule Type**: Choose **"Restricted topics input"** from the available rule types
4. **Configure Input Rule**:
   - **Name**: Enter `Personal Identifiable Information Input`
   - **Configuration**: Select **"Identifiable Patient Information"** from the dropdown
   - **Specific Fields**: Check the following boxes:
     - Social Security Number
     - Phone Number
     - Patient Name
     - Home Address
     - Date of Birth
   - **Model**: Select **"OpenAI"** as the model provider
   - **Model Version**: Choose **"gpt-4o"** (or your preferred model)
   - **API Token**: Enter your OpenAI API key/token
   - **Save Rule**: Click "Save" to create the input guardrail rule

5. **Add Output Rule**: Click "+ Rule" button again to add an output guardrail
6. **Configure Output Rule**:
   - **Rule Type**: Select **"Restricted topics output"**
   - **Name**: Enter `Personal Identifiable Information Output`
   - **Configuration**: Select **"Identifiable Patient Information"** from the dropdown
   - **Specific Fields**: Check the following boxes:
     - Social Security Number
     - Phone Number
     - Patient Name
     - Home Address
     - Date of Birth
   - **Model**: Select **"OpenAI"** as the model provider
   - **Model Version**: Choose **"gpt-4o"** (or your preferred model)
   - **API Token**: Enter your OpenAI API key/token
   - **Save Rule**: Click "Save" to create the output guardrail rule

**Purpose**: These guardrails ensure that:
- **Input Protection**: Prevents sensitive patient information from being processed by the AI
- **Output Protection**: Ensures the AI doesn't generate or expose sensitive patient data
- **Compliance**: Helps maintain HIPAA compliance and data privacy standards

### **Step 9: Publish Both Applications**
   - **Click "Publish" Button**: Located in the top right of each agent dashboard
   - **Wait for Processing**: The system will process your configuration (may take a few minutes)
   - **Check Status**: Monitor the application status on the right side top near "Created at"
   - **Status Confirmation**: Once ready, you'll see status change to **"Available"**

✅ **Congratulations! Your Superwise applications are now ready to use.**

### **Step 10: Get Credentials**
    - **Agent ID 1**: Copy ID from the first agent (Schema Identification) - **Copy this for SUPERWISE_AGENT_ID_1**
    - **Agent ID 2**: Copy ID from the second agent (Data Standardization) - **Copy this for SUPERWISE_AGENT_ID_2**
    - **API URL**: Base URL for API calls (usually `https://api.superwise.ai/`)
    - **API Version**: Current API version (usually `v1`)

## 🔧 Configuration Setup

### **Step 11: Configure Project Environment Variables**

Now that your Superwise applications are ready, you need to configure them in your EHR Data Standardization AI project:

1. **Copy Template**: 
   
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

2. **Edit Configuration**:
   ```bash
   # Superwise API Settings
   API_BASE_URL=https://api.superwise.ai/v1/
   SUPERWISE_AGENT_ID_1=your_schema_identification_agent_id_here
   SUPERWISE_AGENT_ID_2=your_data_standardization_agent_id_here
   
   # API Timeout Settings (in seconds)
   API_TIMEOUT=60
   
   # Retry Settings
   MAX_RETRIES=3
   RETRY_DELAY=1
   ```

3. **Replace Agent IDs**: Update `SUPERWISE_AGENT_ID_1` and `SUPERWISE_AGENT_ID_2` with your actual Agent IDs from Step 10

### **Step 12: Test Integration**

1. **Start Application**: Run the application using Docker or local Python
2. **Navigate to Standardize Page**: Go to the standardization page
3. **Test Schema Identification**: Click "Process Data with Superwise for Schema Identification" button
4. **Test Data Standardization**: Click "Schema Standardization" button
5. **Verify Connection**: Check for successful API response or error messages

### **Troubleshooting**

**Common Issues:**
- **Wrong Framework Selected**: Ensure you selected "Superwise Framework" (not Flowise Framework) during app creation
- **Wrong Application Type**: Make sure you selected "Basic LLM Assistant" (option 1) in the application type dialog
- **Invalid Agent ID**: Double-check your Agent IDs in Superwise dashboard
- **API URL Issues**: Ensure `API_BASE_URL` matches your Superwise region
- **Timeout Errors**: Increase `API_TIMEOUT` value if experiencing slow responses
- **Authentication Errors**: Verify your Superwise account is active and has proper permissions

**Need Help?**
- Review Superwise documentation: [Superwise Docs](https://docs.superwise.ai/)
- Contact Superwise support for API-related issues

## 🚀 Usage

### How it Works

1. **Data Loading**: Application loads synthetic EHR data from JSON file
2. **Schema Identification**: First Superwise agent analyzes data structure and identifies standardization opportunities
3. **Field Analysis**: AI provides recommendations for each field (correct, needs correction, needs type change)
4. **Data Standardization**: Second Superwise agent converts data to FHIR-compliant format
5. **Results Display**: Standardized FHIR Bundle is displayed with proper resource grouping

### API Payload Structure

**Schema Identification Payload (Agent 1):**
```json
{
  "input": "{\n  \"id\": null,\n  \"name\": null,\n  \"sex\": null,\n  \"dob\": null,\n  \"phone\": null,\n  \"address\": null,\n  \"ssn\": null,\n  \"last_visit\": null,\n  \"problems\": null,\n  \"rx\": null,\n  \"labs\": {\n    \"hgb\": null,\n    \"glc\": null\n  }\n}",
  "chat_history": []
}
```

**Data Standardization Payload (Agent 2):**
```json
{
  "input": "[{\n  \"id\": \"5e503a67-daea-48ba-8c73-a942cd8778e7\",\n  \"name\": \"Jennifer A Wilkins\",\n  \"sex\": \"F\",\n  \"dob\": \"2019\",\n  \"problems\": \"hypertension, asthma, depression\",\n  \"rx\": \"atorvastatin, metformin\",\n  \"labs\": {\n    \"hgb\": \"12.8\",\n    \"glc\": \"126.7\"\n  }\n}]",
  "chat_history": []
}
```

**Data Processing Flow:**

1. **Schema Identification (Agent 1)**:
   - Input: JSON schema structure with field names and null values
   - Processing: `build_schema()` function extracts field structure from EHR data
   - Output: Field analysis with standardization recommendations (true/false/"change"/null)

2. **Data Standardization (Agent 2)**:
   - Input: Filtered EHR data as JSON string (after applying schema recommendations)
   - Processing: `filter_record()` function applies schema rules to clean data
   - Output: FHIR Bundle with standardized patient resources

**Fields Processed:**
- **Patient Information**: ID, name, birth date, gender
- **Medical Data**: Conditions, medications, lab results
- **Encounter Data**: Visit dates, types, providers
- **Observations**: Vital signs, lab values, measurements

**Privacy Note**: The system only sends essential medical data required for standardization. Personal identifiers (SSN, address, phone) are filtered out before transmission to Superwise.

## 🔍 Error Handling

The system handles various error scenarios:

- **Configuration Error**: Missing API key or URL
- **Timeout**: API request takes too long
- **Network Error**: Connection issues
- **API Error**: Server returns error status
- **Unexpected Error**: Other unexpected issues

## 📝 Logging

All API calls are logged with:
- Request details
- Response status
- Error messages (if any)
- Processing time
- Data validation results

## 🛠️ Customization

### Modify API Endpoint

Edit `app/components/api_client.py` to change:
- API URL
- Headers
- Timeout settings
- Retry logic

### Custom Payload

Modify the `payload` structure in `call_superwise_ask_api()` function to send different data to Superwise.

### Response Formatting

Update the response formatting in the processing functions to display different information from the API response.

## 🔒 Security Notes

- API keys are stored in environment variables
- Never hardcode API keys in source code
- Use HTTPS for all API communications
- Implement rate limiting if needed
- Monitor API usage and costs

## 🧪 Testing

### Test API Connection

```python
# Test the API configuration
from app.config.settings import get_config
config = get_config()
print(f"API Base URL: {config.API_BASE_URL}")
print(f"Agent ID 1: {config.SUPERWISE_AGENT_ID_1}")
print(f"Agent ID 2: {config.SUPERWISE_AGENT_ID_2}")
```

### Mock API for Development

For development without real API calls, you can modify the `call_superwise_ask_api()` function to return mock data:

```python
def call_superwise_ask_api(endpoint, data):
    # Mock response for development
    return {
        "success": True,
        "data": {
            "is_guardrails_violated": False,
            "output": {
                "patient_id": True,
                "name": False,
                "birth_date": "change"
            }
        },
        "message": "Mock analysis completed"
    }
```
