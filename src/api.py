#!/usr/bin/env python3
"""
FastAPI interface for the Supply Chain Disruption Predictor
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional, Dict
import asyncio
import json
from datetime import datetime
import os

from .app import SupplyChainDisruptionPredictor

app = FastAPI(
    title="Supply Chain Disruption Predictor API",
    description="AI-powered system to predict supply chain disruptions",
    version="1.0.0"
)

predictor = SupplyChainDisruptionPredictor()

class SupplierRequest(BaseModel):
    supplier_id: str

class RiskAnalysisResponse(BaseModel):
    supplier_id: str
    risk_score: float
    risk_factors: Dict[str, float]
    timestamp: str
    recommendations: List[str]

@app.get("/")
async def root():
    return {"message": "Supply Chain Disruption Predictor API", "status": "running"}

@app.post("/analyze-supplier", response_model=RiskAnalysisResponse)
async def analyze_supplier(request: SupplierRequest):
    """
    Analyze risk for a specific supplier
    """
    try:
        result = await predictor.analyze_supplier_risk(request.supplier_id)
        return RiskAnalysisResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.get("/suppliers/{supplier_id}/risk-history")
async def get_risk_history(supplier_id: str):
    """
    Get historical risk data for a supplier (placeholder implementation)
    """
    # In a real implementation, this would fetch from a database
    return {
        "supplier_id": supplier_id,
        "history": [
            {"date": "2024-01-01", "risk_score": 0.1},
            {"date": "2024-01-08", "risk_score": 0.15},
            {"date": "2024-01-15", "risk_score": 0.08},
            {"date": "2024-01-22", "risk_score": 0.25},  # Spike in risk
            {"date": "2024-01-29", "risk_score": 0.12},
        ],
        "trend": "decreasing"
    }

@app.get("/dashboard-data")
async def get_dashboard_data():
    """
    Get aggregated dashboard data for all monitored suppliers
    """
    # Placeholder implementation
    return {
        "total_suppliers_monitored": 42,
        "high_risk_suppliers": 3,
        "critical_risk_suppliers": 1,
        "avg_risk_score": 0.18,
        "last_updated": datetime.utcnow().isoformat(),
        "alerts": [
            {
                "supplier_id": "SUPPLIER_007",
                "risk_level": "critical",
                "timestamp": datetime.utcnow().isoformat(),
                "brief": "Potential disruption detected"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)