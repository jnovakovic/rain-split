"""Quick check, every 30 minutes: is anything new since data.json was made?
Prints the reasons and writes need=true|false to $GITHUB_OUTPUT."""
import datetime as dt, json, os, sys
from runs import UTC, ALADIN_READER, aladin_runs, ec_latest, icon_latest

MAX_AGE = dt.timedelta(minutes=50)   # radar and stations: a full update at every check that finds them older than this


def main(prev_path):
    st = json.load(open(prev_path)).get("status", {}) if os.path.exists(prev_path) else {}
    now = dt.datetime.now(UTC)
    why = []

    gen = st.get("generated")
    if not gen or now - dt.datetime.fromisoformat(gen) > MAX_AGE:
        why.append("radar and stations are due")

    al = aladin_runs()
    rain = al.get("rain")
    if rain and rain != st.get("aladin_run"):
        why.append(f"new ALADIN run {rain}")
    elif rain and st.get("aladin_reader") != ALADIN_READER:
        why.append("ALADIN maps are read a new way: read the run again")
    for key, field in (("temp", "aladin_temp_run"), ("wind", "aladin_wind_run")):
        if al.get(key) and al.get(key) == rain and al[key] != st.get(field):
            why.append(f"ALADIN {key} maps for run {al[key]}")

    ec = ec_latest(now)
    if ec and ec.isoformat() != st.get("ecmwf_run"):
        why.append(f"new ECMWF run {ec.isoformat()}")

    ic = icon_latest()
    if ic and ic != st.get("icon_run"):
        why.append(f"new ICON-2I run {ic}")

    need = bool(why)
    print("update:", "; ".join(why) if need else "nothing new")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"need={'true' if need else 'false'}\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site/data.json")
