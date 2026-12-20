"""Forecast check: log every new forecast run and the measured values, then score the forecasts.

verify/forecasts.csv  source, run, valid, lead_h, town, temp, wind, rain
                      one row per run, hour and town. temp °C at `valid`; wind m/s (Split only);
                      rain mm in the hour that ends at `valid` (DHMZ7d: its mm/h for that hour)
verify/obs.csv        valid, town, temp, wind, radar
                      station readings at `valid`, and the radar's rain rate (mm/h) over the town at `valid`
verify/rain1h.csv     valid, town, station, mm
                      DHMZ's automatic rain gauges: mm measured in the hour that ends at `valid`
                      (Split-Marjan, Makarska; read from DHMZ's station graphs)
verify/rain24.csv     day, town, station, mm
                      DHMZ's rain gauges: mm in the 24 h from 06 UTC the day before to 06 UTC on `day`
verify/report.md      the scores, rewritten after every update

Sources: ALADIN (DHMZ ALADIN-HR4; wind ALADIN-HR20), ICON (ItaliaMeteo ICON-2I), ECMWF (IFS 0.1 deg),
DHMZ7d (DHMZ's own 7-day point forecast on meteo.hr). Times are UTC.
"""
import csv, datetime as dt, html, os, re, subprocess, zoneinfo

UTC = dt.timezone.utc
ZAG = zoneinfo.ZoneInfo("Europe/Zagreb")
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify")
TOWNS = ["Split", "Sinj", "Makarska", "Hvar", "Komiža"]          # the towns with a DHMZ station
D7 = {"Split": "SPLIT", "Sinj": "SINJ", "Makarska": "MAKARSKA", "Hvar": "HVAR", "Komiža": "KOMIŽA"}
GAUGE = {"Split": "Split-aerodrom", "Sinj": "Sinj", "Makarska": "Makarska", "Hvar": "Hvar", "Komiža": "Komiža"}
FC_HEAD = ["source", "run", "valid", "lead_h", "town", "temp", "wind", "rain"]
OBS_HEAD = ["valid", "town", "temp", "wind", "radar"]
R24_HEAD = ["day", "town", "station", "mm"]
R1H_HEAD = ["valid", "town", "station", "mm"]
GAUGE1H = {"Split": "Split-Marjan", "Makarska": "Makarska"}     # automatic stations with a rain gauge
SOURCES = ["ALADIN", "ICON", "ECMWF", "DHMZ7d"]


def _key_time(k):
    return dt.datetime.strptime(k, "%Y-%m-%dT%H:00Z").replace(tzinfo=UTC)


def _iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%MZ")


def _r(v, n=1):
    return "" if v is None else round(float(v), n)


def _read(name):
    path = os.path.join(DIR, name)
    if not os.path.exists(path): return []
    with open(path, encoding="utf-8") as f: return list(csv.DictReader(f))


