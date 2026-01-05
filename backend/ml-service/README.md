# ML Service

Machine learning microservice for predictions, recommendations, and analytics.

## Features

- Crop yield prediction
- Demand forecasting
- User churn prediction
- Product recommendation system
- Farmer recommendation
- Crop classification
- Sentiment analysis
- Feature engineering and analysis
- Model training and management
- Support for TensorFlow, PyTorch, and Scikit-learn

## Technology Stack

- **Framework**: FastAPI 0.104+
- **Python**: 3.11
- **Deep Learning**: TensorFlow 2.15, PyTorch 2.1
- **Machine Learning**: Scikit-learn, XGBoost, LightGBM, CatBoost
- **Database**: PostgreSQL with asyncpg
- **Cache**: Redis
- **Message Queue**: Kafka
- **Model Serving**: MLflow, BentoML
- **Server**: Uvicorn

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the service:
```bash
python main.py
```

The service will be available at `http://localhost:8092`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8092/api/docs`
- ReDoc: `http://localhost:8092/api/redoc`

## API Endpoints

### Predictions
- `POST /api/v1/predict/yield` - Predict crop yield
- `POST /api/v1/predict/demand` - Predict product demand
- `POST /api/v1/predict/churn` - Predict user churn

### Recommendations
- `POST /api/v1/recommend/products` - Recommend products to users
- `POST /api/v1/recommend/farmers` - Recommend farmers to buyers

### Classification
- `POST /api/v1/classify/crop` - Classify crop type

### Model Management
- `POST /api/v1/models/train` - Train or retrain model
- `GET /api/v1/models/{model_name}/status` - Get model status
- `GET /api/v1/models` - List all models

### Analysis
- `POST /api/v1/analyze/sentiment` - Analyze text sentiment
- `POST /api/v1/analyze/features` - Extract and analyze features

## Configuration

Key configuration in `config.py`:

- `MODEL_STORAGE_PATH`: Directory for model files
- `MIN_CONFIDENCE_SCORE`: Minimum confidence threshold (0.7)
- `MAX_BATCH_SIZE`: Maximum batch size for predictions (64)
- `USE_GPU`: Enable GPU acceleration
- `RECOMMENDATION_ALGORITHM`: Algorithm for recommendations

## Model Management

### Model Storage Structure
```
models/
├── tensorflow/
│   ├── yield_prediction/
│   ├── disease_detection/
│   └── crop_classification/
├── pytorch/
│   ├── recommendation/
│   └── sentiment/
└── sklearn/
    ├── churn_prediction/
    └── demand_forecast/
```

### Training Models

Models can be trained via the API:
```bash
POST /api/v1/models/train
{
  "model_name": "yield_prediction",
  "algorithm": "random_forest",
  "parameters": {}
}
```

### Loading Models

Models are automatically loaded on service startup. Place pre-trained models in the appropriate directories under `models/`.

## GPU Support

To enable GPU acceleration:
1. Install CUDA and cuDNN
2. Install GPU-enabled TensorFlow/PyTorch
3. Set `USE_GPU=true` in config

## Development

Run with auto-reload:
```bash
uvicorn main:app --reload --port 8092
```

Run tests:
```bash
pytest
```

## Model Serving with MLflow

Track experiments and serve models:
```bash
mlflow ui --port 5000
```

## Docker

Build and run with Docker:
```bash
docker build -t ml-service .
docker run -p 8092:8092 ml-service
```

For GPU support:
```bash
docker run --gpus all -p 8092:8092 ml-service
```

## Performance Optimization

- Enable model caching for faster predictions
- Use batch predictions for multiple requests
- Implement model quantization for inference speed
- Use GPU acceleration when available

## License

Proprietary - AgriBusiness Platform
