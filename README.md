<div align="center">

# 🎵 YouTube MP3 Desktop

**A modern desktop app to download audio from YouTube – Flet frontend + Dockerized backend**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flet](https://img.shields.io/badge/Flet-0.27+-blue?logo=flutter&logoColor=white)](https://flet.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-28+-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-latest-red)](https://github.com/yt-dlp/yt-dlp)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)]()
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

> _Paste a YouTube link, click a button – get an MP3. No cloud, no subscriptions, just your computer._

</div>

---

## 📖 Overview

**YouTube MP3 Desktop** is a cross‑platform desktop application that downloads audio from YouTube videos and converts it to MP3 format. It combines a clean, native‑looking GUI (built with Flet) with a powerful containerized backend (FastAPI + yt‑dlp + FFmpeg).

Unlike web‑based converters, this tool runs entirely on your machine:

- No uploads, no privacy concerns
- No ads, no limits
- Works with long videos, playlists (optional), and high‑quality audio

The backend runs inside a Docker container, isolating all dependencies (yt‑dlp, FFmpeg, Node.js) from your system. The Flet frontend communicates with the container via a simple REST API – giving you a seamless desktop experience while keeping the heavy lifting robust and portable.

---

## 🏗️ Architecture

```mermaid
graph LR
    subgraph User["🖥️ Your Computer"]
        A["Flet Desktop App<br/>(Python GUI)"]
        B["Docker Container<br/>(FastAPI + yt‑dlp + FFmpeg)"]
        C["Shared Volume<br/>downloads/"]
    end

    subgraph YouTube["🌐 YouTube"]
        D["Video / Audio streams"]
    end

    A -->|"POST /download {url}"| B
    B -->|"yt‑dlp + FFmpeg"| D
    B -->|"MP3 file"| C
    A -->|"reads from"| C
```

- **Frontend (Flet)**: User enters a YouTube URL, clicks download. It sends a request to the local backend and shows progress/status.

- **Backend (FastAPI)**: Runs inside a Docker container. Receives the URL, executes yt‑dlp with FFmpeg to extract audio as MP3, saves it to a shared folder.

- **Shared Volume**: The downloads/ folder is mounted into the container, so MP3 files are immediately accessible on your host machine.

All communication stays inside localhost – nothing leaves your computer except the request to YouTube itself.

---

## ✨ Features

### 🎯 Core Functionality

- **One‑click MP3 download** – paste any YouTube link (video, short, or even a playlist URL – downloads only the first video by default).

- **High‑quality audio** – extracts the best available audio stream and converts to MP3 at 192 kbps (configurable).

- **Native desktop look** – built with Flet (Flutter for Python), feels at home on Windows, macOS, and Linux.

### 🐳 Containerized Backend

- **No dependency hell** – yt‑dlp, FFmpeg, and Node.js are inside the container, not on your host.

- **Easy updates** – rebuild the image to get the latest yt‑dlp.

- **Portable** – share the same container configuration across machines.

### 🧠 Smart & Resilient

- **Playlist detection** – by default, the tool ignores playlists and only downloads the single video you intended.

- **Timeout handling** – works with long videos (configurable timeout, or no timeout at all).

- **Real‑time logging** – view container logs to see download progress.

### 🔒 Privacy & Control

- **Offline by design** – no external server, no tracking, no middlemen.

- **Local storage** – MP3s stay on your computer, exactly where you put them.

---

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.12+ (for the Flet frontend)

- Docker Desktop (for the backend container)

  Docker Desktop is free for personal use. On Windows, ensure WSL 2 is enabled for best performance.

### 1. Clone the repository

```bash
    git clone https://github.com/DulanDhanush/yt-mp3-desktop.git
    cd yt-mp3-desktop
```

### 2. Build the Docker image

```bash
    docker build -t yt-mp3-backend ./backend
```

This installs Python, FFmpeg, Node.js, and all required Python packages inside the container.

### 3. Run the container

```bash
    docker run -d --name yt-mp3-service -p 8000:8000 -v "$(pwd)/downloads:/app/downloads" yt-mp3-backend
```

- -d – runs in background

- -p 8000:8000 – maps container port to localhost

- -v "$(pwd)/downloads:/app/downloads" – mounts the downloads folder (MP3 files appear here)

### 4. Install frontend dependencies

```bash
    cd frontend
    pip install flet requests
```

### 5. Launch the desktop app

```bash
   python desktop_app.py
```

A window will appear. Paste a YouTube URL and click Download MP3.

The MP3 will be saved in the downloads/ folder (next to frontend/ and backend/).

### 6. Stop the container (when done)

```bash
    docker stop yt-mp3-service
```

To start it again later:

```bash
    docker start yt-mp3-service
```

---

## 📁 Project Structure

```text
    yt-mp3-desktop/
    ├── backend/                     # Dockerized API service
    │   ├── Dockerfile               # Builds the container (includes Node.js)
    │   ├── requirements.txt         # Python dependencies (fastapi, yt-dlp, ...)
    │   └── main.py                  # FastAPI app with /download endpoint
    ├── frontend/                    # Flet desktop application
    │   └── desktop_app.py           # GUI logic, communicates with backend
    ├── downloads/                   # Mounted volume – MP3 files appear here
    ├── .gitignore                   # Ignores downloads/, __pycache__, etc.
    ├── .dockerignore                # Keeps Docker image lean
    └── README.md                    # You are here
```

All code is well‑commented and designed to be easily understood and modified.

---

## 🔧 Customization

### Change MP3 quality

Edit backend/main.py and modify the 'preferredquality' inside ydl_opts:

```bash
    'preferredquality': '320',   # 320 kbps (larger files)
```

Then rebuild the container:

```bash
    docker build -t yt-mp3-backend ./backend
    docker restart yt-mp3-service
```

### Disable timeout (for very long videos)

In frontend/desktop_app.py, change the timeout parameter:

```bash
    response = requests.post(..., timeout=None)   # wait indefinitely
```

### Change the default output folder

You can update the mounted volume path in the docker run command. For example, to save MP3s to E:\MyMusic:

```bash
    docker run -d --name yt-mp3-service -p 8000:8000 -v "E:\MyMusic:/app/downloads" yt-mp3-backend
```

### Enable playlist download (if you really want it)

In backend/main.py, remove or set 'noplaylist': False. Warning: This will download every video in a playlist as a separate MP3.

---

## 🐞 Troubleshooting

| Problem                                    | Likely Cause                                        | Solution                                                                                                     |
| ------------------------------------------ | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `docker: command not found`                | Docker not installed or not in PATH.                | Install Docker Desktop and restart your terminal.                                                            |
| Container name already in use              | Previous container wasn't removed.                  | Run `docker rm yt-mp3-service` then `docker run ...` again.                                                  |
| `ConnectionError` in the Flet app          | Backend container not running.                      | Run `docker ps` – if empty, start container with `docker start yt-mp3-service`.                              |
| Download hangs / timeout                   | Very long video or playlist; or missing JavaScript. | Increase timeout in frontend (see Customization). Ensure container has Node.js (our Dockerfile includes it). |
| `WARNING: No supported JavaScript runtime` | Old Docker image without Node.js.                   | Rebuild with the latest Dockerfile from this repository.                                                     |
| FFmpeg errors                              | FFmpeg not installed in container.                  | Our Dockerfile installs `ffmpeg` automatically.                                                              |
| MP3 file not showing in `downloads/`       | Volume mount path incorrect.                        | Use absolute path in `-v` (e.g., `-v "C:\Users\You\Downloads:/app/downloads"`).                              |

---

## 📄 License

This project is licensed under the MIT License – see the LICENSE file for details.

---

## 🙏 Acknowledgements

- yt-dlp – the swiss army knife of video/audio extraction.

- FFmpeg – the universal media converter.

- Flet – bringing Flutter’s UI model to Python.
- 
---

- FastAPI – modern, fast backend framework.

- Docker – for making environment isolation painless.

---
