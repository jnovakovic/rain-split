# Forecast check

Updated 2026-12-30T14:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=9978) | 1.21 (+0.2, n=5063) | 2.44 (-1.8, n=10596) | 1.63 (-1.2, n=10208) |
| 0-24 h | 2.12 (-0.1, n=3673) | 1.15 (+0.1, n=1859) | 2.29 (-1.7, n=3729) | 1.34 (-0.9, n=3634) |
| 25-48 h | 2.23 (-0.1, n=3335) | 1.19 (+0.2, n=1688) | 2.45 (-1.8, n=3421) | 1.48 (-1.0, n=3291) |
| 49-72 h | 2.32 (+0.1, n=2970) | 1.31 (+0.4, n=1516) | 2.59 (-1.9, n=3446) | 2.11 (-1.6, n=3283) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.35 (+2.3, n=2777) | 0.96 (+0.6, n=1410) | 1.68 (-1.6, n=2948) | 1.59 (-1.3, n=2844) |
| Sinj | 2.49 (-0.4, n=352) | 2.41 (+0.2, n=180) | 3.43 (-2.4, n=378) | 2.44 (+0.1, n=356) |
| Makarska | 3.17 (-3.1, n=2777) | 1.39 (+0.1, n=1410) | 4.48 (-4.5, n=2948) | 2.09 (-2.0, n=2844) |
| Hvar | 1.19 (-0.1, n=2776) | 1.08 (+0.1, n=1409) | 1.28 (-0.5, n=2946) | 1.34 (-0.9, n=2843) |
| Komiža | 1.99 (+1.5, n=1296) | 1.33 (-0.0, n=654) | 1.91 (+0.8, n=1376) | 1.13 (-0.1, n=1321) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5287) | caught 61%, false 42%, 0.10 mm (n=2614) | caught 90%, false 64%, 0.12 mm (n=5592) | caught 52%, false 55%, 0.09 mm (n=5545) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1930) | caught 63%, false 33%, 0.13 mm (n=954) | caught 91%, false 62%, 0.18 mm (n=1962) | caught 59%, false 48%, 0.14 mm (n=1956) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1746) | caught 61%, false 50%, 0.12 mm (n=864) | caught 93%, false 61%, 0.12 mm (n=1788) | caught 51%, false 56%, 0.10 mm (n=1767) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1611) | caught 33%, false 70%, 0.04 mm (n=796) | caught 72%, false 82%, 0.05 mm (n=1842) | caught 12%, false 92%, 0.03 mm (n=1822) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13555) | caught 44%, false 35%, 0.20 mm (n=6690) | caught 78%, false 52%, 0.22 mm (n=14365) | caught 45%, false 41%, 0.21 mm (n=14220) |
| 0-24 h | caught 38%, false 29%, 0.36 mm (n=4995) | caught 48%, false 26%, 0.32 mm (n=2470) | caught 81%, false 43%, 0.32 mm (n=5080) | caught 50%, false 31%, 0.33 mm (n=5060) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4520) | caught 45%, false 40%, 0.18 mm (n=2230) | caught 81%, false 53%, 0.24 mm (n=4640) | caught 45%, false 46%, 0.23 mm (n=4580) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4040) | caught 12%, false 82%, 0.07 mm (n=1990) | caught 52%, false 79%, 0.08 mm (n=4645) | caught 16%, false 79%, 0.06 mm (n=4580) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.9, n=2602) | 1.76 (-1.0, n=1410) | 1.76 (-1.2, n=2948) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
