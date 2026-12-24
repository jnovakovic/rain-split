# Forecast check

Updated 2026-12-24T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.90 (-0.3, n=4148) | 1.10 (+0.2, n=2135) | 2.11 (-1.6, n=4516) | 1.49 (-1.1, n=4110) |
| 0-24 h | 1.70 (-0.2, n=1726) | 0.99 (+0.0, n=883) | 1.89 (-1.5, n=1799) | 1.22 (-1.0, n=1682) |
| 25-48 h | 1.97 (-0.5, n=1383) | 1.03 (+0.2, n=712) | 2.14 (-1.7, n=1469) | 1.43 (-1.1, n=1339) |
| 49-72 h | 2.13 (-0.2, n=1039) | 1.35 (+0.6, n=540) | 2.39 (-1.8, n=1248) | 1.98 (-1.4, n=1089) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=1152) | 1.11 (+1.1, n=594) | 1.01 (-0.9, n=1254) | 1.29 (-0.9, n=1143) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.82 (-2.8, n=164) | 1.83 (-0.7, n=146) |
| Makarska | 2.86 (-2.8, n=1152) | 1.12 (-0.1, n=594) | 4.28 (-4.3, n=1254) | 1.96 (-1.9, n=1143) |
| Hvar | 0.96 (-0.5, n=1151) | 0.87 (-0.2, n=593) | 1.06 (-0.8, n=1252) | 1.31 (-1.1, n=1142) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=592) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.23 mm (n=2025) | caught 61%, false 42%, 0.27 mm (n=982) | caught 90%, false 64%, 0.30 mm (n=2204) | caught 52%, false 55%, 0.24 mm (n=2143) |
| 0-24 h | caught 36%, false 44%, 0.35 mm (n=844) | caught 63%, false 33%, 0.31 mm (n=410) | caught 91%, false 62%, 0.40 mm (n=884) | caught 59%, false 48%, 0.32 mm (n=868) |
| 25-48 h | caught 10%, false 73%, 0.21 mm (n=658) | caught 61%, false 50%, 0.32 mm (n=320) | caught 93%, false 61%, 0.31 mm (n=700) | caught 51%, false 56%, 0.26 mm (n=679) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=523) | caught 33%, false 70%, 0.13 mm (n=252) | caught 72%, false 82%, 0.14 mm (n=620) | caught 12%, false 92%, 0.09 mm (n=596) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.54 mm (n=5400) | caught 45%, false 35%, 0.51 mm (n=2610) | caught 80%, false 52%, 0.53 mm (n=5895) | caught 46%, false 40%, 0.52 mm (n=5715) |
| 0-24 h | caught 39%, false 29%, 0.78 mm (n=2280) | caught 48%, false 26%, 0.71 mm (n=1110) | caught 83%, false 43%, 0.68 mm (n=2385) | caught 51%, false 30%, 0.72 mm (n=2340) |
| 25-48 h | caught 17%, false 57%, 0.52 mm (n=1800) | caught 46%, false 40%, 0.46 mm (n=870) | caught 83%, false 53%, 0.58 mm (n=1920) | caught 46%, false 45%, 0.56 mm (n=1860) |
| 49-72 h | caught 6%, false 80%, 0.15 mm (n=1320) | caught 14%, false 82%, 0.23 mm (n=630) | caught 56%, false 78%, 0.23 mm (n=1590) | caught 17%, false 78%, 0.17 mm (n=1515) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.3, n=1107) | 1.76 (-0.5, n=594) | 1.80 (-1.1, n=1254) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
