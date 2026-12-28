# Forecast check

Updated 2026-12-28T09:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.05 (-0.1, n=7688) | 1.15 (+0.1, n=3905) | 2.50 (-2.0, n=8181) | 1.64 (-1.2, n=7796) |
| 0-24 h | 1.95 (-0.2, n=2906) | 1.07 (-0.0, n=1473) | 2.28 (-1.8, n=2955) | 1.35 (-1.0, n=2862) |
| 25-48 h | 2.08 (-0.2, n=2563) | 1.13 (+0.1, n=1302) | 2.54 (-2.1, n=2649) | 1.46 (-1.0, n=2519) |
| 49-72 h | 2.16 (+0.0, n=2219) | 1.28 (+0.3, n=1130) | 2.72 (-2.2, n=2577) | 2.17 (-1.7, n=2415) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.16 (+2.1, n=2148) | 0.96 (+0.6, n=1092) | 1.66 (-1.6, n=2284) | 1.65 (-1.4, n=2181) |
| Sinj | 2.14 (-1.1, n=270) | 1.81 (-0.6, n=138) | 3.54 (-3.5, n=290) | 1.96 (-0.7, n=270) |
| Makarska | 2.97 (-3.0, n=2148) | 1.30 (-0.2, n=1092) | 4.87 (-4.9, n=2284) | 2.14 (-2.0, n=2181) |
| Hvar | 1.06 (-0.1, n=2147) | 1.04 (-0.1, n=1091) | 1.15 (-0.6, n=2282) | 1.31 (-0.8, n=2180) |
| Komiža | 1.99 (+1.5, n=975) | 1.32 (-0.0, n=492) | 1.82 (+0.8, n=1041) | 1.15 (-0.0, n=984) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4017) | caught 61%, false 42%, 0.13 mm (n=1978) | caught 90%, false 64%, 0.15 mm (n=4264) | caught 52%, false 55%, 0.12 mm (n=4219) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1508) | caught 63%, false 33%, 0.17 mm (n=742) | caught 91%, false 62%, 0.23 mm (n=1534) | caught 59%, false 48%, 0.18 mm (n=1532) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1322) | caught 61%, false 50%, 0.16 mm (n=652) | caught 93%, false 61%, 0.16 mm (n=1364) | caught 51%, false 56%, 0.13 mm (n=1343) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1187) | caught 33%, false 70%, 0.06 mm (n=584) | caught 72%, false 82%, 0.06 mm (n=1366) | caught 12%, false 92%, 0.04 mm (n=1344) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.28 mm (n=10380) | caught 44%, false 35%, 0.26 mm (n=5100) | caught 78%, false 52%, 0.28 mm (n=11045) | caught 45%, false 41%, 0.28 mm (n=10905) |
| 0-24 h | caught 38%, false 29%, 0.45 mm (n=3940) | caught 48%, false 26%, 0.41 mm (n=1940) | caught 81%, false 43%, 0.41 mm (n=4010) | caught 50%, false 31%, 0.42 mm (n=4000) |
| 25-48 h | caught 17%, false 57%, 0.27 mm (n=3460) | caught 45%, false 40%, 0.24 mm (n=1700) | caught 81%, false 53%, 0.31 mm (n=3580) | caught 45%, false 46%, 0.30 mm (n=3520) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2980) | caught 12%, false 82%, 0.10 mm (n=1460) | caught 52%, false 79%, 0.11 mm (n=3455) | caught 16%, false 79%, 0.08 mm (n=3385) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-1.0, n=2020) | 1.92 (-1.1, n=1092) | 1.95 (-1.4, n=2284) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
