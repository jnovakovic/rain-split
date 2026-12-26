# Forecast check

Updated 2026-12-26T18:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=6020) | 1.09 (-0.0, n=3071) | 2.37 (-2.0, n=6459) | 1.63 (-1.3, n=6062) |
| 0-24 h | 1.81 (-0.3, n=2350) | 1.00 (-0.2, n=1195) | 2.14 (-1.8, n=2418) | 1.33 (-1.1, n=2306) |
| 25-48 h | 2.04 (-0.5, n=2007) | 1.05 (-0.1, n=1024) | 2.40 (-2.0, n=2093) | 1.51 (-1.2, n=1963) |
| 49-72 h | 2.13 (-0.2, n=1663) | 1.25 (+0.2, n=852) | 2.62 (-2.2, n=1948) | 2.14 (-1.7, n=1793) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.91 (+1.9, n=1680) | 0.99 (+0.8, n=858) | 1.40 (-1.4, n=1801) | 1.57 (-1.3, n=1694) |
| Sinj | 1.89 (-1.2, n=210) | 1.53 (-0.7, n=108) | 3.25 (-3.2, n=227) | 1.67 (-0.8, n=208) |
| Makarska | 3.15 (-3.1, n=1680) | 1.15 (-0.5, n=858) | 4.81 (-4.8, n=1801) | 2.25 (-2.2, n=1694) |
| Hvar | 0.99 (-0.3, n=1679) | 0.95 (-0.3, n=857) | 1.09 (-0.8, n=1799) | 1.30 (-0.9, n=1693) |
| Komiža | 1.74 (+1.2, n=771) | 1.33 (-0.2, n=390) | 1.70 (+0.7, n=831) | 1.10 (-0.1, n=773) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3081) | caught 61%, false 42%, 0.17 mm (n=1510) | caught 90%, false 64%, 0.20 mm (n=3298) | caught 52%, false 55%, 0.16 mm (n=3245) |
| 0-24 h | caught 36%, false 44%, 0.25 mm (n=1196) | caught 63%, false 33%, 0.22 mm (n=586) | caught 91%, false 62%, 0.29 mm (n=1232) | caught 59%, false 48%, 0.23 mm (n=1220) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=1010) | caught 61%, false 50%, 0.21 mm (n=496) | caught 93%, false 61%, 0.21 mm (n=1052) | caught 51%, false 56%, 0.17 mm (n=1031) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=875) | caught 33%, false 70%, 0.08 mm (n=428) | caught 72%, false 82%, 0.08 mm (n=1014) | caught 12%, false 92%, 0.05 mm (n=994) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.36 mm (n=8040) | caught 45%, false 35%, 0.34 mm (n=3930) | caught 79%, false 52%, 0.36 mm (n=8630) | caught 46%, false 41%, 0.35 mm (n=8470) |
| 0-24 h | caught 39%, false 29%, 0.57 mm (n=3160) | caught 48%, false 26%, 0.51 mm (n=1550) | caught 82%, false 43%, 0.50 mm (n=3255) | caught 51%, false 31%, 0.52 mm (n=3220) |
| 25-48 h | caught 17%, false 57%, 0.35 mm (n=2680) | caught 46%, false 40%, 0.31 mm (n=1310) | caught 83%, false 53%, 0.40 mm (n=2800) | caught 46%, false 46%, 0.38 mm (n=2740) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2200) | caught 14%, false 82%, 0.14 mm (n=1070) | caught 56%, false 79%, 0.14 mm (n=2575) | caught 17%, false 79%, 0.10 mm (n=2510) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.8, n=1591) | 1.91 (-0.9, n=858) | 2.13 (-1.5, n=1801) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
