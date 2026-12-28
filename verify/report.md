# Forecast check

Updated 2026-12-28T00:57Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.1, n=7352) | 1.14 (+0.1, n=3737) | 2.47 (-2.0, n=7843) | 1.61 (-1.2, n=7449) |
| 0-24 h | 1.96 (-0.2, n=2794) | 1.06 (-0.0, n=1417) | 2.25 (-1.8, n=2858) | 1.32 (-1.0, n=2750) |
| 25-48 h | 2.12 (-0.2, n=2451) | 1.12 (+0.1, n=1246) | 2.49 (-2.0, n=2537) | 1.45 (-1.0, n=2407) |
| 49-72 h | 2.21 (+0.0, n=2107) | 1.28 (+0.3, n=1074) | 2.69 (-2.2, n=2448) | 2.13 (-1.6, n=2292) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=2052) | 0.96 (+0.7, n=1044) | 1.60 (-1.6, n=2187) | 1.56 (-1.3, n=2082) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.53 (-3.5, n=278) | 2.01 (-0.7, n=257) |
| Makarska | 3.06 (-3.1, n=2052) | 1.28 (-0.3, n=1044) | 4.87 (-4.9, n=2187) | 2.17 (-2.1, n=2082) |
| Hvar | 1.06 (-0.1, n=2051) | 1.02 (-0.0, n=1043) | 1.11 (-0.6, n=2185) | 1.28 (-0.8, n=2081) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1006) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3825) | caught 61%, false 42%, 0.14 mm (n=1882) | caught 90%, false 64%, 0.16 mm (n=4070) | caught 52%, false 55%, 0.13 mm (n=4021) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1444) | caught 63%, false 33%, 0.18 mm (n=710) | caught 91%, false 62%, 0.24 mm (n=1478) | caught 59%, false 48%, 0.19 mm (n=1468) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1258) | caught 61%, false 50%, 0.17 mm (n=620) | caught 93%, false 61%, 0.17 mm (n=1300) | caught 51%, false 56%, 0.14 mm (n=1279) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1123) | caught 33%, false 70%, 0.06 mm (n=552) | caught 72%, false 82%, 0.07 mm (n=1292) | caught 12%, false 92%, 0.04 mm (n=1274) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.30 mm (n=9900) | caught 44%, false 35%, 0.27 mm (n=4860) | caught 78%, false 52%, 0.30 mm (n=10560) | caught 45%, false 41%, 0.29 mm (n=10410) |
| 0-24 h | caught 38%, false 29%, 0.47 mm (n=3780) | caught 48%, false 26%, 0.42 mm (n=1860) | caught 81%, false 43%, 0.42 mm (n=3870) | caught 50%, false 31%, 0.44 mm (n=3840) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3300) | caught 45%, false 40%, 0.25 mm (n=1620) | caught 81%, false 53%, 0.33 mm (n=3420) | caught 45%, false 46%, 0.31 mm (n=3360) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2820) | caught 12%, false 82%, 0.11 mm (n=1380) | caught 52%, false 79%, 0.11 mm (n=3270) | caught 16%, false 79%, 0.08 mm (n=3210) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.9, n=1932) | 1.85 (-1.0, n=1044) | 1.92 (-1.3, n=2187) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
