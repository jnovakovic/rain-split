# Forecast check

Updated 2026-12-20T02:42Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.98 (-0.3, n=80) | 0.97 (-0.5, n=53) | 2.04 (-2.0, n=145) | 1.16 (-1.1, n=51) |
| 0-24 h | 0.98 (-0.3, n=80) | 0.97 (-0.5, n=53) | 2.04 (-2.0, n=145) | 1.16 (-1.1, n=51) |
| 25-48 h | – | – | – | – |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.12 (+1.1, n=24) | 0.74 (+0.7, n=16) | 1.52 (-1.4, n=42) | 0.76 (-0.7, n=16) |
| Sinj | 0.87 (-0.9, n=3) | 0.55 (-0.6, n=2) | 2.44 (-2.4, n=5) | 0.30 (+0.3, n=1) |
| Makarska | 1.66 (-1.7, n=24) | 1.40 (-1.4, n=16) | 4.30 (-4.3, n=42) | 2.35 (-2.4, n=16) |
| Hvar | 0.30 (-0.2, n=23) | 0.71 (-0.7, n=15) | 0.70 (-0.7, n=40) | 0.54 (-0.5, n=15) |
| Komiža | 0.35 (-0.1, n=6) | 1.40 (-1.4, n=4) | 0.71 (-0.4, n=16) | 0.40 (-0.4, n=3) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 29%, 0.21 mm (n=50) | caught 25%, false 0%, 0.17 mm (n=10) | caught 75%, false 66%, 0.39 mm (n=110) | caught 75%, false 38%, 0.14 mm (n=80) |
| 0-24 h | caught 31%, false 29%, 0.21 mm (n=50) | caught 25%, false 0%, 0.17 mm (n=10) | caught 75%, false 66%, 0.39 mm (n=110) | caught 75%, false 38%, 0.14 mm (n=80) |
| 25-48 h | – | – | – | – |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.09 (+1.3, n=24) | 2.07 (+0.4, n=16) | 2.15 (-1.4, n=42) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
