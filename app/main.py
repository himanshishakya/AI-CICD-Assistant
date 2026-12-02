
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

from app.services.ai_analyzer import analyze_error

app = FastAPI(
    title="AI-Powered CI/CD Assistant",
    description="AI-based CI/CD pipeline failure analysis",
    version="1.0.0"
)


class PipelineLog(BaseModel):
    project_name: str
    status: str
    error_log: str


@app.get("/")
def home():
    return {
        "message": "AI CI/CD Assistant is running!",
        "status": "Online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.post("/analyze")
def analyze_pipeline(data: PipelineLog):

    try:
        result = analyze_error(data.error_log)

        return {
            "project": data.project_name,
            "pipeline_status": data.status,
            "original_error": data.error_log,
            "ai_analysis": result,
            "status": "Analysis completed"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI analysis failed: {str(error)}"
        )
