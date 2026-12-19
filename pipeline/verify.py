"""Forecast check: log every new forecast run and the measured station values, then score the forecasts.

verify/forecasts.csv  source, run, valid, lead_h, town, temp, wind   (one row per run, hour and town)
verify/obs.csv        valid, town, temp, wind                      (station readings, one row per hour and town)
verify/report.md      mean absolute error and bias of each source, by town and by lead time

Sources: ALADIN (DHMZ ALADIN-HR4 temperature map, ALADIN-HR20 wind map), ICON (ItaliaMeteo ICON-2I),
ECMWF (IFS 0.1 deg), DHMZ7d (DHMZ's own 7-day point forecast on meteo.hr). Times are UTC.
"""
import csv, datetime as dt, html, os, re, subprocess, zoneinfo

UTC = dt.timezone.utc
ZAG = zoneinfo.ZoneInfo("Europe/Zagreb")
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify")
TOWNS = ["Split", "Sinj", "Makarska", "Hvar", "Komiža"]          # the towns with a DHMZ station
D7 = {"Split": "SPLIT", "Sinj": "SINJ", "Makarska": "MAKARSKA", "Hvar": "HVAR", "Komiža": "KOMIŽA"}
FC_HEAD = ["source", "run", "valid", "lead_h", "town", "temp", "wind"]
OBS_HEAD = ["valid", "town", "temp", "wind"]


def _key_time(k):
    return dt.datetime.strptime(k, "%Y-%m-%dT%H:00Z").replace(tzinfo=UTC)


def _iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%MZ")


def _append(name, head, rows):
    if not rows: return
    os.makedirs(DIR, exist_ok=True)
    path = os.path.join(DIR, name); new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(head)
        w.writerows(rows)


def _r(v):
    return "" if v is None else round(float(v), 1)


def model_rows(source, run, hours, block, wind_of):
    """Rows for one model run. The temperatures under hours[k][block] are valid at the key time k."""
    r0 = dt.datetime.fromisoformat(run).astimezone(UTC); rows = []
    for k, h in sorted(hours.items()):
        b = h.get(block) or {}; temps = b.get("temps") or {}
        t = _key_time(k); lead = (t - r0).total_seconds() / 3600
        if not temps or lead <= 0 or lead > 75: continue
        for town in TOWNS:
            if temps.get(town) is None: continue
            rows.append([source, _iso(r0), _iso(t), int(lead), town, _r(temps[town]), _r(wind_of(b)) if town == "Split" else ""])
    return rows


def dhmz7d(town):
    code = D7[town]
    r = subprocess.run(["curl", "-sS", "-m", "60", "-G", "https://meteo.hr/prognoze.php", "--data-urlencode", "section=prognoze_model",
                        "--data-urlencode", "param=7d", "--data-urlencode", "Code=" + code], capture_output=True, text=True)
    s = r.stdout
    m = re.search(r"Zadnja izmjena (\d{1,2})\.(\d{1,2})\.(\d{4})\. u (\d{1,2}):(\d{2})", html.unescape(re.sub("<[^>]+>", " ", s)))
    seg = s[s.find("Prethodni"):]
    hrs = [int(x) for x in re.findall(r"<t[hd][^>]*>\s*([0-2]?\d)\s*</t[hd]>", seg)]
    tt = seg[seg.find('id="tabl_temp"'):]; tt = tt[:tt.find("</table>")]
    temps = [float(x) for x in re.findall(r"(-?[\d.]+) °C", tt)]
    if not m or not hrs or not temps: return None, []
    d, mo, y, hh, mi = map(int, m.groups())
    issued = dt.datetime(y, mo, d, hh, mi, tzinfo=ZAG).astimezone(UTC)
    # the table starts at the first hour after the issue time, local time, and runs on hour by hour, then every 3 and 6 h
    loc = issued.astimezone(ZAG); cur = loc.replace(hour=hrs[0], minute=0)
    if cur < loc - dt.timedelta(hours=12): cur += dt.timedelta(days=1)
    out = [(cur, temps[0])]
    for h, t in zip(hrs[1:], temps[1:]):
        n = cur.replace(hour=h)
        if n <= cur: n = (cur + dt.timedelta(days=1)).replace(hour=h)
        cur = n; out.append((cur, t))
    return issued, out


