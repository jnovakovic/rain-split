#!/usr/bin/env python3
"""Rain app Split: hourly data update.

Reads the previous data.json (if given), fetches DHMZ radar, DHMZ ALADIN-HR4
rain maps, DHMZ station observations and ECMWF IFS open data, puts everything
on the app's 98 x 140 map grid and writes a new data.json covering
24 h back to 72 h ahead.

usage: python3 update.py --prev data.json --out data.json [--skip-ecmwf]
Needs: numpy, scipy, pillow, eccodes.  Network: vrijeme.hr, prognoza.hr,
meteo.hr, data.ecmwf.int.
"""
from gauges import get_gauges
from runs import ALADIN_READER, aladin_runs, ec_latest, ALADIN, ICON2I, icon_latest
import zoneinfo
import argparse, concurrent.futures as cf, datetime as dt, email.utils, hashlib
import html, io, json, os, re, subprocess, sys, tempfile, time
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.ndimage import map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__))
UTC = dt.timezone.utc

# ---------- app map grid: 390 x 560 px map, 4 px cells ----------
NX, NY = 98, 140
_yy, _xx = np.mgrid[0:NY, 0:NX] * 4.0 + 2
LON = 16.0 + _xx / 390 * 1.08
LAT = 44.110 - _yy * 0.002006
TOWNS = {"Drniš": (16.155, 43.862), "Sinj": (16.636, 43.701), "Trogir": (16.251, 43.516),
         "Split": (16.44, 43.508), "Omiš": (16.689, 43.444), "Supetar": (16.548, 43.383),
         "Bol": (16.655, 43.262), "Makarska": (17.018, 43.297), "Hvar": (16.441, 43.172),
         "Jelsa": (16.698, 43.161), "Komiža": (16.093, 43.044)}
STATIONS = {"Split-Marjan": "Split", "Sinj": "Sinj", "Makarska": "Makarska", "Hvar": "Hvar", "Komiža": "Komiža"}
SPLIT_CELL = (int(round((44.110 - 43.508) / 0.002006 / 4 - 0.5)), int(round((16.44 - 16.0) / 1.08 * 390 / 4 - 0.5)))
LEVELS = [0, 0.1, 0.3, 0.6, 1, 2, 3, 5, 8, 12, 20, 35, 50]   # mm/h class lower bounds

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)

