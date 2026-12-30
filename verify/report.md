# Forecast check

Updated 2026-12-30T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.16 (-0.0, n=9395) | 1.20 (+0.2, n=4769) | 2.47 (-1.8, n=9995) | 1.60 (-1.2, n=9597) |
| 0-24 h | 2.07 (-0.1, n=3482) | 1.13 (+0.1, n=1761) | 2.29 (-1.7, n=3546) | 1.32 (-0.9, n=3438) |
| 25-48 h | 2.17 (-0.1, n=3139) | 1.19 (+0.2, n=1590) | 2.49 (-1.9, n=3225) | 1.44 (-1.0, n=3095) |
| 49-72 h | 2.26 (+0.1, n=2774) | 1.32 (+0.3, n=1418) | 2.65 (-2.0, n=3224) | 2.09 (-1.6, n=3064) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.29 (+2.3, n=2622) | 0.93 (+0.6, n=1332) | 1.69 (-1.6, n=2787) | 1.61 (-1.4, n=2682) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=354) | 2.25 (-0.2, n=331) |
| Makarska | 3.07 (-3.0, n=2622) | 1.35 (-0.0, n=1332) | 4.56 (-4.6, n=2787) | 2.08 (-2.0, n=2682) |
| Hvar | 1.12 (+0.0, n=2621) | 1.12 (+0.1, n=1331) | 1.26 (-0.4, n=2785) | 1.25 (-0.8, n=2681) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1282) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4977) | caught 61%, false 42%, 0.11 mm (n=2458) | caught 90%, false 64%, 0.12 mm (n=5270) | caught 52%, false 55%, 0.10 mm (n=5221) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1828) | caught 63%, false 33%, 0.14 mm (n=902) | caught 91%, false 62%, 0.19 mm (n=1862) | caught 59%, false 48%, 0.15 mm (n=1852) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1642) | caught 61%, false 50%, 0.13 mm (n=812) | caught 93%, false 61%, 0.13 mm (n=1684) | caught 51%, false 56%, 0.11 mm (n=1663) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1507) | caught 33%, false 70%, 0.04 mm (n=744) | caught 72%, false 82%, 0.05 mm (n=1724) | caught 12%, false 92%, 0.03 mm (n=1706) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12780) | caught 44%, false 35%, 0.21 mm (n=6300) | caught 78%, false 52%, 0.23 mm (n=13560) | caught 45%, false 41%, 0.22 mm (n=13410) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4740) | caught 48%, false 26%, 0.34 mm (n=2340) | caught 81%, false 43%, 0.34 mm (n=4830) | caught 50%, false 31%, 0.35 mm (n=4800) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4260) | caught 45%, false 40%, 0.19 mm (n=2100) | caught 81%, false 53%, 0.26 mm (n=4380) | caught 45%, false 46%, 0.24 mm (n=4320) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3780) | caught 12%, false 82%, 0.08 mm (n=1860) | caught 52%, false 79%, 0.08 mm (n=4350) | caught 16%, false 79%, 0.06 mm (n=4290) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2460) | 1.79 (-1.0, n=1332) | 1.79 (-1.2, n=2787) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
