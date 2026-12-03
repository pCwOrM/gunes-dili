import os
import json
import sys
import numpy as np
from PIL import Image
from scipy.special import sph_harm_y
from scipy.signal import hilbert
from scipy.stats import pearsonr

sys.stdout.reconfigure(encoding='utf-8')

BASE = r'c:\Users\maat\Documents\antigravity\gunes-dili\community\voltardark_solar_enso_mirror'
RAW = os.path.join(BASE, 'data', 'raw')
DATA_OUT = os.path.join(BASE, 'data')
os.makedirs(DATA_OUT, exist_ok=True)

# =============================================================================
# 1. DIGITIZE NOAA CRW 5km GLOBAL SST ANOMALY (2 Dec 2026) TO PHYSICAL ΔT (°C)
# =============================================================================
im_sst = Image.open(os.path.join(RAW, 'crw_ssta_global_current.png')).convert('RGB')
arr_sst = np.array(im_sst)
H_s, W_s, _ = arr_sst.shape

# Locate exact map box (gray frame lines around map interior)
# In CRW PNG (1787x1085), find rows/cols of map frame (dark gray border around map)
# Sample horizontal profile near center x=W_s//2 and vertical profile near y=H_s//2
mid_x = W_s // 2
mid_y = int(H_s * 0.45)

# Find map top/bottom border: scan from top for border line (non-white continuous row)
# The map frame has dark border pixels (~80-120 gray or black) spanning >80% of width
is_border = (np.abs(arr_sst[:,:,0].astype(int) - arr_sst[:,:,1].astype(int)) < 10) & \
            (np.abs(arr_sst[:,:,1].astype(int) - arr_sst[:,:,2].astype(int)) < 10) & \
            (arr_sst[:,:,0] < 160) & (arr_sst[:,:,0] > 20)
# Actually let's find the exact bounding box of the colored/grey map area (excluding top title & bottom colorbar)
# Between y=80 and y=960, non-white pixels span the exact map!
not_white = ~((arr_sst[:,:,0] > 245) & (arr_sst[:,:,1] > 245) & (arr_sst[:,:,2] > 245))
# Find rows between 50 and 970 where >85% of pixels in [100..1700] are non-white (Wait: white ice exists near poles)
# Instead look for the crisp map outline rectangle: border pixels < 150 spanning x in [67..1720]
col_has_map = not_white[120:900, :].mean(axis=0)
xs = np.where(col_has_map > 0.75)[0]
x0, x1 = int(xs[0]), int(xs[-1])

row_has_map = not_white[:, x0+20:x1-20].mean(axis=1)
# Find contiguous map region starting after title (y > 60) and ending before colorbar (y < 970)
ys = np.where(row_has_map[60:970] > 0.60)[0] + 60
y0, y1 = int(ys[0]), int(ys[-1])
print(f"CRW SST map bounds detected: x=[{x0}, {x1}] (w={x1-x0}), y=[{y0}, {y1}] (h={y1-y0})")

# Locate colorbar at bottom (y in [980..1060])
cb_region = arr_sst[980:1060, :, :]
# Colorbar has high saturation (max-min > 40)
sat = cb_region.max(axis=2).astype(int) - cb_region.min(axis=2).astype(int)
cb_rows = np.where(sat.mean(axis=1) > 25)[0] + 980
cb_y = int(np.median(cb_rows))
cb_row = arr_sst[cb_y, :, :]
cb_sat = cb_row.max(axis=1).astype(int) - cb_row.min(axis=1).astype(int)
cb_xs = np.where(cb_sat > 30)[0]
cb_x0, cb_x1 = int(cb_xs[0]), int(cb_xs[-1])
print(f"CRW Colorbar detected: y={cb_y}, x=[{cb_x0}, {cb_x1}]")

# Sample 201 colorbar entries mapping [-5.0, +5.0] °C (exclude black tick lines where brightness < 25)
cb_samples_rgb = []
cb_samples_val = []
for idx in range(201):
    cx = int(cb_x0 + (idx / 200.0) * (cb_x1 - cb_x0))
    rgb = arr_sst[cb_y, cx].astype(np.float64)
    if rgb.mean() > 25:  # skip vertical tick lines
        val = -5.0 + 10.0 * (idx / 200.0)
        cb_samples_rgb.append(rgb)
        cb_samples_val.append(val)
