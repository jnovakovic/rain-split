# Rain Split

Hourly rain map and forecast for the Split area (Croatia), 24 hours back to 72 hours ahead.

- **Radar and stations:** DHMZ (Croatian Meteorological and Hydrological Service), open licence of the Republic of Croatia.
- **Forecasts:** DHMZ ALADIN-HR4, and ECMWF IFS open data (CC BY 4.0).
- **Coastline:** GSHHG.

## How it works

- `pipeline/update.py` downloads the current DHMZ radar composite, the 72 ALADIN rain maps, DHMZ station readings and (when a new run is out) ECMWF IFS fields, reads them onto the app's map grid and writes `site/data.json`. Each run keeps the previous radar hours, so the last 24 hours build up over time.
- `.github/workflows/update.yml` runs the script and publishes `site/` with GitHub Pages.
- `site/index.html` is the app: swipe the map or drag the hourly strip; ALADIN / ECMWF switch for forecast hours.

## Refresh

Every 30 minutes it checks prognoza.hr and ECMWF, and updates as soon as a new ALADIN or ECMWF run is out (radar and stations at least every 3 hours). For an extra update: Actions → **Update rain data** → **Run workflow** (the ↻ button in the app opens that page).
