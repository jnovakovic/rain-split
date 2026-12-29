# Forecast check

Updated 2026-12-29T14:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=8967) | 1.17 (+0.1, n=4547) | 2.49 (-1.9, n=9520) | 1.61 (-1.2, n=9134) |
| 0-24 h | 2.02 (-0.1, n=3329) | 1.09 (-0.0, n=1687) | 2.29 (-1.7, n=3385) | 1.32 (-1.0, n=3290) |
| 25-48 h | 2.13 (-0.1, n=2991) | 1.15 (+0.1, n=1516) | 2.51 (-1.9, n=3077) | 1.45 (-1.0, n=2947) |
| 49-72 h | 2.22 (+0.1, n=2647) | 1.29 (+0.3, n=1344) | 2.68 (-2.1, n=3058) | 2.11 (-1.6, n=2897) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=2495) | 0.93 (+0.6, n=1266) | 1.72 (-1.7, n=2648) | 1.63 (-1.4, n=2544) |
| Sinj | 2.33 (-0.8, n=317) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=340) | 2.18 (-0.4, n=319) |
| Makarska | 3.03 (-3.0, n=2495) | 1.30 (-0.1, n=1266) | 4.65 (-4.7, n=2648) | 2.09 (-2.0, n=2544) |
| Hvar | 1.08 (-0.0, n=2494) | 1.06 (-0.0, n=1265) | 1.22 (-0.5, n=2646) | 1.27 (-0.8, n=2543) |
| Komiža | 2.05 (+1.5, n=1166) | 1.38 (-0.0, n=588) | 1.95 (+0.8, n=1238) | 1.16 (-0.0, n=1184) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4711) | caught 61%, false 42%, 0.11 mm (n=2326) | caught 90%, false 64%, 0.13 mm (n=4992) | caught 52%, false 55%, 0.10 mm (n=4945) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1738) | caught 63%, false 33%, 0.15 mm (n=858) | caught 91%, false 62%, 0.20 mm (n=1770) | caught 59%, false 48%, 0.16 mm (n=1764) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1554) | caught 61%, false 50%, 0.13 mm (n=768) | caught 93%, false 61%, 0.14 mm (n=1596) | caught 51%, false 56%, 0.11 mm (n=1575) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1419) | caught 33%, false 70%, 0.05 mm (n=700) | caught 72%, false 82%, 0.05 mm (n=1626) | caught 12%, false 92%, 0.03 mm (n=1606) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12115) | caught 44%, false 35%, 0.22 mm (n=5970) | caught 78%, false 52%, 0.24 mm (n=12865) | caught 45%, false 41%, 0.24 mm (n=12720) |
| 0-24 h | caught 38%, false 29%, 0.40 mm (n=4515) | caught 48%, false 26%, 0.35 mm (n=2230) | caught 81%, false 43%, 0.36 mm (n=4600) | caught 50%, false 31%, 0.37 mm (n=4580) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4040) | caught 45%, false 40%, 0.20 mm (n=1990) | caught 81%, false 53%, 0.27 mm (n=4160) | caught 45%, false 46%, 0.26 mm (n=4100) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3560) | caught 12%, false 82%, 0.08 mm (n=1750) | caught 52%, false 79%, 0.09 mm (n=4105) | caught 16%, false 79%, 0.06 mm (n=4040) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.9, n=2338) | 1.84 (-1.1, n=1266) | 1.83 (-1.3, n=2648) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
