import flet as ft
import requests
import threading
import os
import platform

API_URL = "http://localhost:8000"

def main(page: ft.Page):
    page.title = "YouTube MP3 Downloader"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 600
    page.window_height = 400

    url_input = ft.TextField(
        hint_text="Paste YouTube URL here...",
        width=500,
        border_radius=10
    )
    download_btn = ft.ElevatedButton("Download MP3", on_click=lambda _: start_download())
    progress = ft.ProgressRing(visible=False)
    status_text = ft.Text("")

    # Layout
    page.add(
        ft.Column(
            [
                ft.Text("YouTube → MP3", size=32, weight=ft.FontWeight.BOLD),
                url_input,
                download_btn,
                ft.Row([progress, status_text], alignment=ft.MainAxisAlignment.CENTER),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        )
    )

    def start_download():
        url = url_input.value.strip()
        if not url:
            status_text.value = "Please enter a valid URL"
            page.update()
            return

        # UI: disable button, show progress
        download_btn.disabled = True
        progress.visible = True
        status_text.value = "Downloading (this may take a while)..."
        page.update()

        def task():
            try:
                response = requests.post(
                    f"{API_URL}/download",
                    json={"url": url},
                    timeout=None
                )
                response.raise_for_status()
                data = response.json()
                # The file is saved inside the shared "downloads" folder
                # We'll show its location
                local_downloads = os.path.abspath("../downloads")
                status_text.value = f"✅ Done: {data['title']}.mp3\n📁 Saved in: {local_downloads}"
            except requests.exceptions.ConnectionError:
                status_text.value = "❌ Cannot connect to backend. Is the Docker container running?"
            except Exception as e:
                status_text.value = f"❌ Error: {str(e)}"
            finally:
                download_btn.disabled = False
                progress.visible = False
                page.update()

        threading.Thread(target=task, daemon=True).start()

if __name__ == "__main__":
    ft.app(target=main)