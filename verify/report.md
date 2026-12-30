# Forecast check

Updated 2026-12-30T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.19 (-0.0, n=9503) | 1.21 (+0.2, n=4823) | 2.47 (-1.8, n=10124) | 1.62 (-1.2, n=9705) |
| 0-24 h | 2.09 (-0.1, n=3518) | 1.13 (+0.1, n=1779) | 2.30 (-1.7, n=3594) | 1.33 (-1.0, n=3474) |
| 25-48 h | 2.20 (-0.1, n=3175) | 1.19 (+0.2, n=1608) | 2.49 (-1.9, n=3261) | 1.46 (-1.0, n=3131) |
| 49-72 h | 2.29 (+0.1, n=2810) | 1.32 (+0.3, n=1436) | 2.65 (-2.0, n=3269) | 2.10 (-1.6, n=3100) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.32 (+2.3, n=2658) | 0.93 (+0.6, n=1350) | 1.69 (-1.6, n=2829) | 1.61 (-1.4, n=2718) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=355) | 2.25 (-0.2, n=331) |
| Makarska | 3.12 (-3.1, n=2658) | 1.37 (+0.0, n=1350) | 4.55 (-4.5, n=2829) | 2.08 (-2.0, n=2718) |
| Hvar | 1.14 (+0.0, n=2657) | 1.11 (+0.1, n=1349) | 1.27 (-0.4, n=2827) | 1.29 (-0.8, n=2717) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1284) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5049) | caught 61%, false 42%, 0.11 mm (n=2494) | caught 90%, false 64%, 0.12 mm (n=5354) | caught 52%, false 55%, 0.10 mm (n=5293) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1852) | caught 63%, false 33%, 0.14 mm (n=914) | caught 91%, false 62%, 0.19 mm (n=1892) | caught 59%, false 48%, 0.15 mm (n=1876) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1666) | caught 61%, false 50%, 0.13 mm (n=824) | caught 93%, false 61%, 0.13 mm (n=1708) | caught 51%, false 56%, 0.11 mm (n=1687) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1531) | caught 33%, false 70%, 0.04 mm (n=756) | caught 72%, false 82%, 0.05 mm (n=1754) | caught 12%, false 92%, 0.03 mm (n=1730) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12960) | caught 44%, false 35%, 0.21 mm (n=6390) | caught 78%, false 52%, 0.23 mm (n=13770) | caught 45%, false 41%, 0.22 mm (n=13590) |
| 0-24 h | caught 38%, false 29%, 0.37 mm (n=4800) | caught 48%, false 26%, 0.33 mm (n=2370) | caught 81%, false 43%, 0.33 mm (n=4905) | caught 50%, false 31%, 0.35 mm (n=4860) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4320) | caught 45%, false 40%, 0.19 mm (n=2130) | caught 81%, false 53%, 0.25 mm (n=4440) | caught 45%, false 46%, 0.24 mm (n=4380) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3840) | caught 12%, false 82%, 0.08 mm (n=1890) | caught 52%, false 79%, 0.08 mm (n=4425) | caught 16%, false 79%, 0.06 mm (n=4350) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.9, n=2493) | 1.78 (-1.0, n=1350) | 1.78 (-1.2, n=2829) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
