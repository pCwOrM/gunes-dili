import http.server
import os
import shutil
import socketserver
import subprocess
import threading
import time
from playwright.sync_api import sync_playwright

BRAIN = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7"
DIR = os.path.join(BRAIN, "scratch", "schumann_cinema")
SRC3D = os.path.join(BRAIN, "scratch", "schumann3d")
AUDIO = os.path.join(DIR, "cinema_audio_48k.wav")
OUT_MP4 = r"c:\Users\maat\Documents\antigravity\wonderful-raman\schumann_dec2026_makam_cinema.mp4"

# Stage assets cleanly
shutil.copyfile(os.path.join(BRAIN, "act1_rast_serenity_1796264826035.jpg"), os.path.join(DIR, "act1.jpg"))
shutil.copyfile(os.path.join(BRAIN, "act2_hicaz_storm_1796264835581.jpg"), os.path.join(DIR, "act2.jpg"))
shutil.copyfile(os.path.join(BRAIN, "act3_huzzam_tomsk_blackout_1796264842973.jpg"), os.path.join(DIR, "act3.jpg"))
shutil.copyfile(os.path.join(BRAIN, "act4_rast_cumiana_hope_1796264851556.jpg"), os.path.join(DIR, "act4.jpg"))
shutil.copyfile(os.path.join(SRC3D, "sonogram_crop.png"), os.path.join(DIR, "sonogram_crop.png"))
shutil.copyfile(os.path.join(SRC3D, "telemetry.json"), os.path.join(DIR, "telemetry.json"))

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, format, *args):
        pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{port}/cinema.html"
print("Cinema server:", url)

N_FRAMES = 840  # 28.0s @ 30fps

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto(url, wait_until="networkidle", timeout=30000)
    page.wait_for_function("window.__READY__ === true", timeout=20000)

    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", "30", "-i", "-",
        "-i", AUDIO,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart",
        OUT_MP4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f_idx in range(N_FRAMES):
        page.evaluate(f"window.renderAt({f_idx})")
        jpg = page.screenshot(type="jpeg", quality=92)
        proc.stdin.write(jpg)
        if (f_idx + 1) % 140 == 0:
            print(f"Rendered {f_idx+1}/{N_FRAMES} frames ({time.time()-t0:.1f}s)", flush=True)
    proc.stdin.close()
    ret = proc.wait()
    print(f"DONE rc={ret} in {time.time()-t0:.1f}s -> {OUT_MP4}")
    browser.close()
httpd.shutdown()
