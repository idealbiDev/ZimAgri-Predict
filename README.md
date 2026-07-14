# ZimAgri-Predict

## AI-Powered Agricultural Advisory Platform for Zimbabwean Farmers

**Track:** Development – Functional AI-Powered Applications and MVPs  
**Team:** IdealGroup  
**Status:** MVP Prototype  
**Challenge:** AI4I Zimbabwe Grand Challenge 2026

---

## 📋 Overview

ZimAgri-Predict is a climate-smart AI platform that delivers personalized crop planting recommendations to Zimbabwean smallholder farmers via SMS, USSD, and voice calls. It addresses the critical extension officer-to-farmer ratio gap of **1:2000** by providing automated, localized, and accessible agricultural advice.

### Key Features

- **🌾 Crop Recommendation:** Suggests optimal crops based on weather forecasts, soil conditions, and location
- **🌤️ Weather Intelligence:** Integrates CHIRPS rainfall data and GFS 16-day forecasts
- **📱 Multi-Channel Delivery:** SMS, USSD, and voice support for all phone types
- **🗣️ Local Language Support:** Shona, Ndebele, and English interfaces
- **📊 Explainable AI:** Confidence scores and clear advisory text for every recommendation
- **🔒 Privacy by Design:** Minimal data collection with full POTRAZ compliance pathway

### Why ZimAgri-Predict?

| Problem | Our Solution |
|---------|--------------|
| 1:2000 extension officer-to-farmer ratio | Automated AI advisory at scale |
| 76% of smallholder farmers below poverty line | Free access for smallholder farmers |
| 31% rural adult illiteracy | Voice-first and local language support |
| 30% post-harvest loss | Timely planting recommendations |
| Limited smartphone penetration | SMS/USSD works on 2G phones |

---

## 🏗️ System Architecture
```
┌─────────────────────────────────────────────────────────────┐
│ USER INTERFACE LAYER │
│ ┌──────────┐ ┌──────────┐ ┌──────────┐ │
│ │ SMS      │ │ USSD     │ │ Voice    │ │
│ │ Gateway  │ │ *404#    │ │ (Twilio) │ │
│ └──────────┘ └──────────┘ └──────────┘ │
└─────────────────────────────────────────────────────────────┘
↓
┌─────────────────────────────────────────────────────────────┐
│ NLP & UNDERSTANDING LAYER │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ Fine-tuned Transformer (GPT-2 on Shona/Ndebele)     │ │
│ │ + Speech-to-Text for voice inputs                   │ │
│ └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
↓
┌─────────────────────────────────────────────────────────────┐
│ AI CORE (INFERENCE ENGINE) │
│ ┌─────────────┐ ┌─────────────┐ ┌───────────────────┐ │
│ │ Weather     │ │ Crop        │ │ Pest/Disease      │ │
│ │ Forecasting │ │Recommending │ │ Detection (CNN)   │ │
│ │ (LSTM)      │ │ (RF/XGBoost)│ │                   │ │
│ └─────────────┘ └─────────────┘ └───────────────────┘ │
└─────────────────────────────────────────────────────────────┘
↓
┌─────────────────────────────────────────────────────────────┐
│ DATA INGESTION LAYER │
│ ┌──────────┐ ┌──────────┐ ┌──────────────────────────┐ │
│ │ CHIRPS   │ │ GFS      │ │ SoilGrids + Ministry     │ │
│ │ (Rain)   │ │(Forecast)│ │ Data                     │ │
│ └──────────┘ └──────────┘ └──────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```


### Technology Stack

| Component | Technology | Rationale |
|-----------|------------|-----------|
| **NLP Understanding** | Fine-tuned Transformer (GPT-2 on Shona/Ndebele) | Enables local language support; validated in Zimbabwe |
| **Weather Forecasting** | LSTM Networks | Handles time-series patterns; 27.3% water efficiency improvement demonstrated |
| **Crop Recommendation** | Random Forest / XGBoost | 91-93% accuracy; handles non-linear interactions |
| **Disease Detection** | CNN-based Classifiers | Field-validated for early intervention |
| **API Integration** | FastAPI | Lightweight, production-ready Python framework |
| **Model Serving** | NVIDIA NIM / ONNX | Optimized inference on local infrastructure |
| **SMS Gateway** | Africa's Talking / Twilio | Reliable Zimbabwe coverage |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- pip package manager
- Internet connection for API access
- (Optional) NVIDIA API key for LLM integration

### Installation

```bash
# Clone the repository
git clone https://github.com/IdealGroup/ZimAgri-Predict.git
cd ZimAgri-Predict

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment configuration
cp .env.example .env
# Edit .env with your API keys
```
## Environment Configuration (.env)
```bash
# API Keys
NVIDIA_API_KEY=your_nvapi_key_here
SMS_API_KEY=your_sms_api_key_here

# Weather API Settings
CHIRPS_BASE_URL=https://data.chc.ucsb.edu/products/CHIRPS-2.0/
GFS_BASE_URL=https://api.open-meteo.com/v1/forecast

# SMS Provider (africastalking, twilio, or mock)
SMS_PROVIDER=mock

# Application Settings
LOG_LEVEL=INFO
DEFAULT_LAT=-17.65
DEFAULT_LON=31.78
```
## 📁 Project Structure
```bash
ZimAgriPredict/
├── LICENSE
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── main.py                      # Application entry point
│   ├── data_ingestion/
│   │   ├── __init__.py
│   │   ├── weather_api.py           # CHIRPS/GFS data ingestion
│   │   ├── soil_data.py             # SoilGrids integration
│   │   └── document_processor.py    # Document processing for paper records
│   ├── models/
│   │   ├── __init__.py
│   │   ├── crop_recommender.py      # Random Forest crop advisor
│   │   ├── weather_forecaster.py    # LSTM weather prediction
│   │   └── llm_advisor.py           # NVIDIA NIM integration
│   ├── inference/
│   │   ├── __init__.py
│   │   └── prediction_engine.py     # Ensemble prediction orchestration
│   └── delivery/
│       ├── __init__.py
│       └── sms_gateway.py           # SMS/USSD delivery abstraction
├── tests/
│   ├── __init__.py
│   ├── test_crop_recommender.py     # Unit tests
│   └── test_data_ingestion.py       # Data pipeline tests
├── config/
│   └── config.yaml                  # Application configuration
├── data/
│   ├── sample_farmer_queries.csv    # Test data
│   └── models/                      # Trained model storage
└── docs/
    ├── API_REFERENCE.md             # API documentation
    └── ARCHITECTURE.md              # Detailed architecture notes
```
## 🧪 Testing
```
Running Unit Tests

# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=src

# Run specific test
python -m unittest tests/test_crop_recommender.py
Sample Test Output

============================= test session starts ==============================
collected 4 items

test_crop_recommender.py ...                                          [100%]
test_data_ingestion.py .                                              [100%]

============================== 4 passed in 1.23s ===============================
```
## 📦 Dependencies
```
requirements.txt
# Core
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
requests>=2.31.0

# AI/ML
tensorflow>=2.13.0
torch>=2.0.0
transformers>=4.30.0

# API
fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.0.0
python-dotenv>=1.0.0

# Utilities
pyyaml>=6.0
pyjwt>=2.6.0
cryptography>=39.0.0

# Testing
pytest>=7.4.0
pytest-cov>=4.1.0
```
