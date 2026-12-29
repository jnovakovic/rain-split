# Forecast check

Updated 2026-12-29T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=8624) | 1.16 (+0.1, n=4373) | 2.51 (-2.0, n=9169) | 1.63 (-1.2, n=8774) |
| 0-24 h | 2.01 (-0.1, n=3218) | 1.08 (-0.0, n=1629) | 2.29 (-1.7, n=3283) | 1.33 (-1.0, n=3174) |
| 25-48 h | 2.13 (-0.1, n=2875) | 1.14 (+0.1, n=1458) | 2.54 (-2.0, n=2961) | 1.46 (-1.0, n=2831) |
| 49-72 h | 2.23 (+0.1, n=2531) | 1.28 (+0.3, n=1286) | 2.72 (-2.2, n=2925) | 2.15 (-1.6, n=2769) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=2412) | 0.91 (+0.6, n=1224) | 1.75 (-1.7, n=2562) | 1.65 (-1.4, n=2457) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.1, n=328) | 2.18 (-0.3, n=307) |
| Makarska | 3.05 (-3.0, n=2412) | 1.29 (-0.1, n=1224) | 4.73 (-4.7, n=2562) | 2.09 (-2.0, n=2457) |
| Hvar | 1.08 (-0.0, n=2411) | 1.06 (-0.0, n=1223) | 1.20 (-0.6, n=2560) | 1.28 (-0.8, n=2456) |
| Komiža | 2.04 (+1.6, n=1083) | 1.34 (+0.0, n=546) | 1.91 (+0.8, n=1157) | 1.18 (+0.0, n=1097) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4545) | caught 61%, false 42%, 0.12 mm (n=2242) | caught 90%, false 64%, 0.14 mm (n=4820) | caught 52%, false 55%, 0.11 mm (n=4771) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1684) | caught 63%, false 33%, 0.15 mm (n=830) | caught 91%, false 62%, 0.20 mm (n=1718) | caught 59%, false 48%, 0.16 mm (n=1708) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1498) | caught 61%, false 50%, 0.14 mm (n=740) | caught 93%, false 61%, 0.14 mm (n=1540) | caught 51%, false 56%, 0.12 mm (n=1519) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1363) | caught 33%, false 70%, 0.05 mm (n=672) | caught 72%, false 82%, 0.05 mm (n=1562) | caught 12%, false 92%, 0.03 mm (n=1544) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11700) | caught 44%, false 35%, 0.23 mm (n=5760) | caught 78%, false 52%, 0.25 mm (n=12435) | caught 45%, false 41%, 0.24 mm (n=12285) |
| 0-24 h | caught 38%, false 29%, 0.41 mm (n=4380) | caught 48%, false 26%, 0.37 mm (n=2160) | caught 81%, false 43%, 0.37 mm (n=4470) | caught 50%, false 31%, 0.38 mm (n=4440) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=3900) | caught 45%, false 40%, 0.21 mm (n=1920) | caught 81%, false 53%, 0.28 mm (n=4020) | caught 45%, false 46%, 0.26 mm (n=3960) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3420) | caught 12%, false 82%, 0.09 mm (n=1680) | caught 52%, false 79%, 0.09 mm (n=3945) | caught 16%, false 79%, 0.07 mm (n=3885) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-1.0, n=2262) | 1.87 (-1.1, n=1224) | 1.86 (-1.3, n=2562) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
