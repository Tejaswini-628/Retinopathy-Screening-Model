# Retinopathy Screening App

An AI-powered web application for diabetic retinopathy detection using deep learning and fundus images.

## Overview

This application uses a trained ResNet50 deep learning model to analyze fundus (retinal) images and detect signs of diabetic retinopathy. It consists of:

- **Backend**: Flask API for image processing and model inference
- **Frontend**: React-based web interface for image upload and result visualization

## Project Structure

```
Retinopathy-Screening-App/
├── backend/
│   ├── main.py                      # Flask application entry point
│   ├── requirements.txt             # Python dependencies
│   ├── model/
│   │   ├── best_model.pth          # Trained model weights
│   │   ├── model_arch.py           # Model architecture (ResNet50)
│   │   └── model_loader.py         # Model loading utility
│   ├── utils/
│   │   └── preprocessing.py        # Image preprocessing & augmentation
│   └── routes/
│       └── predict.py              # Prediction API endpoint
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ImageUpload.jsx     # Drag-and-drop upload component
│   │   │   ├── Preview.jsx         # Image preview display
│   │   │   └── Result.jsx          # Prediction result display
│   │   ├── pages/
│   │   │   ├── Home.jsx            # Landing page
│   │   │   └── Predict.jsx         # Screening interface
│   │   ├── services/
│   │   │   └── api.js              # API client
│   │   ├── App.jsx                 # Main app component
│   │   └── main.jsx                # React entry point
│   └── package.json                # Frontend dependencies
│
└── README.md                        # This file
```

## Setup Instructions

### Backend Setup

1. Install Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Ensure the `best_model.pth` file is in the `backend/model/` directory

3. Run the Flask server:
```bash
python main.py
```

The backend will be available at `http://localhost:5000`

### Frontend Setup

1. Install Node.js dependencies:
```bash
cd frontend
npm install
```

2. Create a `.env.local` file (optional) to set the API URL:
```
VITE_API_URL=http://localhost:5000/api
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## API Endpoints

### POST `/api/predict`

Analyzes a fundus image for retinopathy signs.

**Request:**
- `Content-Type`: multipart/form-data
- `file`: Image file (PNG, JPG, JPEG, GIF, BMP)

**Response:**
```json
{
  "prediction": "No Retinopathy",
  "confidence": 0.95,
  "class": 0,
  "probabilities": {
    "no_retinopathy": 0.95,
    "retinopathy": 0.05
  }
}
```

### GET `/api/health`

Health check endpoint.

**Response:**
```json
{
  "status": "API is running"
}
```

## Model Details

- **Architecture**: ResNet50 (ImageNet pretrained)
- **Input Size**: 224x224 pixels
- **Classes**: 2 (No Retinopathy / Retinopathy Detected)
- **Preprocessing**: Normalization with ImageNet statistics

## Technologies

### Backend
- Flask - Web framework
- PyTorch - Deep learning framework
- Torchvision - Computer vision utilities
- PIL - Image processing

### Frontend
- React 18 - UI library
- React Router - Client-side routing
- Axios - HTTP client
- Vite - Build tool

## Usage

1. Access the application at `http://localhost:5173`
2. Navigate to the "Predict" page
3. Upload a fundus image (drag-and-drop or click to select)
4. Click "Predict" to analyze the image
5. View the results with confidence scores

## Requirements

- Python 3.8+
- Node.js 16+
- 16MB maximum file size for uploads
- CUDA compatible GPU (optional, for faster inference)

## Notes

- The same image preprocessing transforms used during training are applied during inference
- The model is loaded once and cached for efficiency
- Images are stored in `backend/uploads/` directory
- Predictions can be optionally saved to `backend/outputs/` directory

## Future Enhancements

- Add multiple severity level classification
- Implement batch processing
- Add patient history tracking
- Generate detailed reports
- Multi-language support
- Deploy to cloud platform

## License

This project is provided as-is for educational and research purposes.
