import re, urllib.request
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "rain-split"}), timeout=300).read()
B = "https://meteohub.agenziaitaliameteo.it/nwp/ICON-2I_SURFACE_PRESSURE_LEVELS/"
s = get(B).decode()
runs = sorted(set(re.findall(r'href="(\d{10})/"', s))); print(runs)
idx = get(B + "ICON_2I_shortname_parameter_index.txt").decode(); print(idx[:3000])
r = get(B + runs[-1] + "/").decode(); print(re.sub(r"<[^>]+>", " ", r)[:3000])
subs = re.findall(r'href="([^"?/][^"]*/)"', r)
for sd in subs[:3]:
    t = get(B + runs[-1] + "/" + sd).decode(); print("==", sd); print(re.sub(r"<[^>]+>", " ", t)[:1500])
