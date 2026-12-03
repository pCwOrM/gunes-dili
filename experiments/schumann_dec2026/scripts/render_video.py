import http.server
import os
import socketserver
import subprocess
import sys
import threading
import time
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7\scratch\schumann3d"
AUDIO = os.path.join(BASE, "audio_48k.wav")
OUT_MP4 = r"c:\Users\maat\Documents\antigravity\wonderful-raman\schumann_dec2026_3d_53tet.mp4"
PREVIEW_DIR = os.path.join(BASE, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"  # "preview" or "full"

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE, **kwargs)
    def log_message(self, format, *args):
        pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
port = httpd.server_address[1]
t_srv = threading.Thread(target=httpd.serve_forever, daemon=True)
t_srv.start()
url = f"http://127.0.0.1:{port}/scene.html"
print(f"Local server on {url} | mode={MODE}")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=[
            "--use-gl=angle",
            "--use-angle=swiftshader",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            "--no-sandbox",
        ],
    )
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.goto(url, wait_until="networkidle", timeout=60000)
    page.wait_for_function("window.__READY__ === true", timeout=30000)
    print("Three.js WebGL scene READY! Console errors:", len(errors))
    if errors:
        print("Errors:", errors[:5])

    if MODE == "preview":
        for f_idx, name in [(180, "01_storm_qburst.png"), (420, "02_blackout_cliff.png"), (550, "03_cumiana_heartbeat.png"), (850, "04_outro.png")]:
            page.evaluate(f"window.renderAt({f_idx})")
            out_p = os.path.join(PREVIEW_DIR, name)
            page.screenshot(path=out_p, type="png")
            print("Saved preview:", out_p)
    else:
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", "30", "-i", "-",
            "-i", AUDIO,
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-shortest", "-movflags", "+faststart",
            OUT_MP4,
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        t0 = time.time()
        for f_idx in range(900):
            page.evaluate(f"window.renderAt({f_idx})")
            jpg = page.screenshot(type="jpeg", quality=92)
            proc.stdin.write(jpg)
            if (f_idx + 1) % 150 == 0:
                print(f"Rendered {f_idx+1}/900 frames ({time.time()-t0:.1f}s)", flush=True)
        proc.stdin.close()
        ret = proc.wait()
        print(f"FFmpeg finished rc={ret} in {time.time()-t0:.1f}s -> {OUT_MP4}")

    browser.close()
httpd.shutdown()
