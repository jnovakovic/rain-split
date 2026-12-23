# Forecast check

Updated 2026-12-23T17:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.83 (-0.3, n=2888) | 1.12 (+0.3, n=1505) | 1.82 (-1.4, n=3198) | 1.37 (-0.9, n=2801) |
| 0-24 h | 1.59 (-0.3, n=1306) | 0.98 (+0.1, n=673) | 1.67 (-1.3, n=1377) | 1.19 (-0.9, n=1262) |
| 25-48 h | 1.93 (-0.5, n=963) | 1.04 (+0.3, n=502) | 1.86 (-1.5, n=1049) | 1.41 (-1.0, n=919) |
| 49-72 h | 2.17 (-0.1, n=619) | 1.54 (+0.9, n=330) | 2.02 (-1.5, n=772) | 1.68 (-0.9, n=620) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.82 (+1.8, n=804) | 1.32 (+1.3, n=420) | 0.87 (-0.8, n=890) | 0.91 (-0.4, n=781) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.77 (-2.8, n=804) | 1.14 (-0.1, n=420) | 3.68 (-3.7, n=890) | 1.97 (-2.0, n=781) |
| Hvar | 0.99 (-0.5, n=803) | 0.83 (-0.0, n=419) | 0.91 (-0.6, n=888) | 1.29 (-0.9, n=780) |
| Komiža | 1.70 (+0.9, n=375) | 1.30 (+0.1, n=192) | 1.65 (+0.7, n=417) | 1.27 (-0.2, n=362) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.35 mm (n=1329) | caught 61%, false 40%, 0.41 mm (n=634) | caught 90%, false 64%, 0.44 mm (n=1476) | caught 52%, false 55%, 0.36 mm (n=1419) |
| 0-24 h | caught 36%, false 44%, 0.48 mm (n=612) | caught 63%, false 30%, 0.43 mm (n=294) | caught 91%, false 61%, 0.54 mm (n=650) | caught 59%, false 48%, 0.44 mm (n=636) |
| 25-48 h | caught 10%, false 72%, 0.33 mm (n=426) | caught 61%, false 50%, 0.50 mm (n=204) | caught 93%, false 60%, 0.46 mm (n=468) | caught 51%, false 56%, 0.40 mm (n=447) |
| 49-72 h | caught 11%, false 60%, 0.09 mm (n=291) | caught 33%, false 70%, 0.24 mm (n=136) | caught 72%, false 82%, 0.24 mm (n=358) | caught 12%, false 91%, 0.15 mm (n=336) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.78 mm (n=3660) | caught 50%, false 35%, 0.75 mm (n=1740) | caught 87%, false 52%, 0.75 mm (n=4075) | caught 51%, false 40%, 0.75 mm (n=3905) |
| 0-24 h | caught 41%, false 29%, 1.04 mm (n=1700) | caught 51%, false 25%, 0.95 mm (n=820) | caught 85%, false 42%, 0.89 mm (n=1800) | caught 54%, false 30%, 0.95 mm (n=1760) |
| 25-48 h | caught 19%, false 57%, 0.75 mm (n=1220) | caught 54%, false 40%, 0.67 mm (n=580) | caught 90%, false 53%, 0.82 mm (n=1340) | caught 51%, false 45%, 0.80 mm (n=1280) |
| 49-72 h | caught 10%, false 80%, 0.24 mm (n=740) | caught 25%, false 82%, 0.39 mm (n=340) | caught 82%, false 78%, 0.36 mm (n=935) | caught 28%, false 78%, 0.27 mm (n=865) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.78 (-0.0, n=788) | 1.65 (-0.2, n=420) | 1.74 (-1.0, n=890) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
