# Forecast check

Updated 2026-12-26T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.99 (-0.3, n=5672) | 1.07 (+0.0, n=2897) | 2.33 (-1.9, n=6105) | 1.66 (-1.3, n=5696) |
| 0-24 h | 1.82 (-0.3, n=2234) | 0.98 (-0.1, n=1137) | 2.11 (-1.7, n=2307) | 1.35 (-1.1, n=2190) |
| 25-48 h | 2.06 (-0.5, n=1891) | 1.03 (-0.0, n=966) | 2.36 (-1.9, n=1977) | 1.55 (-1.2, n=1847) |
| 49-72 h | 2.16 (-0.2, n=1547) | 1.25 (+0.2, n=794) | 2.57 (-2.1, n=1821) | 2.18 (-1.7, n=1659) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1584) | 1.00 (+0.8, n=810) | 1.40 (-1.3, n=1704) | 1.61 (-1.3, n=1593) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.18 (-3.2, n=215) | 1.72 (-0.9, n=196) |
| Makarska | 3.17 (-3.2, n=1584) | 1.13 (-0.4, n=810) | 4.74 (-4.7, n=1704) | 2.25 (-2.2, n=1593) |
| Hvar | 1.01 (-0.3, n=1583) | 0.94 (-0.3, n=809) | 1.05 (-0.7, n=1702) | 1.34 (-1.0, n=1592) |
| Komiža | 1.84 (+1.3, n=723) | 1.27 (-0.0, n=366) | 1.66 (+0.9, n=780) | 1.13 (-0.1, n=722) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2889) | caught 61%, false 42%, 0.19 mm (n=1414) | caught 90%, false 64%, 0.21 mm (n=3104) | caught 52%, false 55%, 0.17 mm (n=3043) |
| 0-24 h | caught 36%, false 44%, 0.26 mm (n=1132) | caught 63%, false 33%, 0.23 mm (n=554) | caught 91%, false 62%, 0.30 mm (n=1172) | caught 59%, false 48%, 0.24 mm (n=1156) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=946) | caught 61%, false 50%, 0.22 mm (n=464) | caught 93%, false 61%, 0.22 mm (n=988) | caught 51%, false 56%, 0.19 mm (n=967) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=811) | caught 33%, false 70%, 0.08 mm (n=396) | caught 72%, false 82%, 0.09 mm (n=944) | caught 12%, false 92%, 0.06 mm (n=920) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.39 mm (n=7560) | caught 45%, false 35%, 0.36 mm (n=3690) | caught 79%, false 52%, 0.38 mm (n=8145) | caught 46%, false 41%, 0.38 mm (n=7965) |
| 0-24 h | caught 39%, false 29%, 0.60 mm (n=3000) | caught 48%, false 26%, 0.54 mm (n=1470) | caught 82%, false 43%, 0.53 mm (n=3105) | caught 51%, false 31%, 0.55 mm (n=3060) |
| 25-48 h | caught 17%, false 57%, 0.37 mm (n=2520) | caught 46%, false 40%, 0.33 mm (n=1230) | caught 83%, false 53%, 0.43 mm (n=2640) | caught 46%, false 46%, 0.41 mm (n=2580) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2040) | caught 14%, false 82%, 0.15 mm (n=990) | caught 56%, false 79%, 0.15 mm (n=2400) | caught 17%, false 79%, 0.11 mm (n=2325) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.7, n=1503) | 1.88 (-0.8, n=810) | 1.98 (-1.3, n=1704) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
