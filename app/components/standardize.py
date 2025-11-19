"""
Standardize Page

This page provides AI-powered EHR data standardization using Superwise API.
It processes EHR data and returns standardized results.
"""

import streamlit as st
import json
from pathlib import Path
from datetime import datetime
from config.settings import get_config
from .api_client import api_client
from utils.logger import setup_logger
from utils.css_styles import get_landing_page_styles

logger = setup_logger(__name__)


def safe_year(value: str):
    """Function to safely convert different date formats to year."""
    try:
        # Normalize multiple date formats to just a year
        return datetime.strptime(value, "%Y-%m-%d").year
    except ValueError:
        try:
            return datetime.strptime(value, "%Y/%m/%d").year
        except ValueError:
            try:
                return datetime.strptime(value, "%m-%d-%Y").year
            except ValueError:
                try:
                    return datetime.strptime(value, "%b %d, %Y").year
                except ValueError:
                    try:
                        return datetime.strptime(value, "%B %d, %Y").year
                    except ValueError:
                        return None


def get_recommendation(status):
    """Get AI recommendation based on field status."""
    if status is True:
        return "✅ Field is safe"
    elif status is False:
        return "❌ Field needs removal"
    elif status == "change":
        return "🔄 Field needs change"
    else:
        return f"Status: {status}"


def get_sample_value(ehr_data, field_name, sub_field=None):
    """Extract sample value from EHR data for a given field."""
    sample_value = "N/A"

    for patient in ehr_data:
        if field_name in patient:
            if sub_field and isinstance(patient[field_name], dict):
                if sub_field in patient[field_name]:
                    sample_value = str(patient[field_name][sub_field])
                    break
            elif not sub_field:
                sample_value = str(patient[field_name])
                break

    return sample_value


def display_error_details(result, error_type="Error"):
    """Display error details in a consistent format."""
    if result.get("details"):
        st.markdown(f"#### {error_type} Details:")
        st.json(result["details"])


def handle_api_error(result, error_type="API call"):
    """Handle API errors with consistent logging and display."""
    error_msg = result.get("error", "Unknown error")
    st.error(f"{error_type} failed: {error_msg}")
    logger.error(f"{error_type} failed: {error_msg}")
    display_error_details(result, error_type)


def group_fhir_resources_by_patient(fhir_bundle):
    """Group FHIR resources by patient ID for better display."""
    if not fhir_bundle or "entry" not in fhir_bundle:
        return {}

    grouped_patients = {}

    for entry in fhir_bundle["entry"]:
        resource = entry.get("resource", {})
        resource_type = resource.get("resourceType")

        if resource_type == "Patient":
            patient_id = resource.get("id")
            if patient_id not in grouped_patients:
                grouped_patients[patient_id] = {
                    "patient": resource,
                    "encounters": [],
                    "conditions": [],
                    "medications": [],
                    "observations": [],
                }
            else:
                grouped_patients[patient_id]["patient"] = resource

        elif resource_type == "Encounter":
            # Extract patient reference from encounter
            subject_ref = resource.get("subject", {}).get("reference", "")
            if "Patient/" in subject_ref:
                patient_id = subject_ref.split("Patient/")[1]
                if patient_id in grouped_patients:
                    grouped_patients[patient_id]["encounters"].append(resource)

        elif resource_type == "Condition":
            # Extract patient reference from condition
            subject_ref = resource.get("subject", {}).get("reference", "")
            if "Patient/" in subject_ref:
                patient_id = subject_ref.split("Patient/")[1]
                if patient_id in grouped_patients:
                    grouped_patients[patient_id]["conditions"].append(resource)

        elif resource_type == "MedicationStatement":
            # Extract patient reference from medication
            subject_ref = resource.get("subject", {}).get("reference", "")
            if "Patient/" in subject_ref:
                patient_id = subject_ref.split("Patient/")[1]
                if patient_id in grouped_patients:
                    grouped_patients[patient_id]["medications"].append(resource)

        elif resource_type == "Observation":
            # Extract patient reference from observation
            subject_ref = resource.get("subject", {}).get("reference", "")
            if "Patient/" in subject_ref:
                patient_id = subject_ref.split("Patient/")[1]
                if patient_id in grouped_patients:
                    grouped_patients[patient_id]["observations"].append(resource)

    return grouped_patients


