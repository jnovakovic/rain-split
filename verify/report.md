# Forecast check

Updated 2026-12-26T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.4, n=5528) | 1.07 (+0.0, n=2825) | 2.32 (-1.9, n=5941) | 1.65 (-1.3, n=5552) |
| 0-24 h | 1.81 (-0.3, n=2186) | 0.98 (-0.1, n=1113) | 2.09 (-1.7, n=2251) | 1.35 (-1.1, n=2142) |
| 25-48 h | 2.05 (-0.5, n=1843) | 1.04 (-0.0, n=942) | 2.36 (-1.9, n=1929) | 1.54 (-1.2, n=1799) |
| 49-72 h | 2.15 (-0.2, n=1499) | 1.25 (+0.3, n=770) | 2.56 (-2.1, n=1761) | 2.17 (-1.7, n=1611) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1548) | 1.01 (+0.8, n=792) | 1.37 (-1.3, n=1662) | 1.58 (-1.3, n=1557) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.17 (-3.2, n=214) | 1.72 (-0.9, n=196) |
| Makarska | 3.16 (-3.1, n=1548) | 1.14 (-0.4, n=792) | 4.72 (-4.7, n=1662) | 2.25 (-2.2, n=1557) |
| Hvar | 1.00 (-0.3, n=1547) | 0.91 (-0.2, n=791) | 1.01 (-0.7, n=1660) | 1.35 (-1.0, n=1556) |
| Komiža | 1.82 (+1.2, n=687) | 1.32 (-0.0, n=348) | 1.71 (+0.9, n=743) | 1.12 (-0.2, n=686) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2817) | caught 61%, false 42%, 0.19 mm (n=1378) | caught 90%, false 64%, 0.22 mm (n=3020) | caught 52%, false 55%, 0.17 mm (n=2971) |
| 0-24 h | caught 36%, false 44%, 0.27 mm (n=1108) | caught 63%, false 33%, 0.24 mm (n=542) | caught 91%, false 62%, 0.31 mm (n=1142) | caught 59%, false 48%, 0.25 mm (n=1132) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=922) | caught 61%, false 50%, 0.23 mm (n=452) | caught 93%, false 61%, 0.23 mm (n=964) | caught 51%, false 56%, 0.19 mm (n=943) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=787) | caught 33%, false 70%, 0.08 mm (n=384) | caught 72%, false 82%, 0.09 mm (n=914) | caught 12%, false 92%, 0.06 mm (n=896) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.40 mm (n=7380) | caught 45%, false 35%, 0.37 mm (n=3600) | caught 79%, false 52%, 0.39 mm (n=7935) | caught 46%, false 41%, 0.38 mm (n=7785) |
| 0-24 h | caught 39%, false 29%, 0.61 mm (n=2940) | caught 48%, false 26%, 0.55 mm (n=1440) | caught 82%, false 43%, 0.54 mm (n=3030) | caught 51%, false 31%, 0.56 mm (n=3000) |
| 25-48 h | caught 17%, false 57%, 0.38 mm (n=2460) | caught 46%, false 40%, 0.33 mm (n=1200) | caught 83%, false 53%, 0.44 mm (n=2580) | caught 46%, false 46%, 0.42 mm (n=2520) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=1980) | caught 14%, false 82%, 0.15 mm (n=960) | caught 56%, false 79%, 0.16 mm (n=2325) | caught 17%, false 79%, 0.11 mm (n=2265) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.7, n=1470) | 1.90 (-0.8, n=792) | 1.94 (-1.3, n=1662) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
