# Forecast check

Updated 2026-12-25T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=5216) | 1.06 (+0.1, n=2669) | 2.25 (-1.8, n=5625) | 1.57 (-1.2, n=5223) |
| 0-24 h | 1.77 (-0.3, n=2082) | 0.97 (-0.1, n=1061) | 2.04 (-1.6, n=2152) | 1.30 (-1.0, n=2038) |
| 25-48 h | 2.01 (-0.5, n=1739) | 1.02 (+0.1, n=890) | 2.30 (-1.9, n=1825) | 1.48 (-1.2, n=1695) |
| 49-72 h | 2.13 (-0.2, n=1395) | 1.24 (+0.4, n=718) | 2.49 (-1.9, n=1648) | 2.06 (-1.5, n=1490) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1452) | 1.02 (+0.9, n=744) | 1.28 (-1.2, n=1565) | 1.43 (-1.1, n=1456) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=202) | 1.80 (-0.9, n=183) |
| Makarska | 3.07 (-3.1, n=1452) | 1.11 (-0.3, n=744) | 4.61 (-4.6, n=1565) | 2.18 (-2.2, n=1456) |
| Hvar | 0.96 (-0.3, n=1451) | 0.89 (-0.2, n=743) | 1.01 (-0.7, n=1563) | 1.28 (-0.9, n=1455) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=730) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2625) | caught 61%, false 42%, 0.21 mm (n=1282) | caught 90%, false 64%, 0.23 mm (n=2826) | caught 52%, false 55%, 0.19 mm (n=2769) |
| 0-24 h | caught 36%, false 44%, 0.28 mm (n=1044) | caught 63%, false 33%, 0.25 mm (n=510) | caught 91%, false 62%, 0.32 mm (n=1082) | caught 59%, false 48%, 0.26 mm (n=1068) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=858) | caught 61%, false 50%, 0.25 mm (n=420) | caught 93%, false 61%, 0.24 mm (n=900) | caught 51%, false 56%, 0.20 mm (n=879) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=723) | caught 33%, false 70%, 0.09 mm (n=352) | caught 72%, false 82%, 0.10 mm (n=844) | caught 12%, false 92%, 0.06 mm (n=822) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.43 mm (n=6900) | caught 45%, false 35%, 0.40 mm (n=3360) | caught 79%, false 52%, 0.42 mm (n=7450) | caught 46%, false 41%, 0.41 mm (n=7280) |
| 0-24 h | caught 39%, false 29%, 0.64 mm (n=2780) | caught 48%, false 26%, 0.58 mm (n=1360) | caught 82%, false 43%, 0.57 mm (n=2880) | caught 51%, false 31%, 0.60 mm (n=2840) |
| 25-48 h | caught 17%, false 57%, 0.41 mm (n=2300) | caught 46%, false 40%, 0.36 mm (n=1120) | caught 83%, false 53%, 0.47 mm (n=2420) | caught 46%, false 46%, 0.44 mm (n=2360) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1820) | caught 14%, false 82%, 0.17 mm (n=880) | caught 56%, false 79%, 0.17 mm (n=2150) | caught 17%, false 79%, 0.12 mm (n=2080) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.6, n=1382) | 1.82 (-0.8, n=744) | 1.85 (-1.1, n=1565) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