def filter_record(record, schema):
    """Filter function to process records based on schema rules."""
    filtered = {}

    for key, rule in schema.items():
        if isinstance(rule, dict) and key in record:
            # recurse on nested dicts
            filtered[key] = filter_record(record[key], rule)

        elif rule is True and key in record:
            filtered[key] = record[key]

        elif rule == "change" and key in record:
            year = safe_year(record[key])
            if year:
                filtered[key] = str(year)  # store as string (FHIR prefers "YYYY")

        # False fields are skipped

    return filtered


def render_standardize():
    """Render the standardize page with Superwise API integration."""
    config = get_config()

    # Apply landing page button styles (for gradient background like "Let's start" button)
    st.markdown(get_landing_page_styles(), unsafe_allow_html=True)

    # Page title
    st.markdown(
        """
        <div class="standardize-header">
            <h1>Standardize Data Processing</h1>
            <p>AI-powered EHR Data Standardization</p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    try:
        # Load EHR Demo Data
        logger.info("Loading EHR demo data")
        # Get the path relative to this script location
        script_dir = Path(__file__).parent.parent
        ehr_file = script_dir / "assets" / "ehr_standardization_demo_data.json"

        if not ehr_file.exists():
            st.error(f"EHR data file not found: {ehr_file}")
            logger.error(f"EHR data file not found: {ehr_file}")
            return

        with open(ehr_file, "r") as f:
            ehr_data = json.load(f)

        logger.info(f"Loaded {len(ehr_data)} EHR records")

        # Get Superwise Agent ID from config
        agent_id = config.SUPERWISE_AGENT_ID_1
        if not agent_id:
            st.error("SUPERWISE_AGENT_ID_1 not configured in environment variables")
            logger.error("SUPERWISE_AGENT_ID_1 not configured")
            return

        # Build endpoint URL
        endpoint = f"/app-worker/{agent_id}/v1/ask"
        logger.info(f"API Endpoint: {endpoint}")

        # Main content layout
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("### 📊 Original EHR Data")

            # Display all EHR data in one expandable section
            with st.expander("View All Patient Records", expanded=True):
                for i, patient in enumerate(ehr_data):
                    st.markdown(f"**Patient {i+1}: {patient.get('name', 'Unknown')}**")
                    st.json(patient)
                    if i < len(ehr_data) - 1:  # Add separator between patients
                        st.markdown("---")

        with col2:
            st.markdown("### Standardization Results")
            st.markdown(
                "<small><em>We identified the following schema from your dataset.</em></small>",
                unsafe_allow_html=True,
            )

            # Button to process data
            if st.button(
                "Process Data with Superwise for Schema Identification",
                use_container_width=True,
                type="primary",
            ):
                with st.spinner("Processing data with Superwise AI..."):
                    try:
                        logger.info("Starting data processing pipeline")

                        # Step 1: Build schema from EHR data
                        logger.info("Step 1: Building schema from EHR data")
                        schema_data = build_schema(ehr_data)
                        logger.info("Schema generated successfully")

                        # Step 2: Call Superwise API with schema data
                        logger.info("Step 2: Calling Superwise API with schema data")
                        api_response = api_client.call_superwise_ask_api(
                            endpoint=endpoint,
                            data=schema_data,  # Use schema_data instead of raw ehr_data
                        )

                        # Store response in separate variable
                        standardization_result = api_response
                        logger.info("API call completed")

                        # Store results in session state to prevent refresh issues
                        st.session_state.schema_identification_result = standardization_result
                        st.session_state.ehr_data = ehr_data

                        # Display results
                        if standardization_result.get("success", False):

                            # Show response data
                            response_data = standardization_result.get("data", {})
                            if response_data:
                                # Extract specific values from API response
                                output_value = response_data.get("output", {})

                                # Parse output_value if it's a string (JSON string)
                                original_output_value = output_value  # Keep original for fallback
                                if isinstance(output_value, str):
                                    try:
                                        output_value = json.loads(output_value)
                                        logger.info("Parsed output JSON string successfully")
                                    except json.JSONDecodeError as e:
                                        logger.error(f"Failed to parse output JSON: {str(e)}")
                                        # Keep original string value instead of making it empty
                                        output_value = original_output_value

                                # Store in separate variables for logging
                                logger.info(f"Output Data: {output_value}")

                                # Store parsed values in session state
                                st.session_state.schema_output_value = output_value
                            else:
                                st.info("No response data received")

                        else:
                            handle_api_error(standardization_result, "Standardization")

                    except Exception as e:
                        logger.error(f"API call exception: {str(e)}")
                        st.error(f"Error calling API: {str(e)}")

            # Display results from session state (if available)
            if (
                hasattr(st.session_state, "schema_identification_result")
                and st.session_state.schema_identification_result
                and hasattr(st.session_state, "schema_output_value")
                and st.session_state.schema_output_value is not None
            ):

                schema_identification_result = st.session_state.schema_identification_result
                ehr_data = st.session_state.ehr_data
                output_value = st.session_state.schema_output_value

                # Display results
                if schema_identification_result.get("success", False):
                    st.success("Schema Identification successful!")

                    # Try to display output in table format
                    if output_value and isinstance(output_value, dict):
                        try:
                            # Create table data
                            table_data = []

                            # Process each field in the output
                            for field_name, field_status in output_value.items():
                                if isinstance(field_status, dict):
                                    # Handle nested objects (like labs)
                                    for sub_field, sub_status in field_status.items():
                                        # Get sample value from original data
                                        sample_value = get_sample_value(
                                            ehr_data, field_name, sub_field
                                        )

                                        # Determine recommendation based on status
                                        recommendation = get_recommendation(sub_status)

                                        table_data.append(
                                            {
                                                "Field Name": f"{field_name}.{sub_field}",
                                                "Sample Value": sample_value,
                                                "AI Recommendation": recommendation,
                                            }
                                        )
                                else:
                                    # Handle top-level fields
                                    # Get sample value from original data
                                    sample_value = get_sample_value(ehr_data, field_name)

                                    # Determine recommendation based on status
                                    recommendation = get_recommendation(field_status)

                                    table_data.append(
                                        {
                                            "Field Name": field_name,
                                            "Sample Value": sample_value,
                                            "AI Recommendation": recommendation,
                                        }
                                    )

                            if table_data:
                                st.markdown("#### Field Standardization Analysis")
                                st.dataframe(table_data, use_container_width=True, height=450)

                                # Schema Standardization button
                                if st.button(
                                    "Schema Standardization",
                                    use_container_width=True,
                                    type="secondary",
                                ):
                                    # Store button click in session state to prevent refresh
                                    st.session_state.schema_standardization_clicked = True
                                    st.rerun()
                            else:
                                st.info("No field analysis data available")

                        except Exception as table_error:
                            logger.error(f"Table display error: {str(table_error)}")
                            st.error("Error displaying table format")

                            # Fallback: Show raw output
                            st.markdown("#### Raw AI Output:")
                            st.json(output_value)
                    else:
                        # Fallback: Show only essential data, hide metadata
                        if isinstance(output_value, str):
                            st.markdown("#### AI Output:")
                            st.text(output_value)
                        else:
                            st.markdown("#### AI Response:")
                            # Filter out metadata and show only essential fields
                            filtered_response = {"output": output_value}
                            st.json(filtered_response)
                else:
                    handle_api_error(schema_identification_result, "Schema Identification")

            # Handle Schema Standardization button click
            if (
                hasattr(st.session_state, "schema_standardization_clicked")
                and st.session_state.schema_standardization_clicked
            ):
                # Reset the flag
                st.session_state.schema_standardization_clicked = False

                # Get data from session state
                if (
                    hasattr(st.session_state, "schema_identification_result")
                    and st.session_state.schema_identification_result
                    and hasattr(st.session_state, "schema_output_value")
                    and st.session_state.schema_output_value is not None
                ):

                    ehr_data = st.session_state.ehr_data
                    output_value = st.session_state.schema_output_value

                    with st.spinner("Processing schema standardization..."):
                        try:
                            logger.info("Starting schema standardization process")

                            # Get second agent ID
                            agent_id_2 = config.SUPERWISE_AGENT_ID_2
                            if not agent_id_2:
                                error_msg = (
                                    "SUPERWISE_AGENT_ID_2 not configured in environment variables"
                                )
                                logger.error(error_msg)
                                st.error(f"{error_msg}")
                            else:
                                # Build endpoint for schema standardization
                                schema_endpoint = f"/app-worker/{agent_id_2}/v1/ask"
                                logger.info(f"Schema Standardization Endpoint: {schema_endpoint}")

                                # Prepare payload using filter_record function
                                logger.info("Processing EHR data with filter_record function")
                                cleaned_data = [
                                    filter_record(rec, output_value) for rec in ehr_data
                                ]
                                logger.info(f"Processed {len(cleaned_data)} records")

                                # Convert cleaned_data to JSON string for API
                                cleaned_data_string = json.dumps(cleaned_data)
                                logger.info(
                                    f"Converted to JSON string: {len(cleaned_data_string)} characters"
                                )

                                # Call schema standardization API
                                logger.info("Calling schema standardization API")
                                schema_response = api_client.call_superwise_ask_api(
                                    endpoint=schema_endpoint, data=cleaned_data_string
                                )

                                # Display schema standardization results
                                if schema_response.get("success", False):
                                    success_msg = "Schema standardization completed successfully"
                                    logger.info(f"{success_msg}")
                                    st.success("Schema standardization completed!")

                                    # Show response data - extract only the output key
                                    schema_data = schema_response.get("data", {})
                                    if schema_data:
                                        # Extract the output key from the response
                                        output_data = schema_data.get("output", {})

                                        if output_data:
                                            st.markdown("#### Standardized FHIR Data:")

                                            # Parse the output if it's a JSON string
                                            if isinstance(output_data, str):
                                                try:
                                                    # Remove markdown code blocks if present
                                                    cleaned_output = output_data.strip()
                                                    if cleaned_output.startswith("```json"):
                                                        cleaned_output = cleaned_output[
                                                            7:
                                                        ]  # Remove ```json
                                                    if cleaned_output.endswith("```"):
                                                        cleaned_output = cleaned_output[
                                                            :-3
                                                        ]  # Remove trailing ```

                                                    cleaned_output = cleaned_output.strip()
                                                    fhir_bundle = json.loads(cleaned_output)
                                                except json.JSONDecodeError:
                                                    st.error("Failed to parse FHIR output data")
                                                    fhir_bundle = None
                                            else:
                                                fhir_bundle = output_data

                                            if fhir_bundle:
                                                # Group resources by patient
                                                grouped_patients = group_fhir_resources_by_patient(
                                                    fhir_bundle
                                                )

                                                if grouped_patients:
                                                    # Patient tabs (similar to Original EHR Data) 📋
                                                    st.markdown("#### Patient FHIR Records")
                                                    patient_tabs_fhir = st.tabs(
                                                        [
                                                            f"Patient {i+1}"
                                                            for i in range(len(grouped_patients))
                                                        ]
                                                    )

                                                    for i, (patient_id, patient_data) in enumerate(
                                                        grouped_patients.items()
                                                    ):
                                                        with patient_tabs_fhir[i]:
                                                            # Get patient info for display
                                                            patient_info = patient_data["patient"]
                                                            logger.info(
                                                                f"Patient info: {patient_info}"
                                                            )
                                                            gender = patient_info.get(
                                                                "gender", "Unknown"
                                                            )
                                                            birth_date = patient_info.get(
                                                                "birthDate", "Unknown"
                                                            )

                                                            # Professional patient card for FHIR data
                                                            st.markdown(
                                                                f"""
                                                            <div class="patient-table">
                                                                <div class="patient-table-header">
                                                                    <h4>👤 {patient_id}</h4>
                                                                </div>
                                                            </div>
                                                            """,
                                                                unsafe_allow_html=True,
                                                            )

                                                            # FHIR Summary Information
                                                            info_col1_fhir, info_col2_fhir = (
                                                                st.columns(2)
                                                            )

                                                            with info_col1_fhir:
                                                                st.markdown(
                                                                    f"""
                                                                **🏥 FHIR Demographics:**
                                                                - Gender: {gender}
                                                                - Birth Date: {birth_date}
                                                                - FHIR Patient ID: {patient_id}
                                                                """
                                                                )

                                                            with info_col2_fhir:
                                                                # Count FHIR resources
                                                                encounter_count = len(
                                                                    patient_data.get(
                                                                        "encounters", []
                                                                    )
                                                                )
                                                                condition_count = len(
                                                                    patient_data.get(
                                                                        "conditions", []
                                                                    )
                                                                )
                                                                medication_count = len(
                                                                    patient_data.get(
                                                                        "medications", []
                                                                    )
                                                                )
                                                                observation_count = len(
                                                                    patient_data.get(
                                                                        "observations", []
                                                                    )
                                                                )

                                                                st.markdown(
                                                                    f"""
                                                                **📈 FHIR Resource Counts:**
                                                                - Encounters: {encounter_count}
                                                                - Conditions: {condition_count}
                                                                - Medications: {medication_count}
                                                                - Observations: {observation_count}
                                                            """
                                                                )

                                                            # Resource type tabs
                                                            resource_tabs = st.tabs(
                                                                [
                                                                    "Patient Data",
                                                                    "Encounters",
                                                                    "Conditions",
                                                                    "Medications",
                                                                    "Observations",
                                                                ]
                                                            )

                                                            # Tab 1: Patient Data
                                                            with resource_tabs[0]:
                                                                st.markdown(
                                                                    "#### 👤 FHIR Patient Data"
                                                                )
                                                                if patient_info:
                                                                    st.json(patient_info)
                                                                else:
                                                                    st.info(
                                                                        "No patient data available"
                                                                    )

                                                            # Tab 2: Encounters
                                                            with resource_tabs[1]:
                                                                st.markdown(
                                                                    f"#### 🏥 Encounters ({encounter_count} records)"
                                                                )
                                                                if patient_data.get("encounters"):
                                                                    for j, encounter in enumerate(
                                                                        patient_data["encounters"]
                                                                    ):
                                                                        with st.expander(
                                                                            f"Encounter {j+1}: {encounter.get('id', 'Unknown ID')}",
                                                                            expanded=False,
                                                                        ):
                                                                            st.json(encounter)
                                                                else:
                                                                    st.info("No encounters found")

                                                            # Tab 3: Conditions
                                                            with resource_tabs[2]:
                                                                st.markdown(
                                                                    f"#### 🩺 Conditions ({condition_count} records)"
                                                                )
                                                                if patient_data.get("conditions"):
                                                                    for j, condition in enumerate(
                                                                        patient_data["conditions"]
                                                                    ):
                                                                        with st.expander(
                                                                            f"Condition {j+1}: {condition.get('id', 'Unknown ID')}",
                                                                            expanded=False,
                                                                        ):
                                                                            st.json(condition)
                                                                else:
                                                                    st.info("No conditions found")

                                                            # Tab 4: Medications
                                                            with resource_tabs[3]:
                                                                st.markdown(
                                                                    f"#### 💊 Medications ({medication_count} records)"
                                                                )
                                                                if patient_data.get("medications"):
                                                                    for j, medication in enumerate(
                                                                        patient_data["medications"]
                                                                    ):
                                                                        with st.expander(
                                                                            f"Medication {j+1}: {medication.get('id', 'Unknown ID')}",
                                                                            expanded=False,
                                                                        ):
                                                                            st.json(medication)
                                                                else:
                                                                    st.info("No medications found")

                                                            # Tab 5: Observations
                                                            with resource_tabs[4]:
                                                                st.markdown(
                                                                    f"#### 🧪 Observations ({observation_count} records)"
                                                                )
                                                                if patient_data.get("observations"):
                                                                    for j, observation in enumerate(
                                                                        patient_data["observations"]
                                                                    ):
                                                                        with st.expander(
                                                                            f"Observation {j+1}: {observation.get('id', 'Unknown ID')}",
                                                                            expanded=False,
                                                                        ):
                                                                            st.json(observation)
                                                                else:
                                                                    st.info("No observations found")
                                                else:
                                                    st.info("No patient data found in FHIR bundle")
                                            else:
                                                st.error("Invalid FHIR bundle structure")
                                        else:
                                            st.info(
                                                "No output data in schema standardization response"
                                            )
                                    else:
                                        st.info("No schema standardization data received")
                                else:
                                    # Handle API errors (including timeout)
                                    error_msg = schema_response.get("error", "Unknown error")
                                    if "timeout" in error_msg.lower():
                                        st.error("⏰ Schema Standardization Timeout")
                                        st.warning(
                                            "The schema standardization process took too long to complete. This might be due to:"
                                        )
                                        st.markdown(
                                            """
                                        - Large dataset size
                                        - Complex data structure
                                        - Network connectivity issues
                                        - High API server load
                                        """
                                        )
                                        st.info("💡 **Suggestions:**")
                                        st.markdown(
                                            """
                                        - Try processing a smaller dataset
                                        - Check your internet connection
                                        - Wait a few minutes and try again
                                        - Contact support if the issue persists
                                        """
                                        )
                                    else:
                                        st.error(f"Schema Standardization Failed: {error_msg}")

                                    # Show error details if available
                                    if schema_response.get("details"):
                                        with st.expander("Error Details", expanded=False):
                                            st.json(schema_response["details"])

                        except Exception as e:
                            error_msg = f"Schema standardization exception: {str(e)}"
                            logger.error(f"{error_msg}")
                            st.error(f"Error in schema standardization: {str(e)}")

    except Exception as e:
        logger.error(f"Standardize page error: {str(e)}")
        st.error(f"Page error: {str(e)}")


def build_schema(json_records):
    """Build data schema across all records (just field names, no data types)."""
    logger.info("Building schema from EHR records")

    try:
        # If json_records is already a list, use it directly
        if isinstance(json_records, list):
            records = json_records
        else:
            # If it's a string, parse it
            records = json.loads(json_records)

        schema = {}

        for record in records:
            for key, value in record.items():
                if isinstance(value, dict):  # handle nested dict (e.g., labs)
                    if key not in schema:
                        schema[key] = {}
                    for sub_k in value.keys():
                        schema[key][sub_k] = None
                else:
                    schema[key] = None

        logger.info(f"Schema built successfully with {len(schema)} top-level fields")
        logger.debug(f"Generated schema: {json.dumps(schema, indent=2)}")

        return json.dumps(schema, indent=2)

    except Exception as e:
        logger.error(f"Error building schema: {str(e)}")
        raise e


def render_about():
    """Legacy render_about function - redirects to render_standardize."""
    return render_standardize()