# ---------- HTTP via curl (works through the session proxy) ----------
def fetch(url, rng=None, tries=8, head=False):
    for t in range(tries):
        with tempfile.NamedTemporaryFile(delete=False) as tf:
            out = tf.name
        cmd = ["curl", "-sS", "-m", "90", "-D", out + ".h", "-o", out, url]
        if rng: cmd[1:1] = ["-r", rng]
        if head: cmd[1:1] = ["-I"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        hdr = open(out + ".h", errors="ignore").read() if os.path.exists(out + ".h") else ""
        codes = re.findall(r"HTTP/\S+ (\d{3})", hdr)
        code = codes[-1] if codes else "000"
        body = open(out, "rb").read() if os.path.exists(out) else b""
        for p in (out, out + ".h"):
            if os.path.exists(p): os.remove(p)
        if code in ("200", "206") and (head or body):
            return body, hdr
        if code == "404":
            return None, hdr
        time.sleep(2 + 2 * t)
    raise RuntimeError("download failed: " + url)

def last_modified(hdr):
    m = re.findall(r"(?im)^last-modified:\s*(.+)$", hdr)
    return email.utils.parsedate_to_datetime(m[-1].strip()).astimezone(UTC) if m else None

def hour_key(t):  # datetime -> 'YYYY-MM-DDTHH:00Z'
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:00Z")

# ---------- encoding ----------
def rle(field):
    """mm/h field -> run-length string: class letter A.. + run length in base 36"""
    cls = np.searchsorted(LEVELS, field, side="right") - 1
    cls[field < 0.1] = 0
    flat = cls.ravel().astype(int); out = []
    start = 0
    for i in range(1, len(flat) + 1):
        if i == len(flat) or flat[i] != flat[start]:
            out.append(chr(65 + int(flat[start])) + np.base_repr(i - start, 36).lower()); start = i
    return "".join(out)

VERIFY_TOWNS = ["Split", "Sinj", "Makarska", "Hvar", "Komiža"]
def town_vals(field):
    """Rain at each station town: the mean of 3 x 3 cells (about 3 km) round it."""
    out = {}
    for n in VERIFY_TOWNS:
        lo, la = TOWNS[n]
        j = int(round((44.110 - la) / 0.002006 / 4 - 0.5)); i = int(round((lo - 16.0) / 1.08 * 390 / 4 - 0.5))
        if 0 <= j < NY and 0 <= i < NX: out[n] = round(float(field[max(0, j - 1):j + 2, max(0, i - 1):i + 2].mean()), 2)
    return out

def split_val(field):
    j, i = SPLIT_CELL
    return round(float(field[max(0, j - 1):j + 2, max(0, i - 1):i + 2].mean()), 2)

# ---------- colour-scale image reading ----------
def design(lat, lon):
    a = lat - 44; o = lon - 16
    return np.stack([np.ones_like(a), o, a, o * o, a * a, o * a], -1)

ALADIN_DRY = np.array([[239, 239, 219], [255, 255, 255]], float)   # plain land and sea on the ALADIN maps

def value_image(img, bar_cols, bar_vals, thr, box_pad, missing=0.0, dry=None):
    """Colour -> value. With `dry` given, only those background colours count as no rain; every other pixel
    that is not on the colour bar (label boxes, text, borders, grid lines) is filled from the nearest real pixel."""
    flat = img.reshape(-1, 3).astype(int); key = flat[:, 0] * 65536 + flat[:, 1] * 256 + flat[:, 2]
    uk, inv = np.unique(key, return_inverse=True)
    cols = np.stack([uk // 65536, (uk // 256) % 256, uk % 256], 1).astype(float)
    d = ((cols[:, None, :] - bar_cols[None, :, :]) ** 2).sum(-1); k = d.argmin(1); dm = d.min(1)
    val = np.where(dm <= thr ** 2, bar_vals[k], missing)
    mx = cols.max(1); mn = cols.min(1)
    grey = (dm > thr ** 2) & ((mx - mn) < 12) & (mx < 175)
    if missing is not None and not (isinstance(missing, float) and missing == 0.0): grey = grey | (dm > thr ** 2)
    if dry is not None:
        isdry = ((cols[:, None, :] - dry[None]) ** 2).sum(-1).min(1) <= 4 ** 2
        grey = grey | ((dm > thr ** 2) & ~isdry)
    v = val[inv].reshape(img.shape[:2]); g = grey[inv].reshape(img.shape[:2])
    unk = g | ndimage.binary_dilation(img.max(2) < 60, iterations=box_pad)
    idx = ndimage.distance_transform_edt(unk, return_distances=False, return_indices=True)
    return v[idx[0], idx[1]]

def to_grid(vimg, fitfile):
    f = json.load(open(os.path.join(HERE, fitfile))); D = design(LAT, LON)
    # average 3x3 source samples per 4 px cell for smoother fields
    out = np.zeros(LAT.shape)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            Dd = design(LAT + dy * 0.0027, LON + dx * 0.0037)
            X = np.clip(np.round(Dd @ np.array(f["cx"])).astype(int), 0, vimg.shape[1] - 1)
            Y = np.clip(np.round(Dd @ np.array(f["cy"])).astype(int), 0, vimg.shape[0] - 1)
            out += vimg[Y, X]
    return out / 9

def radar_bar(img):
    labs = [0.1, 0.25, 0.5, 1, 2.5, 5, 10, 15, 20, 35, 50, 75, 100, 150, 200, 250]
    bx = np.arange(0, 676)
    return img[724, bx].astype(float), np.exp(np.interp(bx, np.arange(len(labs)) * 43, np.log(labs)))

def aladin_bar(img):
    ys = np.arange(110, 608)
    vals = np.where(ys <= 594, 1 + (594 - ys) / ((594 - 113) / 29), 1 - (ys - 594) / (607 - 594) * 0.8)
    return img[ys, 679].astype(float), vals

# ALADIN 2 m temperature map (same projection as the rain map) and 10 m wind map of the Split area
def aladin_temps(img):
    ys = np.arange(113, 608)
    bar = img[ys, 676].astype(float); vals = 45 - (ys - 113) / (607 - 113) * 75
    v = value_image(img, bar, vals, 12, 6, missing=np.nan)
    f = json.load(open(os.path.join(HERE, "ala_fit.json"))); out = {}
    for n, (lo, la) in TOWNS.items():
        D = design(la, lo); x = int(round(D @ np.array(f["cx"]))); y = int(round(D @ np.array(f["cy"])))
        w = v[y - 2:y + 3, x - 2:x + 3]
        out[n] = round(float(np.nanmedian(w)), 1) if np.isfinite(w).any() else None
    return out

WCOL = np.array([[255, 255, 255], [243, 240, 225], [3, 160, 255], [6, 211, 136], [162, 231, 0], [231, 222, 0], [231, 178, 0], [240, 132, 14], [250, 60, 56], [240, 5, 134]], float)
WBIN = [(0, 3.4), (0, 3.4), (3.4, 5.5), (5.5, 8), (8, 10.8), (10.8, 13.9), (13.9, 17.2), (17.2, 24.5), (24.5, 32.7), (32.7, 40)]
def aladin_wind(img, lon=16.44, lat=43.508):
    x = int(round(138 + (lon - 16.0) * 344.3)); y = int(round(122 + (43.8 - lat) * 466))
    win = img[y - 8:y + 9, x - 8:x + 9].reshape(-1, 3).astype(float)
    d = ((win[:, None, :] - WCOL[None]) ** 2).sum(-1); k = d.argmin(1); ok = d.min(1) <= 30 ** 2
    if not ok.any(): return None
    lo, hi = WBIN[np.bincount(k[ok], minlength=len(WCOL)).argmax()]
    s_ = img.sum(2); grey = (np.abs(img - 105) < 8).all(2)
    lab, _ = ndimage.label((s_ < 230) & ~grey, structure=np.ones((3, 3))); vecs = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        cy = (sl[0].start + sl[0].stop) / 2; cx = (sl[1].start + sl[1].stop) / 2
        if (cx - x) ** 2 + (cy - y) ** 2 > 32 ** 2: continue
        yy, xx = np.nonzero(lab[sl] == i)
        if not 18 <= len(yy) <= 40 or not 8 <= max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) <= 14: continue
        q = np.stack([xx, -yy], 1).astype(float); q -= q.mean(0)
        _, sv, vt = np.linalg.svd(q, full_matrices=False); ax = vt[0]
        if sv[1] / sv[0] > 0.6: continue
        pr = q @ ax; perp = np.abs(q @ np.array([-ax[1], ax[0]]))
        if (pr > 0).any() and (pr < 0).any() and perp[pr > 0].mean() < perp[pr < 0].mean(): ax = -ax   # the head is the wider end
        vecs.append(ax)
    wd = None
    if vecs:
        v = np.mean(vecs, 0); wd = int(round((np.degrees(np.arctan2(v[0], v[1])) + 180) % 360))   # from-direction
    return {"lo": lo, "hi": hi, "wd": wd}

# slot convention: key T = the hour ending at T (UTC). The app labels it by its start.
# ---------- sources ----------
def get_radar(url="https://vrijeme.hr/kompozit-stat.png"):
    body, hdr = fetch(url)
    if not body: return None, None
    img = np.array(Image.open(io.BytesIO(body)).convert("RGB"))
    bc, bv = radar_bar(img)
    field = to_grid(value_image(img, bc, bv, 18, 2), "radar_fit.json")
    return last_modified(hdr), field

def get_aladin(status):
    """Reads what is new on prognoza.hr. Rain, temperature and wind maps go up at different times,
    so each is taken only when its maps belong to the newest rain run."""
    runs = aladin_runs()
    run = runs.get("rain")
    if not run: raise RuntimeError("ALADIN rain maps not found")
    do_rain = run != status.get("aladin_run") or status.get("aladin_reader") != ALADIN_READER
    do_temp = runs.get("temp") == run and (do_rain or run != status.get("aladin_temp_run"))
    do_wind = runs.get("wind") == run and (do_rain or run != status.get("aladin_wind_run"))
    log("ALADIN run", run, "rain" if do_rain else "", "temp" if do_temp else "", "wind" if do_wind else "")
    if not (do_rain or do_temp or do_wind): return run, {}, {}
    def img(url):
        b, _ = fetch(url)
        return np.array(Image.open(io.BytesIO(b)).convert("RGB"))
    def one(k):
        out = {}
        if do_rain:
            im = img(f"{ALADIN}/web_ob_uk_{k:02d}.png"); bc, bv = aladin_bar(im)
            out["rain"] = to_grid(value_image(im, bc, bv, 14, 2, dry=ALADIN_DRY), "ala_fit.json")
        try:
            if do_temp: out["temps"] = aladin_temps(img(f"{ALADIN}/web_t02m_{k:02d}.png"))
            if do_wind: out["wind"] = aladin_wind(img(f"{ALADIN}/web_uv10_SPLI_{k:02d}.png"))
        except Exception as e:
            log("ALADIN temp/wind", k, e)
        return k, out
    with cf.ThreadPoolExecutor(6) as ex:
        res = dict(ex.map(one, range(1, 73)))
    r0 = dt.datetime.fromisoformat(run)
    done = {"aladin_run": do_rain, "aladin_temp_run": do_temp, "aladin_wind_run": do_wind}
    return run, {hour_key(r0 + dt.timedelta(hours=k)): v for k, v in res.items()}, done

ZAGREB = zoneinfo.ZoneInfo("Europe/Zagreb")
STATION_URL = "https://meteo.hr/podaci.php?section=podaci_vrijeme&param=hrvatska1_n"

def get_stations(local_hour=None):
    """Station table now, or for one of the last 24 hours (local_hour 0-23)."""
    body, _ = fetch(STATION_URL + (f"&sat={local_hour:02d}" if local_hour is not None else ""))
    s = body.decode("utf-8", "ignore")
    m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})\.? u (\d{1,2}) h", s)
    when = None
    if m:
        d, mo, y, h = map(int, m.groups())
        when = dt.datetime(y, mo, d, h, tzinfo=ZAGREB).astimezone(UTC)
    def num(x):
        try: return float(x.replace(",", "."))
        except ValueError: return None
    rows = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
        cells = [html.unescape(re.sub("<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if len(cells) < 5: continue
        name = re.sub(r"\s+A$", "", cells[0])            # automatic stations end in " A" (Makarska A, Hvar A)
        if name.startswith("Split-Marjan"): name = "Split-Marjan"   # sometimes written "Split-Marjan-Marjan A"
        rows.setdefault(name, {"wd": cells[1] if cells[1] not in ("-", "") else None,
                               "ws": num(cells[2]), "t": num(cells[3]), "state": cells[4]})
        if len(cells) >= 8:                                # the detailed table: humidity %, pressure hPa
            rows[name].update(rh=num(cells[4]), p=num(cells[5]))
    obs = {STATIONS[n]: v for n, v in rows.items() if n in STATIONS}
    sp, ap = obs.get("Split"), rows.get("Split-aerodrom")
    if sp and ap and sp["ws"] is None and ap["ws"] is not None:   # Marjan's wind sensor is sometimes out
        sp.update(wd=ap["wd"], ws=ap["ws"], wsrc="Split airport")
    return when, obs

def backfill(hours, now):
    """Past 24 h: fill hours that have no radar map or no station readings, from DHMZ's hourly archives
    (radar composite at each full hour, station table for each hour)."""
    todo_r, todo_s = [], []
    for i in range(1, 25):
        t = (now - dt.timedelta(hours=i)).replace(minute=0, second=0, microsecond=0)   # reading time (UTC)
        k = hour_key(t + dt.timedelta(hours=1)); h = hours.get(k, {})
        if "radar" not in h or "radar" not in (h.get("tr") or {}): todo_r.append(t)
        if not (h.get("obs") or {}).get("Split"): todo_s.append(t)
    def radar(t):
        loc = t.astimezone(ZAGREB)
        try:
            rt, f = get_radar(f"https://vrijeme.hr/radari/kompozit_{loc:%H}00.png")
        except Exception as e:
            log("radar archive", loc, e); return t, None
        if rt is None or abs((rt - t).total_seconds()) > 40 * 60: return t, None   # not this day's image
        return t, f
    def stations(t):
        loc = t.astimezone(ZAGREB)
        try:
            when, obs = get_stations(loc.hour)
        except Exception as e:
            log("station archive", loc, e); return t, None
        return t, obs if when == t and obs else None
    with cf.ThreadPoolExecutor(4) as ex:
        rr = list(ex.map(radar, todo_r)); ss = list(ex.map(stations, todo_s))
    nr = ns = 0
    for t, f in rr:
        if f is None: continue
        k = hour_key(t + dt.timedelta(hours=1)); h = hours.setdefault(k, {"t": k})
        h["radar"] = rle(f); h.setdefault("split", {})["radar"] = split_val(f); h.setdefault("tr", {})["radar"] = town_vals(f); nr += 1
    for t, obs in ss:
        if not obs: continue
        k = hour_key(t + dt.timedelta(hours=1)); h = hours.setdefault(k, {"t": k})
        h["obs"] = {**h.get("obs", {}), **obs}; ns += 1
    log("backfilled", nr, "radar hours,", ns, "station hours")

# ECMWF ------------------------------------------------------------------
EC = "https://data.ecmwf.int/forecasts"
def ec_url(run, step, res):
    d = run.strftime("%Y%m%d"); h = run.strftime("%H")
    stem = f"{EC}/{d}/{h}z/ifs/{res}/oper/{run.strftime('%Y%m%d%H')}0000-{step}h-oper-fc"
    return stem + ("-sfc" if res == "0p1" else "")

def ec_plan(run, jobs):
    """jobs: (step, param, res) -> byte ranges, from each file's index (one index download per file)."""
    idx = {}
    def get_idx(key):
        st, res = key
        body, _ = fetch(ec_url(run, st, res) + ".index")
        return key, [json.loads(l) for l in body.decode().splitlines()]
    with cf.ThreadPoolExecutor(8) as ex:
        idx = dict(ex.map(get_idx, sorted({(st, res) for st, _, res in jobs})))
    plan = {}
    for st, param, res in jobs:
        d = next(d for d in idx[(st, res)] if d["param"] == param and d.get("levtype", "sfc") == "sfc")
        plan[(st, param, res)] = (ec_url(run, st, res) + ".grib2", d["_offset"], d["_length"])
    return plan

def ec_download(plan, chunk=1_000_000):
    pieces = []
    for key, (url, o, l) in plan.items():
        for a in range(0, l, chunk):
            pieces.append((key, a, url, o + a, o + min(l, a + chunk) - 1))
    def get(p):
        key, a, url, s0, s1 = p
        body, _ = fetch(url, f"{s0}-{s1}")
        if len(body) != s1 - s0 + 1: raise RuntimeError("short read " + url)
        return key, a, body
    parts = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for key, a, body in ex.map(get, pieces):
            parts.setdefault(key, {})[a] = body
    return {k: b"".join(v[a] for a in sorted(v)) for k, v in parts.items()}

def ec_decode(msg):
    import eccodes
    g = eccodes.codes_new_from_message(msg)
    ni, nj = eccodes.codes_get(g, "Ni"), eccodes.codes_get(g, "Nj")
    v = eccodes.codes_get_values(g).reshape(nj, ni)
    la1 = eccodes.codes_get(g, "latitudeOfFirstGridPointInDegrees")
    lo1 = eccodes.codes_get(g, "longitudeOfFirstGridPointInDegrees")
    dd = eccodes.codes_get(g, "iDirectionIncrementInDegrees")
    eccodes.codes_release(g)
    j0 = int(round((la1 - 44.4) / dd)); j1 = int(round((la1 - 42.7) / dd)) + 1
    i0 = int(round(((15.7 - lo1) % 360) / dd)); i1 = i0 + int(round(1.7 / dd)) + 1
    return {"a": v[j0:j1, i0:i1], "la0": la1 - j0 * dd, "lo0": 15.7, "d": dd}

def ec_sample(fld, lat, lon):
    J = (fld["la0"] - np.asarray(lat)) / fld["d"]; I = (np.asarray(lon) - fld["lo0"]) / fld["d"]
    return map_coordinates(fld["a"], [np.atleast_1d(J).ravel(), np.atleast_1d(I).ravel()], order=1).reshape(np.shape(lat))

def get_ecmwf(prev_run, now):
    run = ec_latest(now)
    if run is None: log("no ECMWF run found"); return None, None
    if prev_run == run.isoformat():
        log("ECMWF run unchanged", run); return run, None
    log("ECMWF new run", run)
    steps = list(range(0, 76, 3))
    jobs = [(s, p, "0p1") for s in steps for p in ("tp", "2t", "10u", "10v", "tcc")]   # all at 0.1 deg (9 km)
    t0 = time.time()
    raw = ec_download(ec_plan(run, jobs))
    res = {(s, p): ec_decode(b) for (s, p, r), b in raw.items()}
    log("ECMWF fields fetched", len(res), f"{sum(map(len, raw.values()))/1e6:.0f} MB in {time.time()-t0:.0f} s")
    out = {}
    tl = [TOWNS[n][1] for n in TOWNS]; tg = [TOWNS[n][0] for n in TOWNS]
    for s0, s1 in zip(steps[:-1], steps[1:]):
        rate0 = np.clip((res[(s1, "tp")]["a"] - res[(s0, "tp")]["a"]) * 1000 / (s1 - s0), 0, None)
        rf = dict(res[(s1, "tp")]); rf["a"] = rate0
        grid = ec_sample(rf, LAT, LON)
        for h in range(s0 + 1, s1 + 1):
            w = (h - s0) / (s1 - s0)
            def lerp(p, lat, lon):
                return (1 - w) * ec_sample(res[(s0, p)], lat, lon) + w * ec_sample(res[(s1, p)], lat, lon)
            t2 = lerp("2t", np.array(tl), np.array(tg)) - 273.15
            u = float(lerp("10u", 43.508, 16.44)); v = float(lerp("10v", 43.508, 16.44))
            tcc = lerp("tcc", LAT[::7, ::7], LON[::7, ::7])
            out[hour_key(run + dt.timedelta(hours=h))] = {
                "rain": grid,
                "temps": {n: round(float(x), 1) for n, x in zip(TOWNS, t2)},
                "ws": round((u * u + v * v) ** 0.5, 1),
                "wd": int(round((np.degrees(np.arctan2(-u, -v)) + 360) % 360)),
                "cloud": "".join(str(int(min(9, max(0, round(c * 9))))) for c in tcc.ravel()),
            }
    return run, out

# ICON-2I (ItaliaMeteo, 2.2 km) ----------------------------------------------
ICON_FILES = {"tp": ("TOT_PREC", "surface-0"), "t2": ("T_2M", "heightAboveGround-2"),
              "u": ("U_10M", "heightAboveGround-10"), "v": ("V_10M", "heightAboveGround-10"), "cc": ("CLCT", "surface-0")}

def icon_fields(blob):
    """All 73 hourly messages of one ICON-2I file, cropped to the map area: list of (step, field dict)."""
    import eccodes
    out = []
    with tempfile.NamedTemporaryFile(suffix=".grib") as f:
        f.write(blob); f.flush()
        with open(f.name, "rb") as fh:
            while True:
                g = eccodes.codes_grib_new_from_file(fh)
                if g is None: break
                ni, nj = eccodes.codes_get(g, "Ni"), eccodes.codes_get(g, "Nj")
                la1 = eccodes.codes_get(g, "latitudeOfFirstGridPointInDegrees"); la2 = eccodes.codes_get(g, "latitudeOfLastGridPointInDegrees")
                lo1 = eccodes.codes_get(g, "longitudeOfFirstGridPointInDegrees")
                di = eccodes.codes_get(g, "iDirectionIncrementInDegrees"); dj = eccodes.codes_get(g, "jDirectionIncrementInDegrees")
                es = str(eccodes.codes_get(g, "endStep")); step = int(re.match(r"\d+", es).group()) // (60 if es.endswith("m") else 1)
                v = eccodes.codes_get_values(g).reshape(nj, ni)
                eccodes.codes_release(g)
                if la1 < la2: v = v[::-1]; la1 = la2          # rows north to south
                j0 = int((la1 - 44.4) / dj); j1 = int((la1 - 42.7) / dj) + 2
                i0 = int((15.7 - lo1) / di); i1 = int((17.4 - lo1) / di) + 2
                out.append((step, {"a": v[j0:j1, i0:i1], "la0": la1 - j0 * dj, "lo0": lo1 + i0 * di, "dj": dj, "di": di}))
    return out

def icon_sample(fld, lat, lon):
    J = (fld["la0"] - np.asarray(lat)) / fld["dj"]; I = (np.asarray(lon) - fld["lo0"]) / fld["di"]
    return map_coordinates(fld["a"], [np.atleast_1d(J).ravel(), np.atleast_1d(I).ravel()], order=1).reshape(np.shape(lat))

def get_icon(prev_run):
    run = icon_latest()
    if run is None: log("no ICON-2I run found"); return None, None
    if prev_run == run:
        log("ICON-2I run unchanged", run); return run, None
    r0 = dt.datetime.fromisoformat(run); stamp = r0.strftime("%Y%m%d%H")
    def dl(key):
        var, lev = ICON_FILES[key]
        b, _ = fetch(f"{ICON2I}{stamp}/{var}/ICON_2I_SURFACE_PRESSURE_LEVELS_{stamp}_{lev}.grib", tries=4)
        if not b: raise RuntimeError(f"ICON-2I {var} not found")
        return key, {s: f for s, f in icon_fields(b)}
    t0 = time.time()
    with cf.ThreadPoolExecutor(5) as ex:
        F = dict(ex.map(dl, ICON_FILES))
    if any(len(F[k]) < 73 for k in F):
        log("ICON-2I run incomplete", run, {k: len(v) for k, v in F.items()}); return None, None
    log("ICON-2I new run", run, f"in {time.time()-t0:.0f} s")
    tl = np.array([TOWNS[n][1] for n in TOWNS]); tg = np.array([TOWNS[n][0] for n in TOWNS])
    out = {}
    for h in range(1, 73):
        rate = dict(F["tp"][h]); rate["a"] = np.clip(F["tp"][h]["a"] - F["tp"][h - 1]["a"], 0, None)
        u = float(icon_sample(F["u"][h], 43.508, 16.44)); v = float(icon_sample(F["v"][h], 43.508, 16.44))
        cc = icon_sample(F["cc"][h], LAT[::7, ::7], LON[::7, ::7]) / 100.0
        out[hour_key(r0 + dt.timedelta(hours=h))] = {
            "rain": icon_sample(rate, LAT, LON),
            "temps": {n: round(float(x) - 273.15, 1) for n, x in zip(TOWNS, icon_sample(F["t2"][h], tl, tg))},
            "ws": round((u * u + v * v) ** 0.5, 1),
            "wd": int(round((np.degrees(np.arctan2(-u, -v)) + 360) % 360)),
            "cloud": "".join(str(int(min(9, max(0, round(c * 9))))) for c in cc.ravel()),
        }
    return run, out

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prev"); ap.add_argument("--out", required=True)
    ap.add_argument("--skip-ecmwf", action="store_true")
    a = ap.parse_args()
    prev = json.load(open(a.prev)) if a.prev and os.path.exists(a.prev) else {}
    hours = {h["t"]: h for h in prev.get("hours", [])}
    now = dt.datetime.now(UTC)
    status = {k: v for k, v in prev.get("status", {}).items() if not k.endswith("_error")}

    try:
        rt, rf = get_radar()
        k = hour_key(rt + dt.timedelta(hours=1))
        hours.setdefault(k, {"t": k})
        hours[k]["radar"] = rle(rf); hours[k].setdefault("split", {})["radar"] = split_val(rf); hours[k].setdefault("tr", {})["radar"] = town_vals(rf)
        status["radar_time"] = rt.isoformat(); log("radar", rt, "Split", split_val(rf))
    except Exception as e:
        log("radar failed", e); status["radar_error"] = str(e)

    try:
        st_t, obs = get_stations()
        if st_t and obs:
            k = hour_key(st_t + dt.timedelta(hours=1)); hours.setdefault(k, {"t": k})["obs"] = obs
            status["obs_time"] = st_t.isoformat(); log("stations", st_t, list(obs))
    except Exception as e:
        log("stations failed", e)

    try:   # measured rain each hour at the automatic stations with a gauge (key = end of the hour, like the models)
        n = 0
        for town, vals in get_gauges(fetch, now).items():
            for k, mm in vals.items():
                if k in hours or k >= hour_key(now - dt.timedelta(hours=26)):
                    hours.setdefault(k, {"t": k}).setdefault("gauge", {})[town] = mm; n += 1
        status["gauge_time"] = now.isoformat(); log("gauges", n, "hours")
    except Exception as e:
        log("gauges failed", e); status["gauge_error"] = str(e)

    try:
        run, fields, done = get_aladin(status)
        for k, v in fields.items():
            h = hours.setdefault(k, {"t": k})
            if "rain" in v:
                h["aladin"] = rle(v["rain"]); h.setdefault("split", {})["aladin"] = split_val(v["rain"]); h.setdefault("tr", {})["aladin"] = town_vals(v["rain"])
            al = h.setdefault("al", {})
            if v.get("temps"): al["temps"] = v["temps"]
            if v.get("wind"): al.update(v["wind"])
            if not al: del h["al"]
        for key, did in done.items():
            if did: status[key] = run
        if done.get("aladin_run"): status["aladin_reader"] = ALADIN_READER
    except Exception as e:
        log("aladin failed", e); status["aladin_error"] = str(e)

    if not a.skip_ecmwf:
        try:
            run, ec = get_ecmwf(status.get("ecmwf_run") if status.get("ecmwf_grid") == "0p1" else None, now)
            if ec:
                for k, d in ec.items():
                    h = hours.setdefault(k, {"t": k})
                    h["ecmwf"] = rle(d["rain"]); h.setdefault("split", {})["ecmwf"] = split_val(d["rain"]); h.setdefault("tr", {})["ecmwf"] = town_vals(d["rain"])
                    h["ec"] = {kk: d[kk] for kk in ("temps", "ws", "wd", "cloud")}
                status["ecmwf_run"] = run.isoformat(); status["ecmwf_grid"] = "0p1"
        except Exception as e:
            log("ecmwf failed", e); status["ecmwf_error"] = str(e)

    try:
        run, ic = get_icon(status.get("icon_run"))
        if ic:
            for k, d in ic.items():
                h = hours.setdefault(k, {"t": k})
                h["icon"] = rle(d["rain"]); h.setdefault("split", {})["icon"] = split_val(d["rain"]); h.setdefault("tr", {})["icon"] = town_vals(d["rain"])
                h["ic"] = {kk: d[kk] for kk in ("temps", "ws", "wd", "cloud")}
            status["icon_run"] = run
    except Exception as e:
        log("icon failed", e); status["icon_error"] = str(e)

    try:
        backfill(hours, now)
    except Exception as e:
        log("backfill failed", e)

    lo = hour_key(now - dt.timedelta(hours=25)); hi = hour_key(now + dt.timedelta(hours=73))
    keep = sorted((h for k, h in hours.items() if lo <= k <= hi), key=lambda h: h["t"])
    status["generated"] = now.isoformat()
    try:   # the forecast check: log new runs and station readings into verify/
        import verify
        n_fc, n_obs = verify.log(prev.get("status", {}), status, {h["t"]: h for h in keep}, now)
        log("verify: logged", n_fc, "forecast rows,", n_obs, "readings")
    except Exception as e:
        log("verify failed", e)
    out = {"v": 1, "status": status, "grid": {"nx": NX, "ny": NY, "cell": 4, "levels": LEVELS},
           "towns": TOWNS, "stations": list(STATIONS.values()), "hours": keep}
    json.dump(out, open(a.out, "w"), separators=(",", ":"), ensure_ascii=False)
    log("wrote", a.out, os.path.getsize(a.out), "bytes,", len(keep), "hours")

if __name__ == "__main__":
    main()
