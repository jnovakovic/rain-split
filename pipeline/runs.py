"""Which forecast runs are published right now. Standard library only, so the 30-minute check needs no packages."""
import datetime as dt, email.utils, re, subprocess, time

UTC = dt.timezone.utc
ALADIN = "https://prognoza.hr/aladinHR"
EC = "https://data.ecmwf.int/forecasts"
PRODUCTS = {"rain": "web_ob_uk_", "temp": "web_t02m_", "wind": "web_uv10_SPLI_"}


def head(url, tries=3):
    """(status code, headers) of a HEAD request; code '000' if it never answered."""
    for t in range(tries):
        r = subprocess.run(["curl", "-sSI", "-m", "40", url], capture_output=True, text=True)
        codes = re.findall(r"HTTP/\S+ (\d{3})", r.stdout)
        code = codes[-1] if codes else "000"
        if code in ("200", "404"):
            return code, r.stdout
        time.sleep(2 + 2 * t)
    return "000", ""


def last_modified(hdr):
    m = re.findall(r"(?im)^last-modified:\s*(.+)$", hdr)
    return email.utils.parsedate_to_datetime(m[-1].strip()).astimezone(UTC) if m else None


def aladin_runs():
    """{'rain'|'temp'|'wind': run start (UTC ISO) of the maps now on prognoza.hr}. The last frame (72) is
    checked, so a run counts only once all its frames are up. Maps go up about 2-3 h after the run starts."""
    out = {}
    for key, stem in PRODUCTS.items():
        code, hdr = head(f"{ALADIN}/{stem}72.png")
        lm = last_modified(hdr) if code == "200" else None
        if lm:
            run = (lm - dt.timedelta(hours=1, minutes=45)).replace(minute=0, second=0, microsecond=0)
            out[key] = run.replace(hour=run.hour - run.hour % 6).isoformat()
    return out


def ec_url(run, step, res):
    d = run.strftime("%Y%m%d"); h = run.strftime("%H")
    stem = f"{EC}/{d}/{h}z/ifs/{res}/oper/{run.strftime('%Y%m%d%H')}0000-{step}h-oper-fc"
    return stem + ("-sfc" if res == "0p1" else "")


def ec_latest(now):
    """Newest ECMWF run whose 0.1 deg file for +72 h is out (the last one the app needs)."""
    t = now.replace(minute=0, second=0, microsecond=0)
    t = t.replace(hour=t.hour - t.hour % 6)
    for i in range(6):
        run = t - dt.timedelta(hours=6 * i)
        code, _ = head(ec_url(run, 72, "0p1") + ".index")
        if code == "200":
            return run
    return None


ICON2I = "https://meteohub.agenziaitaliameteo.it/nwp/ICON-2I_SURFACE_PRESSURE_LEVELS/"


def icon_latest():
    """Newest ICON-2I run listed on ItaliaMeteo's Meteohub (UTC ISO), or None. Runs at 00 and 12 UTC."""
    r = subprocess.run(["curl", "-sS", "-m", "40", "-A", "rain-split", ICON2I], capture_output=True, text=True)
    runs = sorted(set(re.findall(r'href="(\d{10})/"', r.stdout)))
    if not runs: return None
    s = runs[-1]
    return dt.datetime(int(s[:4]), int(s[4:6]), int(s[6:8]), int(s[8:10]), tzinfo=UTC).isoformat()

ALADIN_READER = 2   # raise when the way ALADIN rain maps are read changes: the current run is read again
