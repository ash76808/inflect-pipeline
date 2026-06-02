import cv2
import numpy as np
from sklearn.cluster import DBSCAN

def extract_feature(image, bbox):
    x1, y1, x2, y2 = map(int, bbox)
    crop = image[y1:y2, x1:x2]

    if crop.size == 0:
        return np.zeros((64*64*3,))

    resized = cv2.resize(crop, (64, 64))
    return resized.flatten()

def group_products(image_path, detections):

    image = cv2.imread(image_path)

    features = []

    for d in detections:
        feature = extract_feature(image, d["bbox"])
        features.append(feature)

    if len(features) == 0:
        return {}

    clustering = DBSCAN(eps=5000, min_samples=1).fit(features)
    labels = clustering.labels_

    groups = {}

    for i, label in enumerate(labels):
        detections[i]["group_id"] = int(label)

        if label not in groups:
            groups[label] = []

        groups[label].append(i)

    return groups