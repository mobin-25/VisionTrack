# VisionTrack

VisionTrack is a computer vision project focused on object detection and tracking. It uses the YOLO (You Only Look Once) model to detect objects in images, with plans to extend the system to video-based detection, object tracking, and analytics.

## Current Features

- Object detection using YOLO26.
- Image-based detection.
- Confidence-based filtering.
- Bounding box and class label visualization.
- Docker-based environment for easy setup across different operating systems.

## Project Structure

```text
VisionTrack/
├── backend/
│   ├── app/
│   │   ├── analytics/
│   │   ├── api/
│   │   ├── detection/
│   │   └── tracking/
│   └── tests/
├── data/
│   ├── images/
│   └── videos/
├── docs/
├── models/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Requirements

- Docker
- Docker Compose

## Run with Docker

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/VisionTrack.git
cd VisionTrack
```

Build the Docker image:

```bash
sudo docker compose build
```

Run VisionTrack:

```bash
sudo docker compose up
```

The detection output will be saved in:

```text
runs/detection/result.jpg
```

## Run Locally (Without Docker)

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run image detection:

```bash
python backend/app/detection/detect_image.py
```

## Technologies Used

- Python
- YOLO26
- Ultralytics
- OpenCV
- PyTorch
- Docker

## Future Scope

- Real-time video object detection.
- Multi-object tracking.
- Vehicle detection and tracking.
- Object movement analysis.
- Traffic and vehicle analytics.

## License

To be decided.
