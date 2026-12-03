import os
import sys
import time
import threading
import subprocess
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

WEB_DIR = r'c:\Users\maat\Documents\antigravity\gunes-dili\docs\solar_enso_mirror'
WAV_PATH = os.path.join(WEB_DIR, 'audio', 'solar_enso_mirror_53tet.wav')
OUT_MP4 = r'c:\Users\maat\Documents\antigravity\gunes-dili\community\voltardark_solar_enso_mirror\audio\solar_enso_mirror_1080p.mp4'
SCRATCH = r'C:\Users\maat\.gemini\antigravity\brain\61dc69b9-b767-44ef-a59b-10dedf89209f\scratch'
LOG_PATH = os.path.join(SCRATCH, 'ffmpeg_solar_enso.log')

W, H = 1920, 1080
FPS = 30
DUR = 32.0
N_FRAMES = int(DUR * FPS)  # 960 frames

class QuietHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)
    def log_message(self, format, *args):
        pass

server = ThreadingHTTPServer(('127.0.0.1', 0), QuietHandler)
port = server.server_address[1]
srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
srv_thread.start()
print(f"Local capture server listening on http://127.0.0.1:{port}/index.html?record=1")

ffmpeg_cmd = [
    'ffmpeg', '-y', '-loglevel', 'error',
    '-f', 'image2pipe',
    '-vcodec', 'mjpeg',
    '-r', str(FPS),
    '-i', '-',
    '-i', WAV_PATH,
    '-c:v', 'libx264',
    '-preset', 'fast',
    '-crf', '18',
    '-pix_fmt', 'yuv420p',
    '-c:a', 'aac',
    '-b:a', '192k',
    '-movflags', '+faststart',
    '-shortest',
    OUT_MP4
]

t0 = time.time()
log_f = open(LOG_PATH, 'w', encoding='utf-8')
proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=log_f)

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist']
        )
        page = browser.new_page(viewport={'width': W, 'height': H})
        page.goto(f'http://127.0.0.1:{port}/index.html?record=1', wait_until='networkidle')
        page.wait_for_function('() => window.areTexturesReady && window.areTexturesReady()', timeout=15000)
        print("Textures loaded! Starting deterministic 1080p WebGL frame capture (960 frames)...")

        for f_idx in range(N_FRAMES):
            t_sec = f_idx / FPS
            page.evaluate(f'window.setSceneTime({t_sec:.6f})')
            jpg_bytes = page.screenshot(type='jpeg', quality=92)
            proc.stdin.write(jpg_bytes)

            if f_idx == int(11.5 * FPS):
                with open(os.path.join(SCRATCH, 'prev_act2_hicaz.jpg'), 'wb') as pf:
                    pf.write(jpg_bytes)
            elif f_idx == int(20.0 * FPS):
                with open(os.path.join(SCRATCH, 'prev_act3_mirror.jpg'), 'wb') as pf:
                    pf.write(jpg_bytes)
            if (f_idx + 1) % 160 == 0:
                print(f"  Captured {f_idx + 1}/{N_FRAMES} frames ({time.time() - t0:.1f}s elapsed)")

        browser.close()
finally:
    proc.stdin.close()
    ret = proc.wait()
    log_f.close()
    server.shutdown()

if ret != 0:
    err_txt = open(LOG_PATH, encoding='utf-8', errors='replace').read()
    print("FFMPEG ERROR:", err_txt)
    sys.exit(ret)

if os.path.exists(LOG_PATH):
    os.remove(LOG_PATH)

print(f"SUCCESS: Rendered {OUT_MP4} ({os.path.getsize(OUT_MP4):,} bytes) in {time.time() - t0:.1f}s")
