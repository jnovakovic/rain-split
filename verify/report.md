# Forecast check

Updated 2026-12-27T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.2, n=6800) | 1.13 (+0.1, n=3461) | 2.48 (-2.0, n=7269) | 1.62 (-1.2, n=6874) |
| 0-24 h | 1.95 (-0.2, n=2610) | 1.04 (-0.1, n=1325) | 2.24 (-1.8, n=2675) | 1.33 (-1.0, n=2566) |
| 25-48 h | 2.13 (-0.3, n=2267) | 1.10 (+0.0, n=1154) | 2.51 (-2.0, n=2353) | 1.48 (-1.1, n=2223) |
| 49-72 h | 2.22 (-0.0, n=1923) | 1.28 (+0.3, n=982) | 2.72 (-2.2, n=2241) | 2.12 (-1.6, n=2085) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.15 (+2.1, n=1896) | 0.95 (+0.7, n=966) | 1.60 (-1.6, n=2026) | 1.56 (-1.3, n=1919) |
| Sinj | 2.09 (-1.0, n=234) | 1.73 (-0.4, n=120) | 3.32 (-3.2, n=253) | 1.87 (-0.5, n=233) |
| Makarska | 3.15 (-3.1, n=1896) | 1.23 (-0.3, n=966) | 4.93 (-4.9, n=2026) | 2.21 (-2.2, n=1919) |
| Hvar | 1.03 (-0.2, n=1895) | 1.03 (-0.1, n=965) | 1.12 (-0.6, n=2024) | 1.27 (-0.9, n=1918) |
| Komiža | 1.94 (+1.4, n=879) | 1.35 (-0.0, n=444) | 1.77 (+0.8, n=940) | 1.16 (-0.0, n=885) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3513) | caught 61%, false 42%, 0.15 mm (n=1726) | caught 90%, false 64%, 0.17 mm (n=3748) | caught 52%, false 55%, 0.14 mm (n=3695) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1340) | caught 63%, false 33%, 0.20 mm (n=658) | caught 91%, false 62%, 0.26 mm (n=1376) | caught 59%, false 48%, 0.21 mm (n=1364) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1154) | caught 61%, false 50%, 0.18 mm (n=568) | caught 93%, false 61%, 0.18 mm (n=1196) | caught 51%, false 56%, 0.15 mm (n=1175) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1019) | caught 33%, false 70%, 0.06 mm (n=500) | caught 72%, false 82%, 0.07 mm (n=1176) | caught 12%, false 92%, 0.05 mm (n=1156) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.32 mm (n=9120) | caught 45%, false 35%, 0.30 mm (n=4470) | caught 79%, false 52%, 0.32 mm (n=9755) | caught 46%, false 41%, 0.31 mm (n=9595) |
| 0-24 h | caught 39%, false 29%, 0.51 mm (n=3520) | caught 48%, false 26%, 0.46 mm (n=1730) | caught 82%, false 43%, 0.45 mm (n=3615) | caught 51%, false 31%, 0.47 mm (n=3580) |
| 25-48 h | caught 17%, false 57%, 0.31 mm (n=3040) | caught 46%, false 40%, 0.27 mm (n=1490) | caught 83%, false 53%, 0.36 mm (n=3160) | caught 46%, false 46%, 0.34 mm (n=3100) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2560) | caught 14%, false 82%, 0.12 mm (n=1250) | caught 56%, false 79%, 0.12 mm (n=2980) | caught 17%, false 79%, 0.09 mm (n=2915) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.08 (-0.9, n=1789) | 1.92 (-1.0, n=966) | 2.00 (-1.4, n=2026) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
