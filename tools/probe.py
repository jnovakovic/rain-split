import re, urllib.request, time
import eccodes as e
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "rain-split"}), timeout=600).read()
B = "https://meteohub.agenziaitaliameteo.it/nwp/ICON-2I_SURFACE_PRESSURE_LEVELS/"
runs = sorted(set(re.findall(r'href="(\d{10})/"', get(B).decode())))
t0 = time.time(); b = get(B + runs[-1] + "/TOT_PREC/ICON_2I_SURFACE_PRESSURE_LEVELS_" + runs[-1] + "_surface-0.grib"); print("MB", len(b) / 1e6, "s", round(time.time() - t0))
r = urllib.request.urlopen(urllib.request.Request(B + runs[-1] + "/T_2M/ICON_2I_SURFACE_PRESSURE_LEVELS_" + runs[-1] + "_heightAboveGround-2.grib", headers={"Range": "bytes=0-99", "User-Agent": "rain-split"}), timeout=60)
print("range status", r.status, r.headers.get("Content-Range"), r.headers.get("Accept-Ranges"))
open("/tmp/x.grib", "wb").write(b)
f = open("/tmp/x.grib", "rb"); n = 0; steps = []
while True:
    g = e.codes_grib_new_from_file(f)
    if g is None: break
    n += 1
    if n == 1: print({k: e.codes_get(g, k) for k in ['gridType', 'Ni', 'Nj', 'latitudeOfFirstGridPointInDegrees', 'latitudeOfLastGridPointInDegrees', 'longitudeOfFirstGridPointInDegrees', 'longitudeOfLastGridPointInDegrees', 'iDirectionIncrementInDegrees', 'jDirectionIncrementInDegrees', 'shortName', 'units', 'totalLength']})
    steps.append(e.codes_get(g, "stepRange"))
    if n == 13: print("Split", e.codes_grib_find_nearest(g, 43.508, 16.44)[0])
print("messages", n, steps[:5], steps[-3:])
