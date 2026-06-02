from flask import Flask, request, jsonify
import os
import time
import uuid
from detector import detect_products
from grouper import group_products
from visualizer import draw_boxes

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return "AI Pipeline Server is running."


@app.route("/analyze", methods=["POST"])
def analyze():

    start_time = time.time()

    # Validate input
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # Generate unique request ID
    request_id = str(uuid.uuid4())

    # Save uploaded image
    image_filename = request_id + "_" + file.filename
    image_path = os.path.join(UPLOAD_FOLDER, image_filename)
    file.save(image_path)

    # -------------------------
    # Product Detection
    # -------------------------
    detections = detect_products(image_path)

    # -------------------------
    # Product Grouping
    # -------------------------
    groups = group_products(image_path, detections)

    # -------------------------
    # Visualization
    # -------------------------
    output_image_path = draw_boxes(image_path, detections)

    end_time = time.time()
    processing_time_ms = round((end_time - start_time) * 1000, 2)

    # -------------------------
    # Final JSON Response
    # -------------------------
    response = {
        "request_id": request_id,
        "image_name": file.filename,
        "summary": {
            "total_products_detected": len(detections),
            "total_brand_groups": len(groups)
        },
        "products": detections,
        "visualization_output": output_image_path,
        "processing_time_ms": processing_time_ms
    }

    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True)