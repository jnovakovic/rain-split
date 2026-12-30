# Forecast check

Updated 2026-12-30T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.17 (-0.0, n=9428) | 1.20 (+0.2, n=4787) | 2.47 (-1.8, n=10028) | 1.61 (-1.2, n=9633) |
| 0-24 h | 2.08 (-0.1, n=3491) | 1.13 (+0.1, n=1767) | 2.29 (-1.7, n=3552) | 1.32 (-0.9, n=3450) |
| 25-48 h | 2.18 (-0.1, n=3151) | 1.19 (+0.2, n=1596) | 2.48 (-1.9, n=3237) | 1.44 (-1.0, n=3107) |
| 49-72 h | 2.27 (+0.1, n=2786) | 1.32 (+0.3, n=1424) | 2.65 (-2.0, n=3239) | 2.09 (-1.6, n=3076) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.30 (+2.3, n=2633) | 0.93 (+0.6, n=1338) | 1.69 (-1.6, n=2798) | 1.61 (-1.4, n=2694) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=354) | 2.25 (-0.2, n=331) |
| Makarska | 3.09 (-3.1, n=2633) | 1.35 (+0.0, n=1338) | 4.56 (-4.6, n=2798) | 2.08 (-2.0, n=2694) |
| Hvar | 1.13 (+0.0, n=2632) | 1.11 (+0.1, n=1337) | 1.26 (-0.4, n=2796) | 1.26 (-0.8, n=2693) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1282) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4999) | caught 61%, false 42%, 0.11 mm (n=2470) | caught 90%, false 64%, 0.12 mm (n=5292) | caught 52%, false 55%, 0.10 mm (n=5245) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1834) | caught 63%, false 33%, 0.14 mm (n=906) | caught 91%, false 62%, 0.19 mm (n=1866) | caught 59%, false 48%, 0.15 mm (n=1860) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1650) | caught 61%, false 50%, 0.13 mm (n=816) | caught 93%, false 61%, 0.13 mm (n=1692) | caught 51%, false 56%, 0.11 mm (n=1671) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1515) | caught 33%, false 70%, 0.04 mm (n=748) | caught 72%, false 82%, 0.05 mm (n=1734) | caught 12%, false 92%, 0.03 mm (n=1714) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12835) | caught 44%, false 35%, 0.21 mm (n=6330) | caught 78%, false 52%, 0.23 mm (n=13615) | caught 45%, false 41%, 0.22 mm (n=13470) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4755) | caught 48%, false 26%, 0.34 mm (n=2350) | caught 81%, false 43%, 0.34 mm (n=4840) | caught 50%, false 31%, 0.35 mm (n=4820) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4280) | caught 45%, false 40%, 0.19 mm (n=2110) | caught 81%, false 53%, 0.26 mm (n=4400) | caught 45%, false 46%, 0.24 mm (n=4340) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3800) | caught 12%, false 82%, 0.08 mm (n=1870) | caught 52%, false 79%, 0.08 mm (n=4375) | caught 16%, false 79%, 0.06 mm (n=4310) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2470) | 1.79 (-1.0, n=1338) | 1.79 (-1.2, n=2798) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