cb_samples_rgb = np.array(cb_samples_rgb)
cb_samples_val = np.array(cb_samples_val)

# Crop clean Earth SST texture and save for 3D WebGL (rolled so longitude 0° is centered or standard equirectangular)
# Note CRW map spans 20°E (left) to 20°E (right), i.e., 360° equirectangular from 90°N to 90°S!
sst_crop = arr_sst[y0:y1, x0:x1, :]
# Save clean equirectangular texture for Three.js (1024x512)
Image.fromarray(sst_crop).resize((1024, 512), Image.LANCZOS).save(os.path.join(DATA_OUT, 'earth_ssta_clean.png'))

# Downsample SST map to (N_lat=90, N_lon=180) and invert RGB -> exact ΔT (°C)
N_LAT, N_LON = 90, 180
sst_small = np.array(Image.fromarray(sst_crop).resize((N_LON, N_LAT), Image.BILINEAR), dtype=np.float64)

# Identify land (neutral gray ~140-155) and ice/no-data (white >240 or dark gray <80)
r_s, g_s, b_s = sst_small[:,:,0], sst_small[:,:,1], sst_small[:,:,2]
chroma = np.maximum(np.maximum(r_s, g_s), b_s) - np.minimum(np.minimum(r_s, g_s), b_s)
is_land_or_ice = ((chroma < 12) & ((r_s < 185) | (r_s > 235)))  # gray land & white ice (neutral light gray ~200-220 is 0°C ocean!)
# Wait: check 0°C band on colorbar: -0.2 to +0.2 is light gray (~205-225), land is medium gray (~145)
is_land = (chroma < 10) & (r_s > 110) & (r_s < 175)
is_ice = (chroma < 10) & (r_s > 240)
is_ocean = ~(is_land | is_ice)

# Vectorized nearest-color inversion for ocean pixels
flat_rgb = sst_small.reshape(-1, 3)
dists = np.sum((flat_rgb[:, None, :] - cb_samples_rgb[None, :, :])**2, axis=2)
nearest_idx = np.argmin(dists, axis=1)
sst_anom_grid = cb_samples_val[nearest_idx].reshape(N_LAT, N_LON)
sst_anom_grid[~is_ocean] = 0.0  # neutral anomaly over land/ice for global spherical harmonic projection

# Compute Niño 3.4 box directly from digitized map!
# Map left edge is ~20°E, spanning 360° eastward: 170°W = 190°E -> offset 170° from 20°E; 120°W = 240°E -> offset 220° from 20°E
lons_deg = (20.0 + (np.arange(N_LON) + 0.5) * (360.0 / N_LON)) % 360.0
lats_deg = 90.0 - (np.arange(N_LAT) + 0.5) * (180.0 / N_LAT)
lon_mask_n34 = (lons_deg >= 190.0) & (lons_deg <= 240.0)
lat_mask_n34 = (lats_deg >= -5.0) & (lats_deg <= 5.0)
n34_patch = sst_anom_grid[np.ix_(lat_mask_n34, lon_mask_n34)]
n34_ocean = is_ocean[np.ix_(lat_mask_n34, lon_mask_n34)]
digitized_nino34 = float(n34_patch[n34_ocean].mean()) if n34_ocean.any() else 0.0
digitized_peak_pacific = float(n34_patch[n34_ocean].max()) if n34_ocean.any() else 0.0
print(f"Digitized CRW 2 Dec 2026 Niño 3.4 mean ΔT = {digitized_nino34:+.2f} °C (peak = {digitized_peak_pacific:+.2f} °C)")

# =============================================================================
# 2. DIGITIZE NOAA SWPC SYNOPTIC CORONAL HOLE MAP (03 Dec 2026) & SDO AIA 193Å
# =============================================================================
im_sun = Image.open(os.path.join(RAW, 'swpc_synoptic_map.jpg')).convert('RGB')
# Resize to 1404 x 1020 for clean fast circle detection
W_u, H_u = 1404, 1020
arr_sun = np.array(im_sun.resize((W_u, H_u), Image.BILINEAR))

