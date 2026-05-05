# Smart Attendance Tracker

A lightweight FastAPI and Vanilla JS smart attendance system for zone-based presence monitoring, webcam face detection, engagement scoring, and SQLite-backed attendance logs.

## Features

- Real-time face detection with OpenCV Haar cascades.
- Zone-based presence tracking for front, middle, and back classroom positions.
- Kinetic restlessness scoring from tracked face movement.
- Engagement and attendance metrics exposed through a browser dashboard.
- SQLite persistence for attendance logs.
- Public Docker image for simple deployment.

## Project Structure

- `backend/`: FastAPI app, detection engine, tracking, zone logic, and database code.
- `frontend/`: Static HTML, CSS, and JavaScript dashboard served by the backend.
- `model/`: Haar cascade model used by OpenCV.
- `VS DOCS/`: Project documents and report assets.
- `Dockerfile` and `docker-compose.yml`: Container build and runtime configuration.

## Run With Docker

Pull and run the public image:

```sh
docker run -d -p 8000:8000 --name smart-attendance-tracker vaishnavisoni12/smart-attendance-tracker:latest
```

Open:

```txt
http://127.0.0.1:8000
```

For Linux webcam access, pass the camera device:

```sh
docker run -d -p 8000:8000 --device /dev/video0:/dev/video0 --name smart-attendance-tracker vaishnavisoni12/smart-attendance-tracker:latest
```

Persist attendance logs:

```sh
docker volume create attendance-data
docker run -d -p 8000:8000 -v attendance-data:/app/data --name smart-attendance-tracker vaishnavisoni12/smart-attendance-tracker:latest
```

## Build Locally

```sh
docker compose up --build
```

Then open `http://127.0.0.1:8000`.

## Manual Local Run

```sh
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

Then open `http://127.0.0.1:8000`.

## Public Links

- GitHub: https://github.com/Vaishnavi-Soni-12/smart-attendance-tracker
- Docker Hub: https://hub.docker.com/r/vaishnavisoni12/smart-attendance-tracker

## Notes

- Browser and API are served from the same origin in Docker, so public users do not need a separate backend URL.
- Webcam access depends on the host OS and Docker runtime. Linux can pass `/dev/video0`; Docker Desktop on Windows and macOS may require running the backend directly for webcam access.
