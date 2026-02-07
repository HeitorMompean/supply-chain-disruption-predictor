#!/usr/bin/env python3
"""
AI-Powered Supply Chain Disruption Predictor
Main application file
"""

import os
import json
import asyncio
import aiohttp
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
import sys

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SupplyChainDisruptionPredictor:
    """
    AI-powered system to predict supply chain disruptions by analyzing
    satellite imagery, shipping data, weather patterns, geopolitical indicators,
    and supplier financial health.
    """
    
    def __init__(self):
        self.api_keys = self._load_api_keys()
        self.suppliers_db = {}  # In production, this would be a real DB
        self.risk_factors = {}
        
    def _load_api_keys(self) -> Dict[str, str]:
        """Load API keys from environment or config"""
        return {
            'satellite': os.getenv('SATELLITE_API_KEY'),
            'shipping': os.getenv('SHIPPING_API_KEY'),
            'weather': os.getenv('WEATHER_API_KEY'),
            'financial': os.getenv('FINANCIAL_API_KEY'),
            'geopolitical': os.getenv('GEOPOLITICAL_API_KEY'),
        }
    
    async def analyze_supplier_risk(self, supplier_id: str) -> Dict:
        """
        Analyze risk factors for a specific supplier
        """
        logger.info(f"Analyzing risk for supplier: {supplier_id}")
        
        # Default data structures in case of errors
        default_satellite = {
            'activity_level': 'normal',
            'infrastructure_status': 'intact',
            'last_update': datetime.utcnow().isoformat()
        }
        default_shipping = {
            'shipping_delays': 0,
            'route_disruptions': 0,
            'port_congestion': 'low'
        }
        default_weather = {
            'severe_weather_warning': False,
            'temperature_anomalies': False,
            'precipitation_extremes': False
        }
        default_financial = {
            'credit_rating': 'A',
            'cash_flow_stability': 'stable',
            'debt_to_equity_ratio': 0.3
        }
        default_geopolitical = {
            'political_stability': 'stable',
            'trade_restrictions': False,
            'conflict_risk': 'low'
        }
        
        # Gather data from multiple sources with error handling
        try:
            satellite_data = await self._get_satellite_data(supplier_id)
        except Exception as e:
            logger.error(f"Error fetching satellite data: {e}")
            satellite_data = default_satellite
        
        try:
            shipping_data = await self._get_shipping_data(supplier_id)
        except Exception as e:
            logger.error(f"Error fetching shipping data: {e}")
            shipping_data = default_shipping
        
        try:
            weather_data = await self._get_weather_data(supplier_id)
        except Exception as e:
            logger.error(f"Error fetching weather data: {e}")
            weather_data = default_weather
        
        try:
            financial_data = await self._get_financial_data(supplier_id)
        except Exception as e:
            logger.error(f"Error fetching financial data: {e}")
            financial_data = default_financial
        
        try:
            geopolitical_data = await self._get_geopolitical_data(supplier_id)
        except Exception as e:
            logger.error(f"Error fetching geopolitical data: {e}")
            geopolitical_data = default_geopolitical
        
        # Calculate risk score
        risk_score = self._calculate_risk_score(
            satellite_data, 
            shipping_data, 
            weather_data, 
            financial_data, 
            geopolitical_data
        )
        
        return {
            'supplier_id': supplier_id,
            'risk_score': risk_score,
            'risk_factors': self.risk_factors,
            'timestamp': datetime.utcnow().isoformat(),
            'recommendations': self._generate_recommendations(risk_score)
        }
    
    async def _get_satellite_data(self, supplier_id: str) -> Dict:
        """Get satellite imagery data for supplier location"""
        try:
            # Simulated satellite data - in real implementation, this would connect to satellite APIs
            return {
                'activity_level': 'normal',  # 'low', 'normal', 'high'
                'infrastructure_status': 'intact',
                'last_update': datetime.utcnow().isoformat()
            }
        except Exception as e:
            logger.error(f"Error fetching satellite data for {supplier_id}: {e}")
            # Return safe default data
            return {
                'activity_level': 'normal',
                'infrastructure_status': 'intact',
                'last_update': datetime.utcnow().isoformat()
            }
    
    async def _get_shipping_data(self, supplier_id: str) -> Dict:
        """Get shipping and logistics data"""
        try:
            # Simulated shipping data
            return {
                'shipping_delays': 0,  # percentage of delayed shipments
                'route_disruptions': 0,  # number of route disruptions
                'port_congestion': 'low'  # 'low', 'medium', 'high'
            }
        except Exception as e:
            logger.error(f"Error fetching shipping data for {supplier_id}: {e}")
            # Return safe default data
            return {
                'shipping_delays': 0,
                'route_disruptions': 0,
                'port_congestion': 'low'
            }
    
    async def _get_weather_data(self, supplier_id: str) -> Dict:
        """Get weather data for supplier location"""
        try:
            # Simulated weather data
            return {
                'severe_weather_warning': False,
                'temperature_anomalies': False,
                'precipitation_extremes': False
            }
        except Exception as e:
            logger.error(f"Error fetching weather data for {supplier_id}: {e}")
            # Return safe default data
            return {
                'severe_weather_warning': False,
                'temperature_anomalies': False,
                'precipitation_extremes': False
            }
    
    async def _get_financial_data(self, supplier_id: str) -> Dict:
        """Get financial health data for supplier"""
        try:
            # Simulated financial data
            return {
                'credit_rating': 'A',
                'cash_flow_stability': 'stable',
                'debt_to_equity_ratio': 0.3
            }
        except Exception as e:
            logger.error(f"Error fetching financial data for {supplier_id}: {e}")
            # Return safe default data
            return {
                'credit_rating': 'A',
                'cash_flow_stability': 'stable',
                'debt_to_equity_ratio': 0.3
            }
    
    async def _get_geopolitical_data(self, supplier_id: str) -> Dict:
        """Get geopolitical risk data for supplier region"""
        try:
            # Simulated geopolitical data
            return {
                'political_stability': 'stable',
                'trade_restrictions': False,
                'conflict_risk': 'low'
            }
        except Exception as e:
            logger.error(f"Error fetching geopolitical data for {supplier_id}: {e}")
            # Return safe default data
            return {
                'political_stability': 'stable',
                'trade_restrictions': False,
                'conflict_risk': 'low'
            }
    
    def _calculate_risk_score(self, sat_data: Dict, ship_data: Dict, weather_data: Dict, fin_data: Dict, geo_data: Dict) -> float:
        """Calculate overall risk score based on all factors"""
        try:
            # Weighted risk calculation
            satellite_risk = 0.1 if sat_data.get('activity_level') == 'low' else 0
            shipping_risk = ship_data.get('shipping_delays', 0) * 0.2
            weather_risk = 0.1 if weather_data.get('severe_weather_warning') else 0
            financial_risk = 0.3 if fin_data.get('credit_rating') in ['C', 'D'] else 0.1 if fin_data.get('credit_rating') == 'B' else 0
            geopolitical_risk = 0.3 if geo_data.get('conflict_risk') == 'high' else 0.1 if geo_data.get('conflict_risk') == 'medium' else 0
            
            total_risk = (
                satellite_risk +
                shipping_risk +
                weather_risk +
                financial_risk +
                geopolitical_risk
            )
            
            # Normalize to 0-1 scale
            risk_score = min(total_risk, 1.0)
            
            # Store risk factors for detailed analysis
            self.risk_factors = {
                'satellite': satellite_risk,
                'shipping': shipping_risk,
                'weather': weather_risk,
                'financial': financial_risk,
                'geopolitical': geopolitical_risk
            }
            
            return risk_score
        except Exception as e:
            logger.error(f"Error calculating risk score: {e}")
            # Return moderate risk as fallback
            self.risk_factors = {}
            return 0.5
    
    def _generate_recommendations(self, risk_score: float) -> List[str]:
        """Generate recommendations based on risk score"""
        try:
            recommendations = []
            
            if risk_score < 0.2:
                recommendations.append("Risk level is low. Continue regular monitoring.")
            elif risk_score < 0.5:
                recommendations.append("Moderate risk detected. Increase monitoring frequency.")
                recommendations.append("Consider diversifying supply sources.")
            elif risk_score < 0.8:
                recommendations.append("High risk detected. Immediate action recommended.")
                recommendations.append("Review alternative suppliers.")
                recommendations.append("Adjust inventory levels to account for potential disruptions.")
            else:
                recommendations.append("Critical risk level. Urgent action required!")
                recommendations.append("Activate contingency plans immediately.")
                recommendations.append("Engage with supplier to assess situation.")
            
            return recommendations
        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            # Return generic recommendations
            return ["Error generating recommendations. Please review risk factors manually."]

async def main():
    """Main function for testing"""
    try:
        predictor = SupplyChainDisruptionPredictor()
        
        # Example usage
        result = await predictor.analyze_supplier_risk("SUPPLIER_001")
        print(json.dumps(result, indent=2))
    except Exception as e:
        logger.error(f"Error in main function: {e}")
        raise

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Application error: {e}")
        sys.exit(1)