# Detect the solar disk circle: find the outer dark ring around center
# Visually from prev_sun.jpg, circle is centered near x=0.495*W, y=0.50*H, radius ~0.415*H
# Refine exact disk center & radius by locating the black circle boundary along center crosshairs
cx_init, cy_init = int(W_u * 0.495), int(H_u * 0.50)
# Scan outwards from center to find dark circle rim (R,G,B < 100) near r in [360..460]
gray_sun = arr_sun.mean(axis=2)
# Detect disk circle cleanly using 36 radial rays from rough center looking for outer rim in r=[360..460]
rim_pts = []
for ang in np.linspace(0, 2*np.pi, 72, endpoint=False):
    rs = np.arange(380, 455)
    xs_r = np.clip((cx_init + rs * np.cos(ang)).astype(int), 0, W_u - 1)
    ys_r = np.clip((cy_init + rs * np.sin(ang)).astype(int), 0, H_u - 1)
    vals = gray_sun[ys_r, xs_r]
    # Darkest point along ray in rim band
    idx_min = np.argmin(vals)
    if vals[idx_min] < 130:
        rim_pts.append((xs_r[idx_min], ys_r[idx_min]))
rim_pts = np.array(rim_pts)
# Least-squares circle fit: x^2 + y^2 = 2*cx*x + 2*cy*y + c
A_c = np.column_stack([2 * rim_pts[:,0], 2 * rim_pts[:,1], np.ones(len(rim_pts))])
b_c = rim_pts[:,0]**2 + rim_pts[:,1]**2
sol, _, _, _ = np.linalg.lstsq(A_c, b_c, rcond=None)
sun_cx, sun_cy = float(sol[0]), float(sol[1])
sun_r = float(np.sqrt(sol[2] + sun_cx**2 + sun_cy**2))
print(f"SWPC Solar Disk detected: center=({sun_cx:.1f}, {sun_cy:.1f}), R={sun_r:.1f} px")

# De-project orthographic disk (front hemisphere: lon_rel in [-90°, +90°], lat in [-90°, +90°])
# AND extract SDO AIA 193Å inverted coronal-hole darkness on the same orthographic hemisphere!
im_aia = Image.open(os.path.join(RAW, 'sdo_aia_193_latest.jpg')).convert('RGB')
arr_aia = np.array(im_aia, dtype=np.float64)
# Save clean 1024x512 equirectangular solar texture built from SDO AIA 193Å front hemisphere (mirrored smoothly to back for 3D visual completeness)
# In SDO 1024x1024 latest image, solar disk center is (512, 512) and radius is ~405 px
aia_cx, aia_cy, aia_r = 512.0, 512.0, 405.0

