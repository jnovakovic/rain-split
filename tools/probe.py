import re, urllib.request, tempfile, os
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "rain-split"}), timeout=300).read()
B = "https://meteohub.agenziaitaliameteo.it/nwp/ICON-2I_SURFACE_PRESSURE_LEVELS/"
runs = sorted(set(re.findall(r'href="(\d{10})/"', get(B).decode())))
for v in ("TOT_PREC", "T_2M", "U_10M", "CLCT"):
    t = get(B + runs[-1] + "/" + v + "/").decode()
    files = re.findall(r'href="([^"?/][^"]*)"', t)
    print(v, len(files), files[:3], files[-2:])
    sizes = re.findall(r'(\d\d-\w{3}-\d{4} \d\d:\d\d)\s+(\d+)', re.sub(r"<[^>]+>", " ", t))
    print("  times/sizes", sizes[:2], sizes[-1:])
f = re.findall(r'href="([^"?/][^"]*)"', get(B + runs[-1] + "/TOT_PREC/").decode())[5]
b = get(B + runs[-1] + "/TOT_PREC/" + f); print("file", f, len(b), b[:8])
open("/tmp/x.grib", "wb").write(b)
os.system("pip -q install eccodes >/dev/null 2>&1; python3 -c \"import eccodes as e;f=open('/tmp/x.grib','rb');n=0\nwhile True:\n  g=e.codes_grib_new_from_file(f)\n  if g is None: break\n  n+=1\n  if n==1: print({k:e.codes_get(g,k) for k in ['gridType','Ni','Nj','latitudeOfFirstGridPointInDegrees','latitudeOfLastGridPointInDegrees','longitudeOfFirstGridPointInDegrees','longitudeOfLastGridPointInDegrees','iDirectionIncrementInDegrees','jDirectionIncrementInDegrees','shortName','stepRange','units']})\nprint('messages',n)\"")
