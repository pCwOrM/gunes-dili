import os
import ssl
import json
import urllib.request
import sys
from PIL import Image
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

BASE = r'c:\Users\maat\Documents\antigravity\gunes-dili\community\voltardark_solar_enso_mirror'
RAW_DIR = os.path.join(BASE, 'data', 'raw')
os.makedirs(RAW_DIR, exist_ok=True)

files = {
    'swpc_synoptic_map.jpg': 'https://services.swpc.noaa.gov/images/synoptic-map.jpg',
    'sdo_aia_193_latest.jpg': 'https://sdo.gsfc.nasa.gov/assets/img/latest/latest_1024_0193.jpg',
    'crw_ssta_global_current.png': 'https://coralreefwatch.noaa.gov/data_current/5km/v3.1_op/daily/png/ct5km_ssta_v3.1_global_current.png',
    'swpc_solar_cycle.json': 'https://services.swpc.noaa.gov/json/solar-cycle/observed-solar-cycle-indices.json',
    'swpc_kp_index.json': 'https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json',
    'noaa_cpc_oni.txt': 'https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt',
    'noaa_psl_nino34.txt': 'https://psl.noaa.gov/data/correlation/nina34.anom.data',
}

for fname, url in files.items():
    out = os.path.join(RAW_DIR, fname)
    req = urllib.request.Request(url, headers={'User-Agent': 'WERR-OpenScience/1.0'})
    with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
        data = r.read()
    with open(out, 'wb') as f:
        f.write(data)
    print(f"[SAVED] {fname:30s} ({len(data):,} bytes)")

# Inspect image sizes and bounding boxes
for im_name in ['swpc_synoptic_map.jpg', 'sdo_aia_193_latest.jpg', 'crw_ssta_global_current.png']:
    im = Image.open(os.path.join(RAW_DIR, im_name)).convert('RGB')
    arr = np.array(im)
    print(f"\nImage {im_name}: size={im.size}, shape={arr.shape}, mean_rgb={arr.mean(axis=(0,1)).round(1)}")

# Inspect tail of solar cycle JSON, Kp JSON, ONI, Nino34
sc = json.load(open(os.path.join(RAW_DIR, 'swpc_solar_cycle.json'), encoding='utf-8'))
print(f"\nSolar Cycle JSON: {len(sc)} rows, last 2:", sc[-2:])

kp = json.load(open(os.path.join(RAW_DIR, 'swpc_kp_index.json'), encoding='utf-8'))
print(f"Kp JSON: {len(kp)} rows, header={kp[0]}, last={kp[-1]}")

oni_lines = open(os.path.join(RAW_DIR, 'noaa_cpc_oni.txt'), encoding='utf-8').read().splitlines()
print(f"ONI lines: {len(oni_lines)}, header={oni_lines[0]}, last 2={oni_lines[-2:]}")

n34_lines = open(os.path.join(RAW_DIR, 'noaa_psl_nino34.txt'), encoding='utf-8').read().splitlines()
print(f"Nino34 lines: {len(n34_lines)}, first={n34_lines[0]}, last 4={n34_lines[-4:]}")
