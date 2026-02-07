#!/usr/bin/env python3
"""
Test script for Supply Chain Disruption Predictor
"""

import asyncio
import json
from src.app import SupplyChainDisruptionPredictor

async def test_predictor():
    """Test the supply chain predictor functionality"""
    print("Testing Supply Chain Disruption Predictor...")
    
    predictor = SupplyChainDisruptionPredictor()
    
    # Test with a sample supplier
    supplier_id = "TEST_SUPPLIER_001"
    print(f"\nAnalyzing supplier: {supplier_id}")
    
    result = await predictor.analyze_supplier_risk(supplier_id)
    
    print("\nAnalysis Results:")
    print(json.dumps(result, indent=2))
    
    print(f"\nRisk Score: {result['risk_score']:.2f}")
    print(f"Risk Level: {classify_risk_level(result['risk_score'])}")
    print(f"Number of recommendations: {len(result['recommendations'])}")
    
    print("\nRecommendations:")
    for i, rec in enumerate(result['recommendations'], 1):
        print(f"  {i}. {rec}")

def classify_risk_level(risk_score):
    """Classify risk level based on score"""
    if risk_score < 0.2:
        return "Low"
    elif risk_score < 0.5:
        return "Medium"
    elif risk_score < 0.8:
        return "High"
    else:
        return "Critical"

if __name__ == "__main__":
    asyncio.run(test_predictor())