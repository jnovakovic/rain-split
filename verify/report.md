# Forecast check

Updated 2026-12-30T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.20 (-0.1, n=10091) | 1.21 (+0.2, n=5117) | 2.43 (-1.8, n=10730) | 1.62 (-1.2, n=10319) |
| 0-24 h | 2.11 (-0.1, n=3714) | 1.14 (+0.1, n=1877) | 2.28 (-1.7, n=3785) | 1.33 (-0.9, n=3670) |
| 25-48 h | 2.22 (-0.1, n=3371) | 1.19 (+0.2, n=1706) | 2.44 (-1.8, n=3457) | 1.47 (-1.0, n=3327) |
| 49-72 h | 2.31 (+0.1, n=3006) | 1.31 (+0.4, n=1534) | 2.57 (-1.9, n=3488) | 2.09 (-1.6, n=3322) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.35 (+2.3, n=2814) | 0.96 (+0.6, n=1428) | 1.66 (-1.6, n=2990) | 1.57 (-1.3, n=2881) |
| Sinj | 2.48 (-0.4, n=353) | 2.41 (+0.2, n=180) | 3.42 (-2.4, n=379) | 2.44 (+0.1, n=356) |
| Makarska | 3.15 (-3.1, n=2814) | 1.38 (+0.1, n=1428) | 4.46 (-4.5, n=2990) | 2.08 (-2.0, n=2881) |
| Hvar | 1.18 (-0.1, n=2813) | 1.07 (+0.1, n=1427) | 1.27 (-0.5, n=2988) | 1.33 (-0.9, n=2880) |
| Komiža | 1.98 (+1.5, n=1297) | 1.33 (-0.0, n=654) | 1.91 (+0.8, n=1383) | 1.13 (-0.1, n=1321) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5361) | caught 61%, false 42%, 0.10 mm (n=2650) | caught 90%, false 64%, 0.12 mm (n=5676) | caught 52%, false 55%, 0.09 mm (n=5619) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1956) | caught 63%, false 33%, 0.13 mm (n=966) | caught 91%, false 62%, 0.18 mm (n=1994) | caught 59%, false 48%, 0.14 mm (n=1980) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1770) | caught 61%, false 50%, 0.12 mm (n=876) | caught 93%, false 61%, 0.12 mm (n=1812) | caught 51%, false 56%, 0.10 mm (n=1791) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1635) | caught 33%, false 70%, 0.04 mm (n=808) | caught 72%, false 82%, 0.05 mm (n=1870) | caught 12%, false 92%, 0.03 mm (n=1848) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=13740) | caught 44%, false 35%, 0.20 mm (n=6780) | caught 78%, false 52%, 0.22 mm (n=14575) | caught 45%, false 41%, 0.21 mm (n=14405) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5060) | caught 48%, false 26%, 0.32 mm (n=2500) | caught 81%, false 43%, 0.32 mm (n=5160) | caught 50%, false 31%, 0.33 mm (n=5120) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4580) | caught 45%, false 40%, 0.18 mm (n=2260) | caught 81%, false 53%, 0.24 mm (n=4700) | caught 45%, false 46%, 0.23 mm (n=4640) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4100) | caught 12%, false 82%, 0.07 mm (n=2020) | caught 52%, false 79%, 0.08 mm (n=4715) | caught 16%, false 79%, 0.06 mm (n=4645) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.8, n=2636) | 1.76 (-0.9, n=1428) | 1.76 (-1.2, n=2990) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
