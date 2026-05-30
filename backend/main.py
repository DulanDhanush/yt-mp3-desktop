import os
import yt_dlp
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow requests from your Flet desktop app (running on localhost)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # In production, restrict to your app's origin
    allow_methods=["*"],
    allow_headers=["*"],
)

class DownloadRequest(BaseModel):
    url: str
    output_path: str = "/app/downloads"

@app.post("/download")
async def download_audio(request: DownloadRequest):
    os.makedirs(request.output_path, exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{request.output_path}/%(title)s.%(ext)s',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(request.url, download=True)
            mp3_path = f"{request.output_path}/{info['title']}.mp3"
            return {"status": "success", "title": info['title'], "file": mp3_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "ready"}