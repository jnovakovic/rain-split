# Forecast check

Updated 2026-12-29T16:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=9044) | 1.17 (+0.1, n=4583) | 2.48 (-1.9, n=9621) | 1.61 (-1.2, n=9206) |
| 0-24 h | 2.01 (-0.1, n=3358) | 1.09 (+0.0, n=1699) | 2.28 (-1.7, n=3432) | 1.32 (-1.0, n=3314) |
| 25-48 h | 2.12 (-0.1, n=3015) | 1.15 (+0.1, n=1528) | 2.50 (-1.9, n=3101) | 1.44 (-1.0, n=2971) |
| 49-72 h | 2.21 (+0.1, n=2671) | 1.29 (+0.3, n=1356) | 2.67 (-2.1, n=3088) | 2.10 (-1.6, n=2921) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=2520) | 0.94 (+0.6, n=1278) | 1.71 (-1.7, n=2679) | 1.62 (-1.4, n=2568) |
| Sinj | 2.33 (-0.8, n=318) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=341) | 2.18 (-0.4, n=319) |
| Makarska | 3.02 (-3.0, n=2520) | 1.29 (-0.1, n=1278) | 4.64 (-4.6, n=2679) | 2.08 (-2.0, n=2568) |
| Hvar | 1.08 (-0.0, n=2519) | 1.06 (-0.0, n=1277) | 1.21 (-0.5, n=2677) | 1.26 (-0.8, n=2567) |
| Komiža | 2.05 (+1.5, n=1167) | 1.38 (-0.0, n=588) | 1.95 (+0.8, n=1245) | 1.16 (-0.0, n=1184) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4761) | caught 61%, false 42%, 0.11 mm (n=2350) | caught 90%, false 64%, 0.13 mm (n=5054) | caught 52%, false 55%, 0.10 mm (n=4993) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1756) | caught 63%, false 33%, 0.15 mm (n=866) | caught 91%, false 62%, 0.20 mm (n=1796) | caught 59%, false 48%, 0.16 mm (n=1780) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1570) | caught 61%, false 50%, 0.13 mm (n=776) | caught 93%, false 61%, 0.13 mm (n=1612) | caught 51%, false 56%, 0.11 mm (n=1591) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1435) | caught 33%, false 70%, 0.05 mm (n=708) | caught 72%, false 82%, 0.05 mm (n=1646) | caught 12%, false 92%, 0.03 mm (n=1622) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12240) | caught 44%, false 35%, 0.22 mm (n=6030) | caught 78%, false 52%, 0.24 mm (n=13020) | caught 45%, false 41%, 0.23 mm (n=12840) |
| 0-24 h | caught 38%, false 29%, 0.39 mm (n=4560) | caught 48%, false 26%, 0.35 mm (n=2250) | caught 81%, false 43%, 0.35 mm (n=4665) | caught 50%, false 31%, 0.37 mm (n=4620) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4080) | caught 45%, false 40%, 0.20 mm (n=2010) | caught 81%, false 53%, 0.27 mm (n=4200) | caught 45%, false 46%, 0.25 mm (n=4140) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3600) | caught 12%, false 82%, 0.08 mm (n=1770) | caught 52%, false 79%, 0.09 mm (n=4155) | caught 16%, false 79%, 0.06 mm (n=4080) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.9, n=2361) | 1.83 (-1.1, n=1278) | 1.82 (-1.3, n=2679) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
