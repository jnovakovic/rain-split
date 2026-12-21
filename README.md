# Rain Split

Hourly rain map and forecast for the Split area (Croatia), 24 hours back to 72 hours ahead.

- **Radar and stations:** DHMZ (Croatian Meteorological and Hydrological Service), open licence of the Republic of Croatia.
- **Forecasts:** DHMZ ALADIN-HR4, ItaliaMeteo ICON-2I (2.2 km, Meteohub open data) and ECMWF IFS open data (CC BY 4.0).
- **Coastline:** GSHHG.

## How it works

- `pipeline/update.py` downloads the DHMZ radar composite and station readings (filling in any of the last 24 hours from DHMZ's hourly archives), the 72 ALADIN maps, and new ICON-2I and ECMWF runs, reads them onto the app's map grid and writes `site/data.json`.
- `.github/workflows/update.yml` runs the script and publishes `site/` with GitHub Pages.
- `site/index.html` is the app: swipe the map or drag the hourly strip; ALADIN / ICON / ECMWF switch for forecast hours.

## Refresh

Every 30 minutes it checks prognoza.hr and ECMWF, and updates as soon as a new ALADIN, ICON-2I or ECMWF run is out (radar and stations at least every 3 hours). For an extra update: Actions → **Update rain data** → **Run workflow** (the ↻ button in the app opens that page).

## Forecast check

Each update logs every new ALADIN, ICON-2I and ECMWF run and DHMZ's own 7-day forecast (temperature, wind at Split, rain), the hourly station readings and the radar over each station town, the hourly rain measured by the automatic gauges at Split-Marjan and Makarska, and DHMZ's daily rain-gauge totals into `verify/` (`forecasts.csv`, `obs.csv`, `rain1h.csv`, `rain24.csv`). It rewrites `verify/report.md` with the error of each source by town and lead time, for temperature, hourly rain (against the gauges, and against the radar), daily rain (against the gauges) and wind.

Past hours in the app show the rain measured at Split-Marjan in that hour. DHMZ publishes the automatic stations only as graphs (`vrijeme.hr/amp/<station>.png`), so `pipeline/gauges.py` reads the hourly bars off the graph; its readings match the 6-hour sums DHMZ prints on the same graph. Where the gauge has no value, the app falls back to the radar and says so.

## Credits for the weather icons

The weather icon on the map uses [Meteocons](https://github.com/basmilius/weather-icons) by Bas Milius, MIT licence (`site/wx/LICENSE`). It shows the weather at Split for the hour on screen: rain first (measured for past hours, radar now, the selected model ahead), otherwise cloud cover (ICON or ECMWF, as the cloud layer), with day or night from the sun at Split.
