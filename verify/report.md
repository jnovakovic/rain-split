# Forecast check

Updated 2026-12-28T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.03 (-0.1, n=7880) | 1.15 (+0.1, n=4001) | 2.49 (-2.0, n=8389) | 1.63 (-1.2, n=8000) |
| 0-24 h | 1.93 (-0.2, n=2970) | 1.07 (-0.1, n=1505) | 2.27 (-1.8, n=3031) | 1.34 (-1.0, n=2926) |
| 25-48 h | 2.06 (-0.2, n=2627) | 1.13 (+0.1, n=1334) | 2.53 (-2.1, n=2713) | 1.45 (-1.0, n=2583) |
| 49-72 h | 2.13 (+0.0, n=2283) | 1.28 (+0.2, n=1162) | 2.70 (-2.2, n=2645) | 2.15 (-1.6, n=2491) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.13 (+2.1, n=2196) | 0.95 (+0.6, n=1116) | 1.64 (-1.6, n=2337) | 1.65 (-1.4, n=2232) |
| Sinj | 2.14 (-1.1, n=270) | 1.81 (-0.6, n=138) | 3.53 (-3.5, n=291) | 1.96 (-0.7, n=270) |
| Makarska | 2.94 (-2.9, n=2196) | 1.29 (-0.2, n=1116) | 4.83 (-4.8, n=2337) | 2.11 (-2.0, n=2232) |
| Hvar | 1.07 (-0.1, n=2195) | 1.04 (-0.1, n=1115) | 1.18 (-0.7, n=2335) | 1.31 (-0.8, n=2231) |
| Komiža | 1.94 (+1.5, n=1023) | 1.33 (-0.0, n=516) | 1.82 (+0.7, n=1089) | 1.14 (-0.0, n=1035) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4113) | caught 61%, false 42%, 0.13 mm (n=2026) | caught 90%, false 64%, 0.15 mm (n=4370) | caught 52%, false 55%, 0.12 mm (n=4321) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1540) | caught 63%, false 33%, 0.17 mm (n=758) | caught 91%, false 62%, 0.22 mm (n=1574) | caught 59%, false 48%, 0.18 mm (n=1564) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1354) | caught 61%, false 50%, 0.15 mm (n=668) | caught 93%, false 61%, 0.16 mm (n=1396) | caught 51%, false 56%, 0.13 mm (n=1375) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1219) | caught 33%, false 70%, 0.05 mm (n=600) | caught 72%, false 82%, 0.06 mm (n=1400) | caught 12%, false 92%, 0.04 mm (n=1382) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.28 mm (n=10620) | caught 44%, false 35%, 0.26 mm (n=5220) | caught 78%, false 52%, 0.28 mm (n=11310) | caught 45%, false 41%, 0.27 mm (n=11160) |
| 0-24 h | caught 38%, false 29%, 0.44 mm (n=4020) | caught 48%, false 26%, 0.40 mm (n=1980) | caught 81%, false 43%, 0.40 mm (n=4110) | caught 50%, false 31%, 0.41 mm (n=4080) |
| 25-48 h | caught 17%, false 57%, 0.27 mm (n=3540) | caught 45%, false 40%, 0.23 mm (n=1740) | caught 81%, false 53%, 0.31 mm (n=3660) | caught 45%, false 46%, 0.29 mm (n=3600) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=3060) | caught 12%, false 82%, 0.10 mm (n=1500) | caught 52%, false 79%, 0.10 mm (n=3540) | caught 16%, false 79%, 0.07 mm (n=3480) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.04 (-1.0, n=2064) | 1.90 (-1.1, n=1116) | 1.93 (-1.4, n=2337) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
