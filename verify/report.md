# Forecast check

Updated 2026-12-27T02:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.02 (-0.2, n=6392) | 1.09 (+0.0, n=3257) | 2.43 (-2.0, n=6860) | 1.61 (-1.3, n=6447) |
| 0-24 h | 1.86 (-0.2, n=2474) | 1.01 (-0.1, n=1257) | 2.20 (-1.8, n=2553) | 1.31 (-1.0, n=2430) |
| 25-48 h | 2.08 (-0.4, n=2131) | 1.07 (+0.0, n=1086) | 2.47 (-2.1, n=2217) | 1.49 (-1.2, n=2087) |
| 49-72 h | 2.16 (-0.1, n=1787) | 1.25 (+0.2, n=914) | 2.68 (-2.2, n=2090) | 2.14 (-1.7, n=1930) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.04 (+2.0, n=1788) | 0.96 (+0.8, n=912) | 1.54 (-1.5, n=1917) | 1.58 (-1.3, n=1806) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.45 (-3.4, n=241) | 1.65 (-0.8, n=220) |
| Makarska | 3.11 (-3.1, n=1788) | 1.18 (-0.3, n=912) | 4.89 (-4.9, n=1917) | 2.19 (-2.2, n=1806) |
| Hvar | 1.00 (-0.2, n=1787) | 0.98 (-0.2, n=911) | 1.08 (-0.7, n=1915) | 1.28 (-0.9, n=1805) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.8, n=870) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3297) | caught 61%, false 42%, 0.16 mm (n=1618) | caught 90%, false 64%, 0.19 mm (n=3530) | caught 52%, false 55%, 0.15 mm (n=3469) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1268) | caught 63%, false 33%, 0.21 mm (n=622) | caught 91%, false 62%, 0.27 mm (n=1310) | caught 59%, false 48%, 0.22 mm (n=1292) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1082) | caught 61%, false 50%, 0.19 mm (n=532) | caught 93%, false 61%, 0.19 mm (n=1124) | caught 51%, false 56%, 0.16 mm (n=1103) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=947) | caught 33%, false 70%, 0.07 mm (n=464) | caught 72%, false 82%, 0.08 mm (n=1096) | caught 12%, false 92%, 0.05 mm (n=1074) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.34 mm (n=8580) | caught 45%, false 35%, 0.32 mm (n=4200) | caught 79%, false 52%, 0.34 mm (n=9210) | caught 46%, false 41%, 0.33 mm (n=9030) |
| 0-24 h | caught 39%, false 29%, 0.54 mm (n=3340) | caught 48%, false 26%, 0.48 mm (n=1640) | caught 82%, false 43%, 0.47 mm (n=3450) | caught 51%, false 31%, 0.50 mm (n=3400) |
| 25-48 h | caught 17%, false 57%, 0.33 mm (n=2860) | caught 46%, false 40%, 0.29 mm (n=1400) | caught 83%, false 53%, 0.38 mm (n=2980) | caught 46%, false 46%, 0.36 mm (n=2920) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2380) | caught 14%, false 82%, 0.13 mm (n=1160) | caught 56%, false 79%, 0.13 mm (n=2780) | caught 17%, false 79%, 0.10 mm (n=2710) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1690) | 1.96 (-1.0, n=912) | 2.08 (-1.5, n=1917) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
