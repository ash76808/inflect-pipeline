# AI Pipeline for Retail Shelf Product Detection & Grouping

## 📌 Overview

This project implements an AI pipeline service that:

1. Accepts an image through a Flask API
2. Detects products using YOLOv8
3. Groups similar products (brand-wise) using clustering
4. Generates visualization with color-coded groups
5. Returns structured JSON response

The system is modular and scalable.

---

## 🏗 Architecture

Client (Browser / Postman)
        ↓
Flask API Server
        ↓
Detection Module (YOLOv8)
        ↓
Grouping Module (DBSCAN Clustering)
        ↓
Visualization Module (OpenCV)
        ↓
JSON Response + Output Image

Each block is implemented as a separate module to ensure loose coupling.

---

## 📥 Input Format

POST /analyze  
Content-Type: multipart/form-data  

Form Data Key:
image → Upload shelf image file

---

## 📤 Output JSON Format

Example response:

```json
{
  "request_id": "uuid",
  "image_name": "shelf.png",
  "summary": {
    "total_products_detected": 16,
    "total_brand_groups": 5
  },
  "products": [
    {
      "bbox": [x1, y1, x2, y2],
      "confidence": 0.91,
      "group_id": 0
    }
  ],
  "visualization_output": "outputs/abc123.jpg",
  "processing_time_ms": 742.31
}
```

---

## 🧠 Model Selection

### Detection Model
- YOLOv8 (Ultralytics)
- Lightweight
- Fast inference
- Suitable for real-time retail detection

### Grouping Strategy
- Feature extraction from cropped product regions
- DBSCAN clustering
- Automatically determines number of brand groups

---

## 🎨 Visualization

- Each brand group assigned unique color
- Bounding boxes drawn using OpenCV
- Confidence score displayed
- Output image saved in `outputs/` folder

---

## ⚡ Performance & Scalability

- Model loaded once at startup (not per request)
- Unique filenames prevent overwriting
- Modular structure allows microservice separation
- Can be containerized using Docker
- Can scale detection and grouping independently
- Suitable for Kubernetes deployment

---

## 🚀 How to Run

### 1️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate

### 2️⃣ Install Dependencies
pip install flask ultralytics opencv-python scikit-learn torch torchvision pillow

### 3️⃣ Run Server
python app.py

Server runs at:
http://127.0.0.1:5000

### 4️⃣ Test API
POST → http://127.0.0.1:5000/analyze
Body → form-data
Key → image (File)

---

## 📂 Project Structure

```
infilect_pipeline/
│
├── app.py
├── detector.py
├── grouper.py
├── visualizer.py
├── uploads/
├── outputs/
├── yolov8n.pt
└── README.md
```

---

## 🔮 Future Improvements

- Fine-tune YOLO on SKU-110K dataset
- Use CLIP embeddings for better brand grouping
- Replace DBSCAN with learned embedding clustering
- Add async task queue (Celery + Redis)
- Deploy using Docker + Kubernetes

---

## ✅ Assignment Compliance

This implementation satisfies:

- Flask web server API
- Detection model integration
- Product grouping
- Visualization output
- Structured JSON format
- Scalable modular pipeline
- Documentation and setup instructions

---
