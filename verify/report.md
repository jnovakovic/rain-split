# Forecast check

Updated 2026-12-28T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.1, n=7385) | 1.14 (+0.1, n=3755) | 2.47 (-2.0, n=7876) | 1.62 (-1.2, n=7485) |
| 0-24 h | 1.96 (-0.2, n=2803) | 1.06 (-0.0, n=1423) | 2.25 (-1.8, n=2864) | 1.33 (-1.0, n=2762) |
| 25-48 h | 2.11 (-0.2, n=2463) | 1.12 (+0.1, n=1252) | 2.50 (-2.0, n=2549) | 1.45 (-1.0, n=2419) |
| 49-72 h | 2.20 (+0.0, n=2119) | 1.28 (+0.3, n=1080) | 2.70 (-2.2, n=2463) | 2.14 (-1.6, n=2304) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=2063) | 0.96 (+0.7, n=1050) | 1.60 (-1.6, n=2198) | 1.57 (-1.3, n=2094) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.53 (-3.5, n=278) | 2.01 (-0.7, n=257) |
| Makarska | 3.05 (-3.0, n=2063) | 1.28 (-0.2, n=1050) | 4.87 (-4.9, n=2198) | 2.17 (-2.1, n=2094) |
| Hvar | 1.06 (-0.1, n=2062) | 1.02 (-0.1, n=1049) | 1.11 (-0.6, n=2196) | 1.28 (-0.8, n=2093) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1006) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3847) | caught 61%, false 42%, 0.14 mm (n=1894) | caught 90%, false 64%, 0.16 mm (n=4092) | caught 52%, false 55%, 0.13 mm (n=4045) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1450) | caught 63%, false 33%, 0.18 mm (n=714) | caught 91%, false 62%, 0.24 mm (n=1482) | caught 59%, false 48%, 0.19 mm (n=1476) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1266) | caught 61%, false 50%, 0.17 mm (n=624) | caught 93%, false 61%, 0.17 mm (n=1308) | caught 51%, false 56%, 0.14 mm (n=1287) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1131) | caught 33%, false 70%, 0.06 mm (n=556) | caught 72%, false 82%, 0.07 mm (n=1302) | caught 12%, false 92%, 0.04 mm (n=1282) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.29 mm (n=9955) | caught 44%, false 35%, 0.27 mm (n=4890) | caught 78%, false 52%, 0.30 mm (n=10615) | caught 45%, false 41%, 0.29 mm (n=10470) |
| 0-24 h | caught 38%, false 29%, 0.47 mm (n=3795) | caught 48%, false 26%, 0.42 mm (n=1870) | caught 81%, false 43%, 0.42 mm (n=3880) | caught 50%, false 31%, 0.44 mm (n=3860) |
| 25-48 h | caught 17%, false 57%, 0.28 mm (n=3320) | caught 45%, false 40%, 0.25 mm (n=1630) | caught 81%, false 53%, 0.33 mm (n=3440) | caught 45%, false 46%, 0.31 mm (n=3380) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2840) | caught 12%, false 82%, 0.10 mm (n=1390) | caught 52%, false 79%, 0.11 mm (n=3295) | caught 16%, false 79%, 0.08 mm (n=3230) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.9, n=1942) | 1.85 (-1.0, n=1050) | 1.91 (-1.3, n=2198) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
