# Forecast check

Updated 2026-12-28T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.06 (-0.1, n=7532) | 1.15 (+0.1, n=3827) | 2.49 (-2.0, n=8038) | 1.63 (-1.2, n=7635) |
| 0-24 h | 1.95 (-0.2, n=2854) | 1.06 (-0.0, n=1447) | 2.27 (-1.8, n=2924) | 1.34 (-1.0, n=2810) |
| 25-48 h | 2.09 (-0.2, n=2511) | 1.12 (+0.1, n=1276) | 2.53 (-2.1, n=2597) | 1.46 (-1.0, n=2467) |
| 49-72 h | 2.17 (+0.0, n=2167) | 1.28 (+0.3, n=1104) | 2.71 (-2.2, n=2517) | 2.17 (-1.7, n=2358) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.1, n=2112) | 0.96 (+0.7, n=1074) | 1.64 (-1.6, n=2251) | 1.62 (-1.3, n=2144) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.54 (-3.5, n=279) | 2.01 (-0.7, n=257) |
| Makarska | 3.00 (-3.0, n=2112) | 1.29 (-0.2, n=1074) | 4.88 (-4.9, n=2251) | 2.16 (-2.0, n=2144) |
| Hvar | 1.05 (-0.1, n=2111) | 1.03 (-0.1, n=1073) | 1.14 (-0.6, n=2249) | 1.30 (-0.8, n=2143) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1008) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3945) | caught 61%, false 42%, 0.14 mm (n=1942) | caught 90%, false 64%, 0.16 mm (n=4198) | caught 52%, false 55%, 0.12 mm (n=4145) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1484) | caught 63%, false 33%, 0.18 mm (n=730) | caught 91%, false 62%, 0.23 mm (n=1520) | caught 59%, false 48%, 0.19 mm (n=1508) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1298) | caught 61%, false 50%, 0.16 mm (n=640) | caught 93%, false 61%, 0.16 mm (n=1340) | caught 51%, false 56%, 0.14 mm (n=1319) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1163) | caught 33%, false 70%, 0.06 mm (n=572) | caught 72%, false 82%, 0.06 mm (n=1338) | caught 12%, false 92%, 0.04 mm (n=1318) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.29 mm (n=10200) | caught 44%, false 35%, 0.27 mm (n=5010) | caught 78%, false 52%, 0.29 mm (n=10880) | caught 45%, false 41%, 0.28 mm (n=10720) |
| 0-24 h | caught 38%, false 29%, 0.46 mm (n=3880) | caught 48%, false 26%, 0.41 mm (n=1910) | caught 81%, false 43%, 0.41 mm (n=3975) | caught 50%, false 31%, 0.43 mm (n=3940) |
| 25-48 h | caught 17%, false 57%, 0.28 mm (n=3400) | caught 45%, false 40%, 0.24 mm (n=1670) | caught 81%, false 53%, 0.32 mm (n=3520) | caught 45%, false 46%, 0.30 mm (n=3460) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2920) | caught 12%, false 82%, 0.10 mm (n=1430) | caught 52%, false 79%, 0.11 mm (n=3385) | caught 16%, false 79%, 0.08 mm (n=3320) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.04 (-0.9, n=1987) | 1.89 (-1.0, n=1074) | 1.93 (-1.4, n=2251) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
