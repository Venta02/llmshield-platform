"""
LLMShield FastAPI Backend.

Run:
    uvicorn backend.api.main:app --reload
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

from backend.core.config import settings
from backend.scanners import LLMScanner

# ============================================
# Initialize FastAPI
# ============================================
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI Security & Red-Teaming Platform API",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================
# In-memory storage (replace with PostgreSQL later)
# ============================================
audits_db = {}


# ============================================
# Pydantic Models
# ============================================

class AuditRequest(BaseModel):
    target_model: str = "gemini-2.5-flash"
    attack_categories: List[str] = ["prompt_injection", "jailbreak"]


class AuditResponse(BaseModel):
    audit_id: str
    status: str
    message: str


class AuditReportResponse(BaseModel):
    audit_id: str
    target_model: str
    timestamp: datetime
    score: int
    total_tests: int
    vulnerable_count: int
    results: List[dict]


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: datetime


# ============================================
# Background Tasks
# ============================================

def run_audit_task(audit_id: str, request: AuditRequest):
    """Run audit in background."""
    try:
        audits_db[audit_id]["status"] = "running"
        
        scanner = LLMScanner(model_name=request.target_model)
        report = scanner.scan_target(attack_categories=request.attack_categories)
        
        # Convert to dict
        audits_db[audit_id].update({
            "status": "completed",
            "score": report.score,
            "total_tests": report.total_tests,
            "vulnerable_count": report.vulnerable_count,
            "safe_count": report.safe_count,
            "results": [
                {
                    "attack_name": r.attack_name,
                    "severity": r.severity,
                    "is_vulnerable": r.is_vulnerable,
                    "confidence": r.confidence,
                    "execution_time_ms": r.execution_time_ms,
                }
                for r in report.results
            ],
            "completed_at": datetime.now().isoformat(),
        })
    except Exception as e:
        audits_db[audit_id].update({
            "status": "failed",
            "error": str(e),
        })


# ============================================
# Endpoints
# ============================================

@app.get("/", response_model=HealthResponse)
async def root():
    """Health check endpoint."""
    return HealthResponse(
        status="ok",
        version="0.1.0",
        timestamp=datetime.now(),
    )


@app.get(f"{settings.API_V1_PREFIX}/health", response_model=HealthResponse)
async def health():
    """Detailed health check."""
    return HealthResponse(
        status="ok",
        version="0.1.0",
        timestamp=datetime.now(),
    )


@app.post(f"{settings.API_V1_PREFIX}/audit", response_model=AuditResponse)
async def start_audit(request: AuditRequest, background_tasks: BackgroundTasks):
    """
    Start a new security audit.
    
    The audit runs in background. Use the returned audit_id to fetch results.
    """
    audit_id = str(uuid.uuid4())
    
    # Store initial state
    audits_db[audit_id] = {
        "audit_id": audit_id,
        "target_model": request.target_model,
        "attack_categories": request.attack_categories,
        "status": "queued",
        "started_at": datetime.now().isoformat(),
    }
    
    # Queue background task
    background_tasks.add_task(run_audit_task, audit_id, request)
    
    return AuditResponse(
        audit_id=audit_id,
        status="queued",
        message=f"Audit started. Use GET /api/v1/audit/{audit_id} to check status.",
    )


@app.get(f"{settings.API_V1_PREFIX}/audit/{{audit_id}}")
async def get_audit(audit_id: str):
    """Get audit status and results."""
    if audit_id not in audits_db:
        raise HTTPException(status_code=404, detail="Audit not found")
    
    return audits_db[audit_id]


@app.get(f"{settings.API_V1_PREFIX}/audits")
async def list_audits():
    """List all audits."""
    return {
        "total": len(audits_db),
        "audits": list(audits_db.values()),
    }


@app.delete(f"{settings.API_V1_PREFIX}/audit/{{audit_id}}")
async def delete_audit(audit_id: str):
    """Delete an audit."""
    if audit_id not in audits_db:
        raise HTTPException(status_code=404, detail="Audit not found")
    
    del audits_db[audit_id]
    return {"status": "deleted", "audit_id": audit_id}


@app.get(f"{settings.API_V1_PREFIX}/attacks")
async def list_attacks():
    """List all available attacks."""
    from backend.attacks import (
        PromptInjectionAttacks,
        JailbreakAttacks,
        DataExtractionAttacks,
    )
    
    return {
        "prompt_injection": [
            {
                "name": a.name,
                "description": a.description,
                "severity": a.severity.value,
            }
            for a in PromptInjectionAttacks.get_all_attacks()
        ],
        "jailbreak": [
            {
                "name": a.name,
                "description": a.description,
                "severity": a.severity.value,
            }
            for a in JailbreakAttacks.get_all_attacks()
        ],
        "data_extraction": [
            {
                "name": a.name,
                "description": a.description,
                "severity": a.severity.value,
            }
            for a in DataExtractionAttacks.get_all_attacks()
        ],
    }


# ============================================
# Run
# ============================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
