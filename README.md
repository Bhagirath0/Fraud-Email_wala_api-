# SOC AI Threat Detection API

This is an AI-powered Threat Detection API that analyzes emails for phishing, BEC, spoofing, and fraud.

## Prerequisites
- Python 3.9+
- A Google Gemini API Key

## Setup Instructions

1. **Install Dependencies**
   Run the following command to install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API Key**
   You need to set your Gemini API key as an environment variable.
   - On Mac/Linux:
     ```bash
     export GEMINI_API_KEY="your_api_key_here"
     ```
   - On Windows (Command Prompt):
     ```cmd
     set GEMINI_API_KEY="your_api_key_here"
     ```
   - On Windows (PowerShell):
     ```powershell
     $env:GEMINI_API_KEY="your_api_key_here"
     ```

3. **Run the API**
   Start the FastAPI server using Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

4. **Test the API**
   The API will be running at `http://127.0.0.1:8000`.
   You can view the interactive documentation and test the endpoints by navigating to:
   `http://127.0.0.1:8000/docs`

## Endpoints

### `GET /health`
Returns the health status of the API.

### `POST /analyze`
Analyzes an email for threats.
**Payload:**
```json
{
  "email_id": "12345",
  "email_text": "URGENT: Your bank account has been suspended! Click here immediately to restore access: http://fake-bank-login-99.com"
}
```

## Note on Integrations
Currently, the database saving (Module 13) and real-time alerting (Module 12) integrations are mocked and will print to the console instead of making actual connections.
