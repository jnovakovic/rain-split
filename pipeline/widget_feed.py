"""Small feed for the Home screen widget: site/widget.json, made from site/data.json.
Now: Split station reading, radar rain, a condition word; then the next 24 hours and up to 4 days."""
import datetime as dt, json, sys, zoneinfo

ZAG = zoneinfo.ZoneInfo("Europe/Zagreb"); UTC = dt.timezone.utc
CLOUD_IDX = (74 // 7) * 14 + 39 // 7          # Split's cell in the 14 x 20 cloud grid
WORDS = {"N": 0, "NE": 45, "E": 90, "SE": 135, "S": 180, "SW": 225, "W": 270, "NW": 315}


def cloud(h, model):
    c = (h.get(model) or {}).get("cloud") or (h.get("ec") or {}).get("cloud")
    return int(c[CLOUD_IDX]) / 9 if c and len(c) > CLOUD_IDX else None


def condition(rain, cl):
    if rain is not None and rain >= 0.1:
        return "Heavy rain" if rain >= 5 else "Rain" if rain >= 1 else "Light rain"
    if cl is None: return None
    return "Clear" if cl < 0.2 else "Partly cloudy" if cl < 0.6 else "Mostly cloudy" if cl < 0.85 else "Cloudy"


def main(src, dst):
    d = json.load(open(src)); H = {h["t"]: h for h in d["hours"]}
    now = dt.datetime.now(UTC)
    key = lambda t: t.strftime("%Y-%m-%dT%H:00Z")
    cur = (now.replace(minute=0, second=0, microsecond=0) + dt.timedelta(hours=1))
    # newest station reading and radar
    obs = None
    for i in range(0, 4):
        o = (H.get(key(cur - dt.timedelta(hours=i))) or {}).get("obs", {}).get("Split")
        if o: obs = dict(o, at=(cur - dt.timedelta(hours=i + 1)).isoformat()); break
    rain = None
    for i in range(0, 2):
        r = (H.get(key(cur - dt.timedelta(hours=i))) or {}).get("split", {}).get("radar")
        if r is not None: rain = r; break
    hnow = H.get(key(cur), {})
    model = "ic" if hnow.get("ic") else "ec"
    hours = []
    for i in range(0, 72):
        h = H.get(key(cur + dt.timedelta(hours=i)))
        if not h: continue
        m = "ic" if h.get("ic") else "ec"
        sp = h.get("split", {})
        r = sp.get("icon") if m == "ic" else sp.get("ecmwf")
        t = ((h.get(m) or {}).get("temps") or {}).get("Split")
        hours.append({"start": (cur + dt.timedelta(hours=i - 1)).isoformat(), "t": t, "rain": r,
                      "cloud": cloud(h, m), "al": sp.get("aladin"), "ic": sp.get("icon"), "ec": sp.get("ecmwf")})
    # days (local), from the hours that have a forecast; today also counts the station readings so far
    days = {}
    for h in hours:
        loc = dt.datetime.fromisoformat(h["start"]).astimezone(ZAG)
        dd = days.setdefault(loc.date().isoformat(), {"t": [], "rain": 0.0, "wet": 0, "cloud": [], "n": 0})
        if h["t"] is not None: dd["t"].append(h["t"])
        if h["rain"] is not None: dd["rain"] += h["rain"]; dd["wet"] += h["rain"] >= 0.1
        if h["cloud"] is not None: dd["cloud"].append(h["cloud"])
        dd["n"] += 1
    today = now.astimezone(ZAG).date()
    for k, h in H.items():
        o = (h.get("obs") or {}).get("Split")
        st = dt.datetime.strptime(k, "%Y-%m-%dT%H:00Z").replace(tzinfo=UTC) - dt.timedelta(hours=1)
        if o and o.get("t") is not None and st.astimezone(ZAG).date() == today and today.isoformat() in days:
            days[today.isoformat()]["t"].append(o["t"])
    out_days = []
    for k in sorted(days):
        dd = days[k]
        if not dd["t"] or (k != today.isoformat() and dd["n"] < 12): continue
        cl = sum(dd["cloud"]) / len(dd["cloud"]) if dd["cloud"] else None
        out_days.append({"date": k, "hi": round(max(dd["t"])), "lo": round(min(dd["t"])), "rain": round(dd["rain"], 1),
                         "wetHours": dd["wet"], "cloud": round(cl, 2) if cl is not None else None})
    feed = {"v": 1, "at": d["status"].get("generated"), "radarAt": d["status"].get("radar_time"),
            "model": {"ic": "ICON-2I", "ec": "ECMWF"}[model],
            "now": {"t": obs and obs.get("t"), "ws": obs and obs.get("ws"), "wd": obs and WORDS.get(obs.get("wd")),
                    "wdName": obs and obs.get("wd"), "rh": obs and obs.get("rh"), "p": obs and obs.get("p"),
                    "obsAt": obs and obs["at"], "rain": rain, "cloud": cloud(hnow, model),
                    "text": condition(rain, cloud(hnow, model))},
            "hours": hours[:24], "days": out_days[:5]}
    json.dump(feed, open(dst, "w"), separators=(",", ":"), ensure_ascii=False)
    print("widget feed", len(json.dumps(feed)), "bytes,", len(out_days), "days")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site/data.json", sys.argv[2] if len(sys.argv) > 2 else "site/widget.json")
