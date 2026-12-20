# Forecast check

Updated 2026-12-20T13:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.90 (+0.1, n=238) | 0.93 (-0.4, n=139) | 1.62 (-1.6, n=323) | 0.95 (-0.8, n=194) |
| 0-24 h | 0.90 (+0.1, n=233) | 0.92 (-0.4, n=134) | 1.66 (-1.6, n=289) | 0.95 (-0.8, n=194) |
| 25-48 h | 1.00 (-0.6, n=5) | 1.12 (-0.9, n=5) | 1.25 (-1.2, n=34) | – |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.50 (+1.5, n=64) | 0.91 (+0.9, n=38) | 1.04 (-1.0, n=88) | 0.93 (-0.9, n=52) |
| Sinj | 1.55 (-1.6, n=10) | 1.08 (-1.1, n=6) | 2.98 (-3.0, n=13) | 1.15 (-1.1, n=8) |
| Makarska | 1.13 (-1.1, n=64) | 1.06 (-1.0, n=38) | 3.68 (-3.7, n=88) | 1.85 (-1.9, n=52) |
| Hvar | 0.29 (+0.0, n=63) | 0.68 (-0.7, n=37) | 0.62 (-0.6, n=86) | 0.42 (-0.1, n=51) |
| Komiža | 0.32 (+0.2, n=37) | 1.15 (-1.1, n=20) | 0.33 (-0.2, n=48) | 0.27 (+0.0, n=31) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 17%, false 41%, 0.72 mm (n=195) | caught 38%, false 12%, 0.54 mm (n=65) | caught 72%, false 45%, 0.50 mm (n=285) | caught 49%, false 33%, 0.57 mm (n=260) |
| 0-24 h | caught 17%, false 41%, 0.72 mm (n=195) | caught 38%, false 12%, 0.54 mm (n=65) | caught 73%, false 44%, 0.50 mm (n=280) | caught 49%, false 33%, 0.57 mm (n=260) |
| 25-48 h | – | – | caught 0%, false 100%, 0.38 mm (n=5) | – |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.44 (-1.1, n=64) | 2.65 (-1.6, n=38) | 3.83 (-3.5, n=88) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
