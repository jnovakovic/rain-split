"""One-off check: do ICON-2I and ICON-D2 cover Split? Run from GitHub Actions."""
import bz2, json, re, sys, tempfile, urllib.request, urllib.error

SPLIT = (43.508, 16.44)
POINTS = {"Split": SPLIT, "Hvar": (43.172, 16.441), "Makarska": (43.297, 17.018), "Drniš": (43.862, 16.155), "Komiža": (43.044, 16.093)}

def get(url, timeout=300):
    req = urllib.request.Request(url, headers={"User-Agent": "rain-split test (github.com/jnovakovic/rain-split)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

print("=== Open-Meteo: hourly rain and temperature at each point, next 48 h ===")
for model in ("icon_d2", "icon_d2_ruc"):
    lats = ",".join(str(p[0]) for p in POINTS.values()); lons = ",".join(str(p[1]) for p in POINTS.values())
    try:
        d = json.loads(get(f"https://api.open-meteo.com/v1/forecast?latitude={lats}&longitude={lons}"
                           f"&hourly=precipitation,temperature_2m&models={model}&forecast_hours=48"))
        for name, r in zip(POINTS, d if isinstance(d, list) else [d]):
            t = r["hourly"]["temperature_2m"]; p = r["hourly"]["precipitation"]
            ok = sum(v is not None for v in t)
            print(f"{model:28s} {name:9s} grid point {r['latitude']:.3f},{r['longitude']:.3f}  "
                  f"hours with data {ok}/{len(t)}  first temps {t[:3]}  rain sum {sum(v or 0 for v in p):.1f} mm")
    except urllib.error.HTTPError as e:
        print(model, "Open-Meteo failed:", e, e.read()[:300])
    except Exception as e:
        print(model, "Open-Meteo failed:", e)
for name, (la, lo) in POINTS.items():
    try:
        r = json.loads(get(f"https://api.open-meteo.com/v1/dwd-icon?latitude={la}&longitude={lo}&hourly=temperature_2m,precipitation&models=icon_d2&forecast_hours=24"))
        t = r["hourly"]["temperature_2m"]; print("dwd-icon icon_d2", name, r["latitude"], r["longitude"], "hours with data", sum(v is not None for v in t), t[:3])
    except urllib.error.HTTPError as e:
        print("dwd-icon icon_d2", name, e, e.read()[:200])

print("\n=== DWD open data: ICON-D2 regular grid bounds ===")
try:
    base = "https://opendata.dwd.de/weather/nwp/icon-d2/grib/"
    runs = sorted(set(re.findall(r'href="(\d\d)/"', get(base).decode())))
    for run in reversed(runs):
        lst = get(f"{base}{run}/tot_prec/").decode()
        files = sorted(set(re.findall(r'href="(icon-d2_germany_regular-lat-lon_single-level_\d+_006_2d_tot_prec\.grib2\.bz2)"', lst)))
        if files: break
    url = f"{base}{run}/tot_prec/{files[-1]}"; print("file", url)
    import eccodes
    with tempfile.NamedTemporaryFile(suffix=".grib2") as f:
        f.write(bz2.decompress(get(url))); f.flush()
        with open(f.name, "rb") as fh:
            g = eccodes.codes_grib_new_from_file(fh)
            keys = ["latitudeOfFirstGridPointInDegrees", "latitudeOfLastGridPointInDegrees",
                    "longitudeOfFirstGridPointInDegrees", "longitudeOfLastGridPointInDegrees", "Ni", "Nj", "iDirectionIncrementInDegrees"]
            print({k: eccodes.codes_get(g, k) for k in keys})
            for name, (la, lo) in POINTS.items():
                n = eccodes.codes_grib_find_nearest(g, la, lo)[0]
                print(f"{name:9s} nearest {n['lat']:.3f},{n['lon']:.3f} value {n['value']}")
            print("missing value marker", eccodes.codes_get(g, "missingValue"))
except Exception as e:
    print("ICON-D2 GRIB check failed:", repr(e))