def log(prev_status, status, hours, now):
    """Called by update.py after each update."""
    rows = []
    def new(key): return status.get(key) and status.get(key) != prev_status.get(key)
    if new("aladin_temp_run"):
        rows += model_rows("ALADIN", status["aladin_temp_run"], hours, "al",
                           lambda b: (b.get("lo", 0) + b.get("hi", 0)) / 2 if b.get("hi") is not None else None)
    if new("icon_run"): rows += model_rows("ICON", status["icon_run"], hours, "ic", lambda b: b.get("ws"))
    if new("ecmwf_run"): rows += model_rows("ECMWF", status["ecmwf_run"], hours, "ec", lambda b: b.get("ws"))
    # DHMZ's 7-day forecast: logged when its issue time changes
    seen = dict(status.get("dhmz7d") or {})
    for town in TOWNS:
        try:
            issued, series = dhmz7d(town)
        except Exception:
            continue
        if not issued or _iso(issued) == seen.get(town): continue
        for t, v in series:
            lead = (t - issued).total_seconds() / 3600
            if 0 < lead <= 75: rows.append(["DHMZ7d", _iso(issued), _iso(t), int(round(lead)), town, v, ""])
        seen[town] = _iso(issued)
    status["dhmz7d"] = seen
    _append("forecasts.csv", FC_HEAD, rows)
    # station readings: the reading stored under key k was taken at k - 1 h
    done = set()
    path = os.path.join(DIR, "obs.csv")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f: done = {(r["valid"], r["town"]) for r in csv.DictReader(f)}
    obs = []
    for k, h in sorted(hours.items()):
        t = _key_time(k) - dt.timedelta(hours=1)
        if t > now: continue
        for town, o in (h.get("obs") or {}).items():
            if town in TOWNS and o.get("t") is not None and (_iso(t), town) not in done:
                obs.append([_iso(t), town, _r(o["t"]), _r(o.get("ws"))])
    _append("obs.csv", OBS_HEAD, obs)
    report(now)
    return len(rows), len(obs)


def report(now):
    fp, op = os.path.join(DIR, "forecasts.csv"), os.path.join(DIR, "obs.csv")
    if not (os.path.exists(fp) and os.path.exists(op)): return
    with open(op, encoding="utf-8") as f: obs = {(r["valid"], r["town"]): r for r in csv.DictReader(f)}
    stats = {}
    with open(fp, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            o = obs.get((r["valid"], r["town"]))
            if not o: continue
            band = "0-24 h" if int(r["lead_h"]) <= 24 else "25-48 h" if int(r["lead_h"]) <= 48 else "49-72 h"
            for var in ("temp", "wind"):
                if r[var] == "" or o[var] == "": continue
                e = float(r[var]) - float(o[var])
                for key in ((var, r["source"], "all", "all"), (var, r["source"], r["town"], "all"), (var, r["source"], "all", band)):
                    s = stats.setdefault(key, [0, 0.0, 0.0]); s[0] += 1; s[1] += abs(e); s[2] += e
    src = ["ALADIN", "ICON", "ECMWF", "DHMZ7d"]
    def cell(var, s, town, band):
        v = stats.get((var, s, town, band))
        return f"{v[1]/v[0]:.2f} ({v[2]/v[0]:+.1f}, n={v[0]})" if v else "–"
    first = None
    with open(op, encoding="utf-8") as f:
        for r in csv.DictReader(f): first = first or r["valid"]
    lines = [f"# Forecast check", "", f"Updated {_iso(now)}. Station readings since {first}.", "",
             "Each cell: mean absolute error, then (bias: + means the forecast was too warm / too windy, number of compared hours).", "",
             "## Temperature (°C), all towns", "", "| Lead time | " + " | ".join(src) + " |", "|---|" + "---|" * len(src)]
    for band in ("all", "0-24 h", "25-48 h", "49-72 h"):
        lines.append(f"| {band} | " + " | ".join(cell("temp", s, "all", band) for s in src) + " |")
    lines += ["", "## Temperature (°C) by town, all lead times", "", "| Town | " + " | ".join(src) + " |", "|---|" + "---|" * len(src)]
    for town in TOWNS:
        lines.append(f"| {town} | " + " | ".join(cell("temp", s, town, "all") for s in src) + " |")
    lines += ["", "## Wind speed at Split (m/s), all lead times", "", "| | " + " | ".join(src[:3]) + " |", "|---|" + "---|" * 3,
              "| Split | " + " | ".join(cell("wind", s, "all", "all") for s in src[:3]) + " |", "",
              "ALADIN wind is the middle of its speed band. Station: Split-Marjan (or Split airport when Marjan's wind sensor is out)."]
    with open(os.path.join(DIR, "report.md"), "w", encoding="utf-8") as f: f.write("\n".join(lines) + "\n")
