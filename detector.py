from ultralytics import YOLO

# Load model only once
model = YOLO("yolov8n.pt")

def detect_products(image_path):

    results = model(image_path)

    detections = []

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            conf = float(box.conf[0])

            detections.append({
                "bbox": [x1, y1, x2, y2],
                "confidence": conf
            })

    return detections


# TEST ONLY (temporary)
#if __name__ == "__main__":
 #   test_image = "uploads/test.png"   # put any image inside uploads folder and check the image either it is png or jpg format..
  #  output = detect_products(test_image)
   # print(output)