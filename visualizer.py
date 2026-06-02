import cv2
import random
import os
import uuid

OUTPUT_FOLDER = "outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def draw_boxes(image_path, detections):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Could not read image from path:", image_path)

    colors = {}

    for d in detections:

        # Safe handling if group_id missing
        group_id = d.get("group_id", 0)

        # Assign random color per group
        if group_id not in colors:
            colors[group_id] = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

        x1, y1, x2, y2 = map(int, d["bbox"])

        # Draw rectangle
        cv2.rectangle(image, (x1, y1), (x2, y2), colors[group_id], 3)

        # Add label text
        label = f"Group {group_id} | {round(d.get('confidence', 0), 2)}"

        cv2.putText(
            image,
            label,
            (x1, max(y1 - 10, 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            colors[group_id],
            2
        )

    # Create unique output filename
    unique_name = str(uuid.uuid4()) + ".jpg"
    output_path = os.path.join(OUTPUT_FOLDER, unique_name)

    cv2.imwrite(output_path, image)

    return output_path