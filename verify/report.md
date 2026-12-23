# Forecast check

Updated 2026-12-23T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.86 (-0.3, n=2672) | 1.11 (+0.4, n=1397) | 1.83 (-1.4, n=2965) | 1.38 (-0.9, n=2578) |
| 0-24 h | 1.60 (-0.3, n=1234) | 0.97 (+0.1, n=637) | 1.67 (-1.3, n=1299) | 1.20 (-0.9, n=1190) |
| 25-48 h | 1.97 (-0.5, n=891) | 1.02 (+0.3, n=466) | 1.87 (-1.4, n=977) | 1.40 (-1.0, n=847) |
| 49-72 h | 2.27 (-0.1, n=547) | 1.57 (+1.0, n=294) | 2.08 (-1.5, n=689) | 1.73 (-0.9, n=541) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=744) | 1.31 (+1.3, n=390) | 0.90 (-0.8, n=826) | 0.92 (-0.3, n=719) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.69 (-2.7, n=101) | 1.31 (-0.7, n=85) |
| Makarska | 2.84 (-2.8, n=744) | 1.15 (-0.0, n=390) | 3.71 (-3.7, n=826) | 1.99 (-2.0, n=719) |
| Hvar | 0.98 (-0.4, n=743) | 0.82 (+0.0, n=389) | 0.86 (-0.6, n=824) | 1.30 (-0.9, n=718) |
| Komiža | 1.73 (+1.0, n=351) | 1.27 (+0.2, n=180) | 1.62 (+0.9, n=388) | 1.24 (-0.1, n=337) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.38 mm (n=1209) | caught 61%, false 40%, 0.46 mm (n=574) | caught 90%, false 64%, 0.48 mm (n=1348) | caught 52%, false 55%, 0.40 mm (n=1295) |
| 0-24 h | caught 36%, false 44%, 0.52 mm (n=572) | caught 63%, false 30%, 0.46 mm (n=274) | caught 91%, false 61%, 0.57 mm (n=608) | caught 59%, false 48%, 0.47 mm (n=596) |
| 25-48 h | caught 10%, false 72%, 0.36 mm (n=386) | caught 61%, false 50%, 0.56 mm (n=184) | caught 93%, false 60%, 0.50 mm (n=428) | caught 51%, false 56%, 0.44 mm (n=407) |
| 49-72 h | caught 11%, false 60%, 0.10 mm (n=251) | caught 33%, false 70%, 0.28 mm (n=116) | caught 72%, false 82%, 0.27 mm (n=312) | caught 12%, false 91%, 0.18 mm (n=292) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.85 mm (n=3360) | caught 50%, false 35%, 0.82 mm (n=1590) | caught 87%, false 52%, 0.81 mm (n=3755) | caught 51%, false 40%, 0.81 mm (n=3595) |
| 0-24 h | caught 41%, false 29%, 1.10 mm (n=1600) | caught 51%, false 25%, 1.01 mm (n=770) | caught 85%, false 42%, 0.95 mm (n=1695) | caught 54%, false 30%, 1.00 mm (n=1660) |
| 25-48 h | caught 19%, false 57%, 0.82 mm (n=1120) | caught 54%, false 40%, 0.74 mm (n=530) | caught 90%, false 53%, 0.88 mm (n=1240) | caught 51%, false 45%, 0.87 mm (n=1180) |
| 49-72 h | caught 10%, false 80%, 0.28 mm (n=640) | caught 25%, false 82%, 0.46 mm (n=290) | caught 82%, false 78%, 0.42 mm (n=820) | caught 28%, false 78%, 0.30 mm (n=755) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.85 (-0.1, n=733) | 1.70 (-0.2, n=390) | 1.80 (-1.1, n=826) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