# Build equirectangular grids (N_LAT=90, N_LON=180) centered on Earth-facing hemisphere (lon in [-90, +90])
# Front hemisphere mask: 90 columns corresponding to [-90°, +90°]
ch_hemi = np.zeros((N_LAT, N_LON // 2), dtype=np.float64)
aia_ch_hemi = np.zeros((N_LAT, N_LON // 2), dtype=np.float64)
hemi_lons = np.linspace(-np.pi/2 + 0.02, np.pi/2 - 0.02, N_LON // 2)
hemi_lats = np.linspace(np.pi/2 - 0.02, -np.pi/2 + 0.02, N_LAT)

for il, lat in enumerate(hemi_lats):
    for jl, lon in enumerate(hemi_lons):
        # Orthographic projection: x = cos(lat)*sin(lon), y = -sin(lat) (image y down)
        ox = np.cos(lat) * np.sin(lon)
        oy = -np.sin(lat)
        # 1. SWPC synoptic solid black coronal hole detection (R,G,B < 65)
        px = int(round(sun_cx + ox * (sun_r * 0.96)))
        py = int(round(sun_cy + oy * (sun_r * 0.96)))
        if 0 <= px < W_u and 0 <= py < H_u:
            rgb_u = arr_sun[py, px]
            # Coronal hole CH 15 is filled solid black (brightness < 65, low chroma)
            if rgb_u.mean() < 65:
                ch_hemi[il, jl] = 1.0
        # 2. SDO AIA 193Å coronal hole darkness (dark EUV regions inside solar limb -> open magnetic field)
        ax = int(round(aia_cx + ox * (aia_r * 0.94)))
        ay = int(round(aia_cy + oy * (aia_r * 0.94)))
        if 0 <= ax < 1024 and 0 <= ay < 1024:
            lum = arr_aia[ay, ax].mean() / 255.0
            aia_ch_hemi[il, jl] = max(0.0, 1.0 - lum * 2.2)  # dark = strong coronal hole

# Also create a clean 1024x512 equirectangular SDO AIA 193 texture for the 3D Sun sphere
tex_h, tex_w = 512, 1024
sun_tex = np.zeros((tex_h, tex_w, 3), dtype=np.uint8)
t_lats = np.linspace(np.pi/2, -np.pi/2, tex_h)
t_lons = np.linspace(-np.pi, np.pi, tex_w)
LON_G, LAT_G = np.meshgrid(t_lons, t_lats)
# Fold longitude periodically onto front disk for seamless 360° 3D sphere texture
lon_fold = np.arcsin(np.sin(LON_G))
ox_g = np.cos(LAT_G) * np.sin(lon_fold)
oy_g = -np.sin(LAT_G)
ax_g = np.clip((aia_cx + ox_g * (aia_r * 0.95)).astype(int), 0, 1023)
ay_g = np.clip((aia_cy + oy_g * (aia_r * 0.95)).astype(int), 0, 1023)
sun_tex = arr_aia[ay_g, ax_g].astype(np.uint8)
Image.fromarray(sun_tex).save(os.path.join(DATA_OUT, 'sun_aia193_clean.jpg'), quality=92)

ch_area_frac = float(ch_hemi.mean())
print(f"SWPC 03 Dec 2026 Coronal Hole (CH 15) front-hemisphere area fraction: {ch_area_frac*100:.2f}%")

# =============================================================================
# 3. SPHERICAL HARMONIC (Y_l^m, l=1..8) MIRROR & PARITY SYMMETRY TEST
# =============================================================================
# Extract Earth Pacific-centered hemisphere (180° wide centered on 150°W = 210°E -> [120°E .. 300°E / 60°W])
# Map indices for 120°E to 300°E:
pacific_cols = np.where((lons_deg >= 120.0) & (lons_deg <= 300.0))[0]
if len(pacific_cols) != N_LON // 2:
    pacific_cols = pacific_cols[:N_LON // 2]
earth_pac_hemi = sst_anom_grid[:, pacific_cols]  # shape (90, 90)
earth_pac_ocean = is_ocean[:, pacific_cols]

# Embed both front hemispheres onto full 360° spheres (padding far side with 0) for orthonormal Y_l^m projection
sun_sphere = np.zeros((N_LAT, N_LON), dtype=np.float64)
earth_sphere = np.zeros((N_LAT, N_LON), dtype=np.float64)
sun_sphere[:, N_LON//4 : 3*N_LON//4] = ch_hemi
earth_sphere[:, N_LON//4 : 3*N_LON//4] = earth_pac_hemi

# Compute real spherical harmonic coefficients C_{l,m} for l = 1..8 (area-weighted by sin(theta))
theta_1d = np.linspace(0.02, np.pi - 0.02, N_LAT)   # colatitude [0..pi]
phi_1d = np.linspace(0, 2*np.pi, N_LON, endpoint=False)
PHI, THETA = np.meshgrid(phi_1d, theta_1d)
d_omega = np.sin(THETA) * (np.pi / N_LAT) * (2 * np.pi / N_LON)

def sh_coeffs(field, lmax=8):
    coeffs = []
    power_by_l = []
    for l in range(1, lmax + 1):
        l_pow = 0.0
        for m in range(-l, l + 1):
            # scipy.special.sph_harm_y(l, m, theta, phi)
            Y_lm = sph_harm_y(l, abs(m), THETA, PHI)
            if m > 0:
                Y_real = np.sqrt(2.0) * np.real(Y_lm)
            elif m < 0:
                Y_real = np.sqrt(2.0) * np.imag(Y_lm)
            else:
                Y_real = np.real(Y_lm)
            c = float(np.sum(field * Y_real * d_omega))
            coeffs.append(c)
            l_pow += c * c
        power_by_l.append(float(np.sqrt(l_pow / (2*l + 1))))
    return np.array(coeffs), power_by_l

c_sun, pow_sun = sh_coeffs(sun_sphere, lmax=8)
c_earth, pow_earth = sh_coeffs(earth_sphere, lmax=8)

# Parity / Mirror versions of Earth SST hemisphere:
# 1. Direct (no mirror)
# 2. North-South mirror (theta -> pi - theta, flipud)
# 3. East-West mirror (phi -> -phi, fliplr)
# 4. Full Point Parity / Antipodal Mirror (flipud + fliplr)
earth_ns = earth_sphere[::-1, :]
earth_ew = np.zeros_like(earth_sphere)
earth_ew[:, N_LON//4 : 3*N_LON//4] = earth_pac_hemi[:, ::-1]
earth_parity = np.zeros_like(earth_sphere)
earth_parity[:, N_LON//4 : 3*N_LON//4] = earth_pac_hemi[::-1, ::-1]

c_earth_ns, _ = sh_coeffs(earth_ns, lmax=8)
c_earth_ew, _ = sh_coeffs(earth_ew, lmax=8)
c_earth_parity, _ = sh_coeffs(earth_parity, lmax=8)

r_sh_direct = float(pearsonr(c_sun, c_earth)[0])
r_sh_ns = float(pearsonr(c_sun, c_earth_ns)[0])
r_sh_ew = float(pearsonr(c_sun, c_earth_ew)[0])
r_sh_parity = float(pearsonr(c_sun, c_earth_parity)[0])

# Also test direct & mirror correlations across all 360° longitude shifts of Earth SST against Sun CH 15
# AND compute 1,000-trial random spherical shift/permutation null test (H0) for empirical p-value!
best_lon_r = -1.0
best_lon_deg = 0.0
lon_sweep = []
for shift in range(0, N_LON, 2):
    rolled_e = np.roll(sst_anom_grid, shift, axis=1)
    # Mirror N-S and compare front hemisphere
    e_hemi_test = rolled_e[:, N_LON//4 : 3*N_LON//4]
    mask = (e_hemi_test != 0.0)
    if mask.sum() > 200:
        r_d = float(np.corrcoef(ch_hemi[mask], e_hemi_test[mask])[0, 1])
        r_m = float(np.corrcoef(ch_hemi[mask], e_hemi_test[::-1, :][mask])[0, 1])
    else:
        r_d, r_m = 0.0, 0.0
    deg = shift * (360.0 / N_LON)
    lon_sweep.append({'deg': round(deg, 1), 'r_direct': round(r_d, 4), 'r_ns_mirror': round(r_m, 4)})
    if abs(r_m) > abs(best_lon_r):
        best_lon_r = r_m
        best_lon_deg = deg

# 1,000-trial Monte Carlo random spherical phase rotation null test on Y_l^m coefficients
rng = np.random.default_rng(20261203)
null_corrs = []
# Within each degree l, randomly rotate the (2l+1) m-components (exact SO(3) isotropic null!)
for _ in range(1000):
    c_rot = np.zeros_like(c_earth)
    idx_c = 0
    for l in range(1, 9):
        dim = 2 * l + 1
        vec = c_earth[idx_c : idx_c + dim]
        # Random orthogonal matrix Q in O(2l+1) preserves exact power spectrum per degree l!
        M_rand = rng.standard_normal((dim, dim))
        Q, _ = np.linalg.qr(M_rand)
        c_rot[idx_c : idx_c + dim] = Q @ vec
        idx_c += dim
    null_corrs.append(abs(float(pearsonr(c_sun, c_rot)[0])))
null_corrs = np.array(null_corrs)

obs_best_sh = max(abs(r_sh_direct), abs(r_sh_ns), abs(r_sh_ew), abs(r_sh_parity))
p_val_direct = float(np.mean(null_corrs >= abs(r_sh_direct)))
p_val_ns = float(np.mean(null_corrs >= abs(r_sh_ns)))
p_val_best = float(np.mean(null_corrs >= obs_best_sh))

print("\n=== SPHERICAL HARMONIC (Y_l^m, l=1..8) MIRROR SYMMETRY TEST ===")
print(f"  r_SH (Direct):         {r_sh_direct:+.4f} (p = {p_val_direct:.3f})")
print(f"  r_SH (N-S Mirror):     {r_sh_ns:+.4f} (p = {p_val_ns:.3f})")
print(f"  r_SH (E-W Mirror):     {r_sh_ew:+.4f}")
print(f"  r_SH (Parity Mirror):  {r_sh_parity:+.4f}")
print(f"  Best |r_SH| p-value (1,000 SO-preserving null trials): p = {p_val_best:.3f}")
print(f"  Power spectrum by l (Sun):   {[round(x, 4) for x in pow_sun]}")
print(f"  Power spectrum by l (Earth): {[round(x, 4) for x in pow_earth]}")

# =============================================================================
# 4. 76-YEAR (1950–2026) SOLAR CYCLE TERMINATORS vs. ENSO (LEAMON ET AL. 2021/2023)
# =============================================================================
# Parse NOAA CPC ONI (1950–2026)
seas_to_month = {'DJF':1,'JFM':2,'FMA':3,'MAM':4,'AMJ':5,'MJJ':6,'JJA':7,'JAS':8,'ASO':9,'SON':10,'OND':11,'NDJ':12}
oni_map = {}
with open(os.path.join(RAW, 'noaa_cpc_oni.txt'), encoding='utf-8') as f:
    for line in f.readlines()[1:]:
        parts = line.split()
        if len(parts) >= 4 and parts[0] in seas_to_month:
            ym = f"{int(parts[1]):04d}-{seas_to_month[parts[0]]:02d}"
            oni_map[ym] = float(parts[3])

# Parse NOAA SWPC Solar Cycle JSON (1950–2026)
sc_raw = json.load(open(os.path.join(RAW, 'swpc_solar_cycle.json'), encoding='utf-8'))
ssn_map = {}
f107_map = {}
for row in sc_raw:
    ym = row.get('time-tag', '')
    if ym >= '1950-01':
        ssn_map[ym] = float(row.get('ssn', 0.0))
        f107_map[ym] = float(row.get('f10.7', 0.0))

common_yms = sorted(set(oni_map.keys()) & set(ssn_map.keys()))
ts_years = [int(ym[:4]) + (int(ym[5:7]) - 0.5) / 12.0 for ym in common_yms]
ts_oni = np.array([oni_map[ym] for ym in common_yms])
ts_ssn = np.array([ssn_map[ym] for ym in common_yms])

# Compute Hilbert Phase Locking Value (PLV) & Lagged Cross-Correlation (0..36 months)
# Detrend & extract analytic phases
h_ssn = hilbert(ts_ssn - ts_ssn.mean())
h_oni = hilbert(ts_oni - ts_oni.mean())
phase_diff = np.angle(h_ssn) - np.angle(h_oni)
plv = float(np.abs(np.mean(np.exp(1j * phase_diff))))

best_lag_m = 0
best_lag_r = 0.0
for lag in range(-24, 37):
    if lag >= 0:
        a, b = ts_ssn[:len(ts_ssn)-lag] if lag > 0 else ts_ssn, ts_oni[lag:]
    else:
        a, b = ts_ssn[-lag:], ts_oni[:len(ts_oni)+lag]
    r_l = float(pearsonr(a, b)[0])
    if abs(r_l) > abs(best_lag_r):
        best_lag_r = r_l
        best_lag_m = lag

# Leamon, McIntosh et al. (2021, 2023) Solar Cycle Terminator dates (exact historical Hale terminators)
terminators = [
    ("SC 19→20", "1966-08"),
    ("SC 20→21", "1978-02"),
    ("SC 21→22", "1988-05"),
    ("SC 22→23", "1998-03"),
    ("SC 23→24", "2011-02"),
    ("SC 24→25", "2021-12"),
]
terminator_results = []
for label, ym_t in terminators:
    if ym_t in common_yms:
        i = common_yms.index(ym_t)
        pre_12 = float(np.max(ts_oni[max(0, i-12):i+1]))
        post_12 = float(np.min(ts_oni[i:min(len(ts_oni), i+18)]))
        delta = post_12 - pre_12
        terminator_results.append({
            'cycle': label,
            'date': ym_t,
            'pre_peak_oni': round(pre_12, 2),
            'post_trough_oni': round(post_12, 2),
            'delta_oni': round(delta, 2)
        })

mean_term_drop = float(np.mean([x['delta_oni'] for x in terminator_results]))
print(f"\n=== 76-YEAR (1950–2026) SOLAR CYCLE vs. ENSO (N={len(common_yms)} months) ===")
print(f"  Latest NOAA CPC ONI ({common_yms[-1]}): {ts_oni[-1]:+.2f} °C | Latest SSN: {ts_ssn[-1]:.1f}")
print(f"  Hilbert Phase Locking Value (PLV): {plv:.4f}")
print(f"  Max Lagged Correlation: r = {best_lag_r:+.4f} at lag = {best_lag_m:+d} months")
print(f"  Leamon et al. (2021/2023) Solar Terminators (mean ΔONI = {mean_term_drop:+.2f} °C):")
for tr in terminator_results:
    print(f"    {tr['cycle']} ({tr['date']}): Pre-peak {tr['pre_peak_oni']:+.2f} -> Post-trough {tr['post_trough_oni']:+.2f} (Δ = {tr['delta_oni']:+.2f} °C)")

# Latest Kp
kp_raw = json.load(open(os.path.join(RAW, 'swpc_kp_index.json'), encoding='utf-8'))
latest_kp = kp_raw[-1]

# Save compact verified analysis JSON for Phase 2 (Audio) and Phase 3 (3D WebGL)
analysis = {
    'metadata': {
        'generated_utc': '2026-12-03',
        'sun_source': 'NOAA SWPC Synoptic Map (03 Dec 2026 13:30 UT, CH 15) + NASA SDO AIA 193A',
        'earth_source': 'NOAA Coral Reef Watch Daily 5km SST Anomaly v3.1 (02 Dec 2026) + NOAA CPC ONI (1950-2026)',
        'kp_latest': latest_kp,
        'latest_ym': common_yms[-1],
        'latest_oni_c': round(float(ts_oni[-1]), 2),
        'latest_ssn': round(float(ts_ssn[-1]), 1),
        'digitized_nino34_c': round(digitized_nino34, 2),
        'digitized_peak_pacific_c': round(digitized_peak_pacific, 2),
        'coronal_hole_area_pct': round(ch_area_frac * 100.0, 2),
    },
    'spherical_harmonics_l1_8': {
        'lmax': 8,
        'r_direct': round(r_sh_direct, 4),
        'p_direct': round(p_val_direct, 4),
        'r_ns_mirror': round(r_sh_ns, 4),
        'p_ns_mirror': round(p_val_ns, 4),
        'r_ew_mirror': round(r_sh_ew, 4),
        'r_parity_mirror': round(r_sh_parity, 4),
        'p_best_so3_null_1000': round(p_val_best, 4),
        'sun_power_by_l': [round(x, 5) for x in pow_sun],
        'earth_power_by_l': [round(x, 5) for x in pow_earth],
        'best_lon_mirror_r': round(best_lon_r, 4),
        'best_lon_mirror_deg': round(best_lon_deg, 1),
        'lon_sweep': lon_sweep[::3],  # every 12 degrees for compact UI plot
    },
    'hale_terminator_enso_1950_2026': {
        'n_months': len(common_yms),
        'hilbert_plv': round(plv, 4),
        'best_lag_months': best_lag_m,
        'best_lag_r': round(best_lag_r, 4),
        'mean_terminator_delta_oni': round(mean_term_drop, 2),
        'terminators': terminator_results,
        # Subsample every 6 months for sleek 3D HUD sparkline
        'spark_years': [round(ts_years[i], 2) for i in range(0, len(ts_years), 6)],
        'spark_oni': [round(float(ts_oni[i]), 2) for i in range(0, len(ts_oni), 6)],
        'spark_ssn': [round(float(ts_ssn[i]), 1) for i in range(0, len(ts_ssn), 6)],
    }
}

out_json = os.path.join(DATA_OUT, 'solar_enso_analysis.json')
with open(out_json, 'w', encoding='utf-8') as f:
    json.dump(analysis, f, indent=2)
print(f"\nSUCCESS: Saved {out_json} ({os.path.getsize(out_json):,} bytes)")
