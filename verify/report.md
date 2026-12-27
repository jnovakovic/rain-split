# Forecast check

Updated 2026-12-27T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.01 (-0.3, n=6353) | 1.09 (+0.0, n=3239) | 2.43 (-2.0, n=6800) | 1.62 (-1.3, n=6411) |
| 0-24 h | 1.85 (-0.2, n=2459) | 1.01 (-0.1, n=1251) | 2.18 (-1.8, n=2520) | 1.31 (-1.0, n=2418) |
| 25-48 h | 2.07 (-0.4, n=2119) | 1.06 (-0.0, n=1080) | 2.47 (-2.0, n=2205) | 1.49 (-1.2, n=2075) |
| 49-72 h | 2.15 (-0.1, n=1775) | 1.25 (+0.2, n=908) | 2.68 (-2.2, n=2075) | 2.14 (-1.7, n=1918) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.01 (+2.0, n=1775) | 0.96 (+0.8, n=906) | 1.52 (-1.5, n=1898) | 1.58 (-1.3, n=1794) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.44 (-3.4, n=240) | 1.65 (-0.8, n=220) |
| Makarska | 3.10 (-3.1, n=1775) | 1.18 (-0.3, n=906) | 4.87 (-4.9, n=1898) | 2.19 (-2.2, n=1794) |
| Hvar | 1.00 (-0.2, n=1774) | 0.98 (-0.2, n=905) | 1.08 (-0.7, n=1896) | 1.29 (-0.9, n=1793) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.7, n=868) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3271) | caught 61%, false 42%, 0.16 mm (n=1606) | caught 90%, false 64%, 0.19 mm (n=3492) | caught 52%, false 55%, 0.15 mm (n=3445) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1258) | caught 63%, false 33%, 0.21 mm (n=618) | caught 91%, false 62%, 0.27 mm (n=1290) | caught 59%, false 48%, 0.22 mm (n=1284) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1074) | caught 61%, false 50%, 0.20 mm (n=528) | caught 93%, false 61%, 0.19 mm (n=1116) | caught 51%, false 56%, 0.16 mm (n=1095) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=939) | caught 33%, false 70%, 0.07 mm (n=460) | caught 72%, false 82%, 0.08 mm (n=1086) | caught 12%, false 92%, 0.05 mm (n=1066) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.34 mm (n=8515) | caught 45%, false 35%, 0.32 mm (n=4170) | caught 79%, false 52%, 0.34 mm (n=9115) | caught 46%, false 41%, 0.33 mm (n=8970) |
| 0-24 h | caught 39%, false 29%, 0.54 mm (n=3315) | caught 48%, false 26%, 0.48 mm (n=1630) | caught 82%, false 43%, 0.48 mm (n=3400) | caught 51%, false 31%, 0.50 mm (n=3380) |
| 25-48 h | caught 17%, false 57%, 0.33 mm (n=2840) | caught 46%, false 40%, 0.29 mm (n=1390) | caught 83%, false 53%, 0.38 mm (n=2960) | caught 46%, false 46%, 0.36 mm (n=2900) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2360) | caught 14%, false 82%, 0.13 mm (n=1150) | caught 56%, false 79%, 0.13 mm (n=2755) | caught 17%, false 79%, 0.10 mm (n=2690) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1678) | 1.96 (-0.9, n=906) | 2.09 (-1.5, n=1898) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
