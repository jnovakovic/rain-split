# Forecast check

Updated 2026-12-29T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=8528) | 1.15 (+0.1, n=4325) | 2.50 (-2.0, n=9081) | 1.63 (-1.2, n=8670) |
| 0-24 h | 1.99 (-0.1, n=3186) | 1.07 (-0.0, n=1613) | 2.29 (-1.8, n=3259) | 1.33 (-1.0, n=3142) |
| 25-48 h | 2.11 (-0.2, n=2843) | 1.13 (+0.1, n=1442) | 2.53 (-2.0, n=2929) | 1.46 (-1.0, n=2799) |
| 49-72 h | 2.20 (+0.1, n=2499) | 1.27 (+0.3, n=1270) | 2.71 (-2.2, n=2893) | 2.14 (-1.6, n=2729) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.20 (+2.2, n=2388) | 0.92 (+0.6, n=1212) | 1.73 (-1.7, n=2540) | 1.65 (-1.4, n=2431) |
| Sinj | 2.14 (-1.0, n=294) | 1.88 (-0.5, n=150) | 3.42 (-3.3, n=317) | 1.99 (-0.6, n=294) |
| Makarska | 3.02 (-3.0, n=2388) | 1.28 (-0.1, n=1212) | 4.74 (-4.7, n=2540) | 2.09 (-2.0, n=2431) |
| Hvar | 1.08 (-0.0, n=2387) | 1.06 (-0.0, n=1211) | 1.19 (-0.6, n=2538) | 1.29 (-0.8, n=2430) |
| Komiža | 2.03 (+1.5, n=1071) | 1.35 (+0.0, n=540) | 1.90 (+0.8, n=1146) | 1.18 (+0.0, n=1084) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4497) | caught 61%, false 42%, 0.12 mm (n=2218) | caught 90%, false 64%, 0.14 mm (n=4776) | caught 52%, false 55%, 0.11 mm (n=4719) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1668) | caught 63%, false 33%, 0.16 mm (n=822) | caught 91%, false 62%, 0.21 mm (n=1706) | caught 59%, false 48%, 0.17 mm (n=1692) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1482) | caught 61%, false 50%, 0.14 mm (n=732) | caught 93%, false 61%, 0.14 mm (n=1524) | caught 51%, false 56%, 0.12 mm (n=1503) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1347) | caught 33%, false 70%, 0.05 mm (n=664) | caught 72%, false 82%, 0.06 mm (n=1546) | caught 12%, false 92%, 0.03 mm (n=1524) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11580) | caught 44%, false 35%, 0.23 mm (n=5700) | caught 78%, false 52%, 0.25 mm (n=12325) | caught 45%, false 41%, 0.25 mm (n=12155) |
| 0-24 h | caught 38%, false 29%, 0.41 mm (n=4340) | caught 48%, false 26%, 0.37 mm (n=2140) | caught 81%, false 43%, 0.37 mm (n=4440) | caught 50%, false 31%, 0.38 mm (n=4400) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=3860) | caught 45%, false 40%, 0.21 mm (n=1900) | caught 81%, false 53%, 0.28 mm (n=3980) | caught 45%, false 46%, 0.27 mm (n=3920) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3380) | caught 12%, false 82%, 0.09 mm (n=1660) | caught 52%, false 79%, 0.09 mm (n=3905) | caught 16%, false 79%, 0.07 mm (n=3835) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-1.0, n=2240) | 1.87 (-1.1, n=1212) | 1.87 (-1.3, n=2540) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
