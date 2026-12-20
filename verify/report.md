# Forecast check

Updated 2026-12-20T12:15Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.89 (+0.1, n=218) | 0.92 (-0.4, n=129) | 1.61 (-1.6, n=303) | 0.91 (-0.8, n=174) |
| 0-24 h | 0.89 (+0.1, n=218) | 0.92 (-0.4, n=129) | 1.66 (-1.6, n=279) | 0.91 (-0.8, n=174) |
| 25-48 h | – | – | 1.01 (-1.0, n=24) | – |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.53 (+1.5, n=60) | 0.92 (+0.9, n=36) | 1.05 (-1.0, n=84) | 0.84 (-0.8, n=48) |
| Sinj | 1.33 (-1.3, n=6) | 0.95 (-1.0, n=4) | 2.89 (-2.9, n=9) | 1.15 (-1.0, n=4) |
| Makarska | 1.09 (-1.1, n=60) | 1.00 (-0.9, n=36) | 3.66 (-3.7, n=84) | 1.80 (-1.8, n=48) |
| Hvar | 0.30 (+0.0, n=59) | 0.68 (-0.7, n=35) | 0.61 (-0.6, n=82) | 0.43 (-0.1, n=47) |
| Komiža | 0.33 (+0.2, n=33) | 1.18 (-1.2, n=18) | 0.35 (-0.2, n=44) | 0.29 (+0.0, n=27) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 18%, false 39%, 0.76 mm (n=180) | caught 39%, false 12%, 0.58 mm (n=60) | caught 75%, false 43%, 0.51 mm (n=270) | caught 52%, false 30%, 0.60 mm (n=240) |
| 0-24 h | caught 18%, false 39%, 0.76 mm (n=180) | caught 39%, false 12%, 0.58 mm (n=60) | caught 75%, false 43%, 0.51 mm (n=270) | caught 52%, false 30%, 0.60 mm (n=240) |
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
| 2.41 (-1.0, n=60) | 2.66 (-1.6, n=36) | 3.79 (-3.4, n=84) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
