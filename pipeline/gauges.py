"""Hourly rain measured by DHMZ's automatic stations, read from their station graphs.

DHMZ publishes the last two days of each automatic station as one picture, vrijeme.hr/amp/<code>.png.
Its rain panel has one blue bar per hour (the hour's measured total, mm). This reads those bars:
  - the panel is found by its blue legend box and the grey frame below it;
  - the axis scale comes from the tick marks and their labels (matched against font templates);
  - the graph spans 00:00 yesterday to 24:00 today, local time; "today" is the picture's own date.
"""
import datetime as dt, io, json, os, re, zoneinfo
import numpy as np
from PIL import Image

ZAGREB = zoneinfo.ZoneInfo("Europe/Zagreb")
UTC = dt.timezone.utc
HERE = os.path.dirname(os.path.abspath(__file__))
# station code on vrijeme.hr -> town in the app. Only these stations in the map area have a rain gauge.
GAUGES = {"split": "Split", "makarska": "Makarska", "knin": "Knin"}
BLUE = np.array([40, 128, 184])   # the bars; the legend box is (31, 119, 180), within the tolerance
_TPL = None

def _templates():
    global _TPL
    if _TPL is None:
        _TPL = {k: np.array(v, float) for k, v in json.load(open(os.path.join(HERE, "gauge_digits.json"))).items()}
    return _TPL

def _crop(a, thr=60):
    r = np.nonzero(a.max(1) > thr)[0]; c = np.nonzero(a.max(0) > thr)[0]
    return a[r[0]:r[-1] + 1, c[0]:c[-1] + 1] if len(r) and len(c) else None

def _diff(L, T):
    if L is None: return 255.0
    h = max(L.shape[0], T.shape[0]); w = max(L.shape[1], T.shape[1])
    A = np.zeros((h, w)); B = np.zeros((h, w))
    A[:L.shape[0], w - L.shape[1]:] = L; B[:T.shape[0], w - T.shape[1]:] = T   # labels are right-aligned
    return float(np.abs(A - B).mean())

def _legend_box(blue):
    """Top row of the rain legend: a lone blue box about 40 x 12 px at the right. Wind-direction dots can form long
    blue lines in the panel above, so a run must start and end in the same columns, 8-16 rows tall, white around it."""
    H = blue.shape[0]; runs = []
    for y in range(H):
        row = blue[y, 450:]; xs = np.nonzero(row)[0]
        runs.append(None)
        if len(xs) < 30: continue
        # the longest unbroken run in this row
        br = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1); r = max(br, key=len)
        if 30 <= len(r) <= 50: runs.append((r[0], r[-1])); runs.pop(-2)
    y = 0
    while y < H:
        if runs[y]:
            y1 = y
            while y1 + 1 < H and runs[y1 + 1] and abs(runs[y1 + 1][0] - runs[y][0]) <= 1 and abs(runs[y1 + 1][1] - runs[y][1]) <= 1: y1 += 1
            a, b = runs[y][0] + 450, runs[y][1] + 450
            alone = not blue[max(0, y - 2), a:b + 1].any() and not blue[min(H - 1, y1 + 2), a:b + 1].any() \
                    and not blue[y:y1 + 1, max(0, a - 3)].any() and not blue[y:y1 + 1, min(blue.shape[1] - 1, b + 3)].any()
            if 8 <= y1 - y + 1 <= 16 and alone: return y
            y = y1 + 1
        else: y += 1
    return None

def read_graph(img):
    """-> (list of 48 hourly totals in mm, from 00:00 yesterday local), or None if the picture has no rain panel."""
    g = img.astype(int); gm = g.mean(2)
    blue = (np.abs(g - BLUE) < 25).all(2)
    legend = _legend_box(blue)
    if legend is None: return None
    frame = [y for y in range(legend, g.shape[0]) if (gm[y, 70:640] < 215).sum() > 500]
    top = frame[0]; bot = [y for y in frame if y > top + 20][0]
    xs = [x for x in range(g.shape[1]) if (gm[top:bot, x] < 215).sum() > (bot - top) * 0.9]
    x0, x1 = xs[0], xs[-1]
    # tick marks left of the frame, then the step that best explains their labels (0, s, 2s, ...)
    ticks = []
    for y in range(top - 2, bot + 3):
        if (gm[y, x0 - 5:x0 - 1] < 200).all() and not (ticks and y - ticks[-1] <= 2): ticks.append(y)
    ticks = sorted(ticks, reverse=True)                 # from the 0 line up
    ink = 255 - gm
    labels = [_crop(ink[y - 6:y + 7, x0 - 30:x0 - 6]) for y in ticks[1:]]
    tpl = _templates(); best = None
    for s in (1, 2, 5, 10, 20, 25, 50, 100):
        names = [str(s * (i + 1)) for i in range(len(labels))]
        if not all(n in tpl for n in names): continue
        err = np.mean([_diff(L, tpl[n]) for L, n in zip(labels, names)])
        if best is None or err < best[0]: best = (err, s)
    if best is None or best[0] > 45: raise RuntimeError(f"rain axis labels not recognised ({best})")
    step = best[1]; px_mm = (ticks[0] - ticks[-1]) / (len(ticks) - 1) / step
    out = []
    w = (x1 - x0) / 48
    # how blue each pixel is, 0 (white) to 1 (bar colour): the bars' top edges are anti-aliased, and 0.1 mm is only ~2 px
    frac = np.clip(1 - np.abs(g - BLUE).sum(2) / np.abs(255 - BLUE).sum(), 0, 1)
    frac[~(np.abs(g - BLUE)[..., 2] < 80)] = 0                  # ignore grey grid lines and text
    for i in range(48):
        cx = int(round(x0 + (i + 0.5) * w))
        col = frac[top:bot, cx - 1:cx + 2].max(1)
        hgt = 0.0
        for f in col[::-1]:                                      # the bar: the unbroken run up from the 0 line
            if f < 0.05: break
            hgt += f
        out.append(round(float(hgt + 0.5) / px_mm, 1) if col[-1] > 0.5 else 0.0)   # + the half pixel of the bar inside the 0 line
    return out

def get_gauges(fetch, now):
    """{town: {hour key (end of the hour, UTC): mm}} for every finished hour of the last ~2 days."""
    res = {}
    for code, town in GAUGES.items():
        try:
            body, hdr = fetch(f"https://vrijeme.hr/amp/{code}.png")
            if not body: continue
            m = re.search(r"(?im)^last-modified:\s*(.+?)\s*$", hdr or ""); lm = m.group(1) if m else None
            made = (dt.datetime.strptime(lm, "%a, %d %b %Y %H:%M:%S GMT").replace(tzinfo=UTC) if lm else now)
            vals = read_graph(np.array(Image.open(io.BytesIO(body)).convert("RGB")))
            if vals is None: continue
            day0 = made.astimezone(ZAGREB).date() - dt.timedelta(days=1)
            start = dt.datetime.combine(day0, dt.time(0), ZAGREB)
            hours = {}
            for i, v in enumerate(vals):
                s = (start + dt.timedelta(hours=i)).astimezone(UTC); e = s + dt.timedelta(hours=1)
                if e <= made - dt.timedelta(minutes=5):      # only hours that had ended when the picture was made
                    hours[e.strftime("%Y-%m-%dT%H:00Z")] = v
            res[town] = hours
        except Exception as ex:
            print("gauge", code, "failed:", ex)
    return res
