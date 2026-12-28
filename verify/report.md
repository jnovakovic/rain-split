# Forecast check

Updated 2026-12-28T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.06 (-0.1, n=7496) | 1.15 (+0.1, n=3809) | 2.48 (-2.0, n=8005) | 1.63 (-1.2, n=7596) |
| 0-24 h | 1.95 (-0.2, n=2842) | 1.06 (-0.0, n=1441) | 2.26 (-1.8, n=2915) | 1.34 (-1.0, n=2798) |
| 25-48 h | 2.09 (-0.2, n=2499) | 1.12 (+0.1, n=1270) | 2.52 (-2.1, n=2585) | 1.46 (-1.0, n=2455) |
| 49-72 h | 2.18 (+0.0, n=2155) | 1.28 (+0.3, n=1098) | 2.71 (-2.2, n=2505) | 2.16 (-1.7, n=2343) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.1, n=2100) | 0.95 (+0.7, n=1068) | 1.63 (-1.6, n=2240) | 1.61 (-1.3, n=2131) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.54 (-3.5, n=279) | 2.01 (-0.7, n=257) |
| Makarska | 3.01 (-3.0, n=2100) | 1.29 (-0.2, n=1068) | 4.87 (-4.9, n=2240) | 2.16 (-2.1, n=2131) |
| Hvar | 1.05 (-0.1, n=2099) | 1.03 (-0.1, n=1067) | 1.13 (-0.6, n=2238) | 1.29 (-0.8, n=2130) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1008) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3921) | caught 61%, false 42%, 0.14 mm (n=1930) | caught 90%, false 64%, 0.16 mm (n=4176) | caught 52%, false 55%, 0.12 mm (n=4119) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1476) | caught 63%, false 33%, 0.18 mm (n=726) | caught 91%, false 62%, 0.23 mm (n=1514) | caught 59%, false 48%, 0.19 mm (n=1500) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1290) | caught 61%, false 50%, 0.16 mm (n=636) | caught 93%, false 61%, 0.16 mm (n=1332) | caught 51%, false 56%, 0.14 mm (n=1311) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1155) | caught 33%, false 70%, 0.06 mm (n=568) | caught 72%, false 82%, 0.06 mm (n=1330) | caught 12%, false 92%, 0.04 mm (n=1308) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.29 mm (n=10140) | caught 44%, false 35%, 0.27 mm (n=4980) | caught 78%, false 52%, 0.29 mm (n=10825) | caught 45%, false 41%, 0.28 mm (n=10655) |
| 0-24 h | caught 38%, false 29%, 0.46 mm (n=3860) | caught 48%, false 26%, 0.41 mm (n=1900) | caught 81%, false 43%, 0.41 mm (n=3960) | caught 50%, false 31%, 0.43 mm (n=3920) |
| 25-48 h | caught 17%, false 57%, 0.28 mm (n=3380) | caught 45%, false 40%, 0.24 mm (n=1660) | caught 81%, false 53%, 0.32 mm (n=3500) | caught 45%, false 46%, 0.30 mm (n=3440) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2900) | caught 12%, false 82%, 0.10 mm (n=1420) | caught 52%, false 79%, 0.11 mm (n=3365) | caught 16%, false 79%, 0.08 mm (n=3295) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.03 (-0.9, n=1976) | 1.88 (-1.0, n=1068) | 1.92 (-1.3, n=2240) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