def _write_all(name, head, rows):
    os.makedirs(DIR, exist_ok=True)
    with open(os.path.join(DIR, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, head, extrasaction="ignore", restval=""); w.writeheader(); w.writerows(rows)


def _append(name, head, rows):
    """Append rows (lists); a file with an older header is rewritten with the new columns first."""
    if not rows: return
    os.makedirs(DIR, exist_ok=True)
    path = os.path.join(DIR, name)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f: old = f.readline().strip().split(",")
        if old != head: _write_all(name, head, _read(name))
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(head)
        w.writerows(rows)


def model_rows(source, run, hours, block, rain_key, wind_of):
    """Rows for one model run. The values under hours[k] are valid at the key time k (rain: the hour that ends at k)."""
    r0 = dt.datetime.fromisoformat(run).astimezone(UTC); rows = []
    for k, h in sorted(hours.items()):
        b = h.get(block) or {}; temps = b.get("temps") or {}; rain = (h.get("tr") or {}).get(rain_key) or {}
        t = _key_time(k); lead = (t - r0).total_seconds() / 3600
        if (not temps and not rain) or lead <= 0 or lead > 75: continue
        for town in TOWNS:
            if temps.get(town) is None and rain.get(town) is None: continue
            wind = wind_of(b) if town == "Split" and b else None
            rows.append([source, _iso(r0), _iso(t), int(lead), town, _r(temps.get(town)), _r(wind), _r(rain.get(town), 2)])
    return rows


def dhmz7d(town):
    """DHMZ's 7-day forecast for a town: issue time, and (local time, °C, mm/h) for each column of its table."""
    r = subprocess.run(["curl", "-sS", "-m", "60", "-G", "https://meteo.hr/prognoze.php", "--data-urlencode", "section=prognoze_model",
                        "--data-urlencode", "param=7d", "--data-urlencode", "Code=" + D7[town]], capture_output=True, text=True)
    s = r.stdout
    m = re.search(r"Zadnja izmjena (\d{1,2})\.(\d{1,2})\.(\d{4})\. u (\d{1,2}):(\d{2})", html.unescape(re.sub("<[^>]+>", " ", s)))
    if not m: return None, []
    seg = s[s.find("Prethodni"):]
    def row(tid):
        tt = seg[seg.find(f'id="{tid}"'):]; tt = tt[:tt.find("</table>")]
        return [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tt, re.S)]
    dates, hrs, temps, rain = row("tabl_datum"), row("tabl_sat"), row("tabl_temp"), row("tabl_obor")
    d, mo, y, hh, mi = map(int, m.groups())
    issued = dt.datetime(y, mo, d, hh, mi, tzinfo=ZAG).astimezone(UTC)
    def num(x):
        x = re.sub(r"[^\d.\-]", "", x or "")
        return float(x) if x not in ("", "-", ".") else None
    out = []
    for i, (dd, h) in enumerate(zip(dates, hrs)):
        dm = re.match(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", dd)
        if not dm or not h.isdigit(): continue
        t = dt.datetime(int(dm.group(3)), int(dm.group(2)), int(dm.group(1)), int(h), tzinfo=ZAG)
        tv = num(temps[i]) if i < len(temps) else None
        rv = (num(rain[i]) or 0.0) if i < len(rain) else None      # an empty cell is no rain
        out.append((t, tv, rv))
    return issued, out


def gauges():
    """DHMZ's 24-hour rain totals (to 06 UTC of the day it names) for the station towns."""
    r = subprocess.run(["curl", "-sS", "-m", "60", "https://meteo.hr/podaci.php?section=podaci_vrijeme&param=oborina"], capture_output=True, text=True)
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", r.stdout)))
    m = re.search(r"izmjerena (\d{1,2})\.(\d{1,2})\.(\d{4})\. u", t)
    if not m: return None, {}
    day = dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
    out = {}
    for town, st in GAUGE.items():
        g = re.search(r"(?<![\w-])" + re.escape(st) + r" (\d+(?:\.\d+)?)", t)
        if g: out[town] = (st, float(g.group(1)))
    return day, out


def log(prev_status, status, hours, now):
    """Called by update.py after each update."""
    rows = []
    def new(key): return status.get(key) and status.get(key) != prev_status.get(key)
    if new("aladin_run") or new("aladin_temp_run"):
        rows += model_rows("ALADIN", status.get("aladin_run"), hours, "al", "aladin",
                           lambda b: (b.get("lo", 0) + b.get("hi", 0)) / 2 if b.get("hi") is not None else None)
    if new("icon_run"): rows += model_rows("ICON", status["icon_run"], hours, "ic", "icon", lambda b: b.get("ws"))
    if new("ecmwf_run"): rows += model_rows("ECMWF", status["ecmwf_run"], hours, "ec", "ecmwf", lambda b: b.get("ws"))
    seen = dict(status.get("dhmz7d") or {})
    for town in TOWNS:
        try:
            issued, series = dhmz7d(town)
        except Exception:
            continue
        if not issued or _iso(issued) == seen.get(town): continue
        for t, tv, rv in series:
            lead = (t - issued).total_seconds() / 3600
            if 0 < lead <= 75: rows.append(["DHMZ7d", _iso(issued), _iso(t), int(round(lead)), town, _r(tv), "", _r(rv, 2)])
        seen[town] = _iso(issued)
    status["dhmz7d"] = seen
    # a run already in the file (its temperature map came before its rain map) gets only its new rows
    have = {(r["source"], r["run"], r["valid"], r["town"]) for r in _read("forecasts.csv")}
    rows = [r for r in rows if (r[0], r[1], r[2], r[4]) not in have]
    _append("forecasts.csv", FC_HEAD, rows)
    # station readings and the radar over each town. The values stored under key k were taken at k - 1 h
    old = {(r["valid"], r["town"]): r for r in _read("obs.csv")}
    changed = 0
    for k, h in sorted(hours.items()):
        t0 = _key_time(k) - dt.timedelta(hours=1)
        if t0 > now: continue
        t = _iso(t0); radar = (h.get("tr") or {}).get("radar") or {}
        for town in TOWNS:
            o = (h.get("obs") or {}).get(town) or {}
            rec = {"temp": _r(o.get("t")), "wind": _r(o.get("ws")), "radar": _r(radar.get(town), 2)}
            prev = old.get((t, town)) or {"valid": t, "town": town}
            add = {c: v for c, v in rec.items() if v != "" and prev.get(c, "") == ""}
            if add: old[(t, town)] = {**prev, **add}; changed += 1
    if changed: _write_all("obs.csv", OBS_HEAD, sorted(old.values(), key=lambda r: (r["valid"], r["town"])))
    # measured rain each hour (key = end of the hour, as for the forecasts)
    # (a newer reading of the same hour replaces the older one: DHMZ's graph covers two days)
    r1 = {(r["valid"], r["town"]): r for r in _read("rain1h.csv")}; fix = 0
    for k, h in sorted(hours.items()):
        for town, mm in (h.get("gauge") or {}).items():
            key = (_iso(_key_time(k)), town)
            if town in GAUGE1H and (key not in r1 or float(r1[key]["mm"]) != float(mm)):
                r1[key] = {"valid": key[0], "town": town, "station": GAUGE1H[town], "mm": mm}; fix += 1
    if fix: _write_all("rain1h.csv", R1H_HEAD, sorted(r1.values(), key=lambda r: (r["valid"], r["town"])))
    try:
        day, g = gauges()
        have24 = {(r["day"], r["town"]) for r in _read("rain24.csv")}
        _append("rain24.csv", R24_HEAD, [[day, town, st, mm] for town, (st, mm) in g.items() if (day, town) not in have24])
    except Exception:
        pass
    report(now)
    return len(rows), changed


def report(now):
    fc, ob = _read("forecasts.csv"), {(r["valid"], r["town"]): r for r in _read("obs.csv")}
    if not fc or not ob: return
    def at(t, town, col):
        r = ob.get((_iso(t), town)); v = r.get(col, "") if r else ""
        return float(v) if v not in ("", None) else None
    band = lambda lead: "0-24 h" if lead <= 24 else "25-48 h" if lead <= 48 else "49-72 h"
    st, rain, rain_g = {}, {}, {}
    g1 = {(r["valid"], r["town"]): float(r["mm"]) for r in _read("rain1h.csv")}
    def add(key, e):
        s = st.setdefault(key, [0, 0.0, 0.0]); s[0] += 1; s[1] += abs(e); s[2] += e
    for r in fc:
        t = dt.datetime.strptime(r["valid"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=UTC); lead = int(r["lead_h"]); src, town = r["source"], r["town"]
        for var in ("temp", "wind"):
            o = at(t, town, var)
            if r.get(var, "") != "" and o is not None:
                e = float(r[var]) - o
                add((var, src, "all", "all"), e); add((var, src, town, "all"), e); add((var, src, "all", band(lead)), e)
        # rain in the hour ending at t, against the radar: the mean of its pictures at the start and the end of that hour
        if r.get("rain", "") != "" and (r["valid"], town) in g1:   # against the rain gauge
            f, o = float(r["rain"]), g1[(r["valid"], town)]
            c = rain_g.setdefault((src, band(lead)), [0, 0, 0, 0, 0.0])
            c[0 if f >= 0.1 and o >= 0.1 else 1 if o >= 0.1 else 2 if f >= 0.1 else 3] += 1; c[4] += abs(f - o)
        if r.get("rain", "") != "":
            a, b = at(t - dt.timedelta(hours=1), town, "radar"), at(t, town, "radar")
            if a is not None and b is not None:
                f, o = float(r["rain"]), (a + b) / 2
                c = rain.setdefault((src, band(lead)), [0, 0, 0, 0, 0.0])   # hits, misses, false alarms, dry both, abs error
                c[0 if f >= 0.1 and o >= 0.1 else 1 if o >= 0.1 else 2 if f >= 0.1 else 3] += 1; c[4] += abs(f - o)
    def cell(var, s, town, b):
        v = st.get((var, s, town, b))
        return f"{v[1]/v[0]:.2f} ({v[2]/v[0]:+.1f}, n={v[0]})" if v else "–"
    def rcell(s, b, tab=None):
        tab = rain if tab is None else tab
        keys = [k for k in tab if k[0] == s and (b == "all" or k[1] == b)]
        if not keys: return "–"
        h, m, fa, dry, ae = [sum(tab[k][i] for k in keys) for i in range(5)]; n = h + m + fa + dry
        pod = f"{100*h/(h+m):.0f}%" if h + m else "–"; far = f"{100*fa/(h+fa):.0f}%" if h + fa else "–"
        return f"caught {pod}, false {far}, {ae/n:.2f} mm (n={n})"
    # 24 h totals: for each source its newest run made before the 24 hours began, if it covers all 24 hours
    by_run = {}
    for r in fc:
        if r.get("rain", "") != "": by_run.setdefault((r["source"], r["run"], r["town"]), {})[r["valid"]] = float(r["rain"])
    daily = {}
    for g in _read("rain24.csv"):
        end = dt.datetime.fromisoformat(g["day"]).replace(hour=6, tzinfo=UTC); start = end - dt.timedelta(hours=24)
        hrs = [_iso(start + dt.timedelta(hours=i + 1)) for i in range(24)]
        for src in SOURCES:
            runs = sorted(run for (s, run, town) in by_run if s == src and town == g["town"] and dt.datetime.strptime(run, "%Y-%m-%dT%H:%MZ").replace(tzinfo=UTC) <= start)
            for run in reversed(runs):
                v = by_run[(src, run, g["town"])]
                if all(x in v for x in hrs):
                    e = sum(v[x] for x in hrs) - float(g["mm"]); d = daily.setdefault(src, [0, 0.0, 0.0]); d[0] += 1; d[1] += abs(e); d[2] += e
                    break
    first = min(k[0] for k in ob)
    L = ["# Forecast check", "", f"Updated {_iso(now)}. Measurements since {first}. Times UTC.", "",
         "## Temperature (°C), all towns", "", "Mean absolute error (bias: + too warm, number of compared hours).", "",
         "| Lead time | " + " | ".join(SOURCES) + " |", "|---|" + "---|" * len(SOURCES)]
    for b in ("all", "0-24 h", "25-48 h", "49-72 h"): L.append(f"| {b} | " + " | ".join(cell("temp", s, "all", b) for s in SOURCES) + " |")
    L += ["", "### By town, all lead times", "", "| Town | " + " | ".join(SOURCES) + " |", "|---|" + "---|" * len(SOURCES)]
    for town in TOWNS: L.append(f"| {town} | " + " | ".join(cell("temp", s, town, "all") for s in SOURCES) + " |")
    L += ["", "## Rain each hour, against the rain gauges (Split-Marjan, Makarska)", "",
          "Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.", "",
          "| Lead time | " + " | ".join(SOURCES) + " |", "|---|" + "---|" * len(SOURCES)]
    for b in ("all", "0-24 h", "25-48 h", "49-72 h"): L.append(f"| {b} | " + " | ".join(rcell(s, b, rain_g) for s in SOURCES) + " |")
    L += ["", "## Rain each hour, against the radar over each town", "",
          "caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.", "",
          "| Lead time | " + " | ".join(SOURCES) + " |", "|---|" + "---|" * len(SOURCES)]
    for b in ("all", "0-24 h", "25-48 h", "49-72 h"): L.append(f"| {b} | " + " | ".join(rcell(s, b) for s in SOURCES) + " |")
    L += ["", "## Rain in 24 hours, against DHMZ's rain gauges", "",
          "Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.", "",
          "| " + " | ".join(SOURCES) + " |", "|" + "---|" * len(SOURCES),
          "| " + " | ".join((f"{daily[s][1]/daily[s][0]:.1f} ({daily[s][2]/daily[s][0]:+.1f}, n={daily[s][0]})" if s in daily else "–") for s in SOURCES) + " |",
          "", "## Wind speed at Split (m/s), all lead times", "", "| " + " | ".join(SOURCES[:3]) + " |", "|---|---|---|",
          "| " + " | ".join(cell("wind", s, "all", "all") for s in SOURCES[:3]) + " |", "",
          "ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out)."]
    with open(os.path.join(DIR, "report.md"), "w", encoding="utf-8") as f: f.write("\n".join(L) + "\n")
