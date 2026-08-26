from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ai_engine
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SOC AI Threat Detection API",
    description="Module 4: AI Engine for analyzing email threats",
    version="1.0.0"
)

# Enable CORS so your frontend can communicate with this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (good for local hackathons)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

class EmailRequest(BaseModel):
    email_id: str
    email_text: str

@app.post("/analyze")
async def analyze_email(request: EmailRequest):
    logger.info(f"Received email for analysis: {request.email_id}")
    try:
        # Call the AI engine
        verdict = ai_engine.analyze_email_threat(request.email_text)
        
        # Here you could optionally call your DB or alert mocks:
        # ai_engine.save_threat_score_to_db(verdict, request.email_id)
        # ai_engine.trigger_alert(verdict, request.email_id)
        
        return verdict
    except Exception as e:
        logger.error(f"Error analyzing email {request.email_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"AI Engine Error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "ok", "module": "Module 4 - AI Threat Detection Engine"}

