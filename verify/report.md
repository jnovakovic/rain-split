# Forecast check

Updated 2026-12-27T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=7244) | 1.14 (+0.1, n=3683) | 2.46 (-2.0, n=7744) | 1.60 (-1.2, n=7332) |
| 0-24 h | 1.97 (-0.2, n=2758) | 1.06 (-0.0, n=1399) | 2.24 (-1.8, n=2831) | 1.32 (-1.0, n=2714) |
| 25-48 h | 2.13 (-0.2, n=2415) | 1.11 (+0.1, n=1228) | 2.49 (-2.0, n=2501) | 1.45 (-1.1, n=2371) |
| 49-72 h | 2.23 (+0.0, n=2071) | 1.28 (+0.3, n=1056) | 2.70 (-2.2, n=2412) | 2.11 (-1.6, n=2247) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=2016) | 0.96 (+0.7, n=1026) | 1.58 (-1.5, n=2154) | 1.53 (-1.2, n=2043) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.53 (-3.5, n=278) | 2.01 (-0.7, n=257) |
| Makarska | 3.11 (-3.1, n=2016) | 1.26 (-0.3, n=1026) | 4.87 (-4.9, n=2154) | 2.17 (-2.2, n=2043) |
| Hvar | 1.06 (-0.1, n=2015) | 1.03 (-0.1, n=1025) | 1.12 (-0.6, n=2152) | 1.28 (-0.8, n=2042) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1006) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3753) | caught 61%, false 42%, 0.14 mm (n=1846) | caught 90%, false 64%, 0.16 mm (n=4004) | caught 52%, false 55%, 0.13 mm (n=3943) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1420) | caught 63%, false 33%, 0.18 mm (n=698) | caught 91%, false 62%, 0.24 mm (n=1460) | caught 59%, false 48%, 0.19 mm (n=1444) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1234) | caught 61%, false 50%, 0.17 mm (n=608) | caught 93%, false 61%, 0.17 mm (n=1276) | caught 51%, false 56%, 0.14 mm (n=1255) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1099) | caught 33%, false 70%, 0.06 mm (n=540) | caught 72%, false 82%, 0.07 mm (n=1268) | caught 12%, false 92%, 0.04 mm (n=1244) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.30 mm (n=9720) | caught 44%, false 35%, 0.28 mm (n=4770) | caught 78%, false 52%, 0.30 mm (n=10395) | caught 45%, false 41%, 0.29 mm (n=10215) |
| 0-24 h | caught 38%, false 29%, 0.48 mm (n=3720) | caught 48%, false 26%, 0.43 mm (n=1830) | caught 81%, false 43%, 0.43 mm (n=3825) | caught 50%, false 31%, 0.45 mm (n=3780) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3240) | caught 45%, false 40%, 0.25 mm (n=1590) | caught 81%, false 53%, 0.34 mm (n=3360) | caught 45%, false 46%, 0.32 mm (n=3300) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2760) | caught 12%, false 82%, 0.11 mm (n=1350) | caught 52%, false 79%, 0.12 mm (n=3210) | caught 16%, false 79%, 0.08 mm (n=3135) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-0.9, n=1899) | 1.84 (-0.9, n=1026) | 1.93 (-1.4, n=2154) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
