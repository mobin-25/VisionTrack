
from ultralytics import YOLO
import torch

print("Loading YOLO model...")

# Load a pretrained YOLO model
model = YOLO("yolo26n.pt")

print("\nYOLO model loaded successfully!")

print("PyTorch version:", torch.__version__)

# Check GPU availability
print("CUDA available:", torch.cuda.is_available())

device = "GPU" if torch.cuda.is_available() else "CPU"
print("Running on:", device)

print("\nAvailable detection classes:")
print(model.names)
