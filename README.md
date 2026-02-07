# Supply Chain Disruption Predictor

AI-powered system to predict supply chain disruptions by analyzing satellite imagery, shipping data, weather patterns, geopolitical indicators, and supplier financial health.

## Overview

Modern supply chains are vulnerable to disruptions from multiple sources. Our AI system continuously monitors and analyzes multiple data streams to predict potential disruptions before they impact your business, allowing for proactive mitigation strategies.

## Features

- Real-time supplier risk assessment
- Multi-source data analysis (satellite, shipping, weather, financial, geopolitical)
- Predictive risk scoring
- Actionable recommendations
- Dashboard with aggregated views
- Historical risk tracking

## Architecture

- Backend: FastAPI server
- Frontend: Streamlit interface
- Data Sources: Multiple APIs (satellite, shipping, weather, financial, geopolitical)
- AI Engine: Risk prediction algorithms

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd supply-chain-ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
pip install streamlit
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

## Usage

### Running the API Server
```bash
uvicorn src.api:app --reload
```

### Running the Frontend
```bash
streamlit run src/frontend.py
```

### API Endpoints

- `GET /` - Root endpoint
- `POST /analyze-supplier` - Analyze risk for a supplier
- `GET /health` - Health check
- `GET /suppliers/{supplier_id}/risk-history` - Get risk history
- `GET /dashboard-data` - Get aggregated dashboard data

## Configuration

The system requires API keys for various data sources:

- Satellite imagery API
- Shipping data API
- Weather data API
- Financial data API
- Geopolitical risk API

## Development

To extend the system:

1. Add new data sources in `src/app.py`
2. Update risk calculation algorithms
3. Modify frontend in `src/frontend.py`
4. Test with the API endpoints

## Deployment

The system can be deployed using Docker:

```bash
docker build -t supply-chain-ai .
docker run -p 8000:8000 supply-chain-ai
```

## License

MIT License