import os
from google import genai
from pydantic import BaseModel, Field

# Ensure GEMINI_API_KEY is set in environment or passed directly
# Use the API key found in test_ai.py if none provided in env, although relying on env is better.
# For now, let's just initialize the client as specified.
client = genai.Client()

class ThreatAnalysis(BaseModel):
    status: str = Field(description="Strictly output 'Safe' or 'Unsafe'")
    threat_score: int = Field(description="Precise score from 0 to 100")
    classification: str = Field(description="Safe, Spam, Phishing, Spoofing, Malware, BEC, Credential Theft")
    severity: str = Field(description="Safe, Low, Medium, High, Critical")
    reasons: list[str] = Field(description="Ranked plain-language explainability bullet points")

import time
from google.genai import errors

def analyze_email_threat(email_text: str) -> dict:
    """
    Module 4 Engine: Analyzes raw email text and produces a structured threat score.
    Includes basic retry logic for handling API rate limits or 503 errors.
    """
    max_retries = 3
    
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-3.6-flash',
                contents=email_text,
                config={
                    'response_mime_type': 'application/json',
                    'response_schema': ThreatAnalysis,
                    'system_instruction': (
                        "You are an expert SOC analyst evaluating raw email text for "
                        "phishing, BEC, spoofing, and fraud. Output only structured data."
                    )
                },
            )
            return response.parsed.model_dump()
            
        except (errors.APIError, Exception) as e:
            if attempt < max_retries - 1:
                print(f"[Warning] API Error: {str(e)}. Retrying in 2 seconds (Attempt {attempt+1}/{max_retries})...")
                time.sleep(2)
            else:
                print(f"[Error] Failed to analyze email after {max_retries} attempts.")
                raise e

# --- Integration with other modules (Modules 2, 12, and PostgreSQL) ---

def save_threat_score_to_db(threat_data: dict, email_id: str):
    """
    Connects to PostgreSQL (Module 13 / DB teammate) to insert the verdict into `threat_scores`.
    """
    # TODO: Replace with actual asyncpg or psycopg2 insertion logic
    print(f"[DB] Saving threat score for {email_id} to PostgreSQL `threat_scores` table...")
    print(f"[DB] Data: {threat_data}")

def trigger_alert(threat_data: dict, email_id: str):
    """
    Triggers Module 12 (Alert Center) real-time WebSocket alerts if severity is critical.
    """
    if threat_data.get('threat_score', 0) >= 90:
        # TODO: Replace with actual WebSocket or Redis Pub/Sub trigger
        print(f"[ALERT - Module 12] 🔴 CRITICAL THREAT DETECTED in {email_id}! Score: {threat_data.get('threat_score')}")

def process_parsed_email(email_id: str, email_text: str):
    """
    Main entry point for Module 4. 
    Connects output from Module 2 (Email Investigation parser), runs AI analysis, 
    saves to PostgreSQL, and triggers Module 12 alerts if needed.
    """
    print(f"\n--- Processing Email ID: {email_id} ---")
    
    # 1. Run AI Threat Detection
    threat_verdict = analyze_email_threat(email_text)
    print(f"AI Verdict: {threat_verdict}")
    
    # 2. Pass results to PostgreSQL
    save_threat_score_to_db(threat_verdict, email_id)
    
    # 3. Trigger Alert Center (Module 12) if score >= 90
    trigger_alert(threat_verdict, email_id)
    
    return threat_verdict
