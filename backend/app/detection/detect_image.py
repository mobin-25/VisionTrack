
from ultralytics import YOLO
import cv2
import os
# 1. Load the pretrained YOLO model
model = YOLO("yolo26n.pt")

# 2. Define the input image path
image_path = "data/images/test.jpg"

# 3. Run object detection
results = model.predict(
    source=image_path,
    conf=0.5,
    save=False
)

# 4. Read the original image
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Could not load image: {image_path}")
# 5. Draw detection results
for result in results:
    for box in result.boxes:

        # Get coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Get class name
        class_id = int(box.cls[0])
        class_name = model.names[class_id]

        # Get confidence score
        confidence = float(box.conf[0])

        # Draw bounding box
        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Display label
        label = f"{class_name} {confidence:.2f}"

        cv2.putText(
            image,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

# 6. Save the output image
os.makedirs("runs/detection", exist_ok=True)
output_path = "runs/detection/result.jpg"
cv2.imwrite(output_path, image)

print("Detection completed!")
print("Output saved at:", output_path)
