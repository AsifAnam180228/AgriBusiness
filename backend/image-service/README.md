# Image Service

Image processing and crop disease detection microservice using computer vision and deep learning.

## Features

- Image upload and storage
- Crop disease detection using TensorFlow
- Image classification and analysis
- Batch image processing
- OpenCV-based image preprocessing
- Real-time disease prediction
- Image metadata management

## Technology Stack

- **Framework**: FastAPI 0.104+
- **Python**: 3.11
- **Deep Learning**: TensorFlow 2.15, Keras
- **Computer Vision**: OpenCV, Pillow, scikit-image
- **Database**: PostgreSQL with asyncpg
- **Cache**: Redis
- **Message Queue**: Kafka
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

The service will be available at `http://localhost:8088`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8088/api/docs`
- ReDoc: `http://localhost:8088/api/redoc`

## API Endpoints

### Image Upload
- `POST /api/v1/images/upload` - Upload single image
- `POST /api/v1/images/batch/upload` - Upload multiple images

### Image Analysis
- `POST /api/v1/images/{image_id}/analyze` - Analyze image for disease detection
- `GET /api/v1/images/{image_id}/results` - Get analysis results

### Image Management
- `GET /api/v1/images/{image_id}` - Get image metadata
- `DELETE /api/v1/images/{image_id}` - Delete image

## Configuration

Key configuration in `config.py`:

- `MAX_IMAGE_SIZE`: Maximum image file size (10MB)
- `ALLOWED_IMAGE_TYPES`: Supported image formats
- `MODEL_CONFIDENCE_THRESHOLD`: Minimum confidence for predictions
- `MAX_BATCH_SIZE`: Maximum images per batch

## ML Models

Place pre-trained models in the `models/` directory:
- Disease detection model: `models/disease_detection/`
- Crop classification model: `models/crop_classification/`

## Development

Run with auto-reload:
```bash
uvicorn main:app --reload --port 8088
```

Run tests:
```bash
pytest
```

## Docker

Build and run with Docker:
```bash
docker build -t image-service .
docker run -p 8088:8088 image-service
```

## License

Proprietary - AgriBusiness Platform
