# Forecast check

Updated 2026-12-26T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=5912) | 1.09 (-0.0, n=3017) | 2.37 (-1.9, n=6357) | 1.64 (-1.3, n=5948) |
| 0-24 h | 1.80 (-0.3, n=2314) | 1.00 (-0.2, n=1177) | 2.14 (-1.8, n=2391) | 1.34 (-1.1, n=2270) |
| 25-48 h | 2.03 (-0.5, n=1971) | 1.06 (-0.1, n=1006) | 2.40 (-2.0, n=2057) | 1.52 (-1.2, n=1927) |
| 49-72 h | 2.12 (-0.2, n=1627) | 1.27 (+0.1, n=834) | 2.61 (-2.1, n=1909) | 2.15 (-1.7, n=1751) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1644) | 0.98 (+0.8, n=840) | 1.41 (-1.4, n=1767) | 1.59 (-1.3, n=1656) |
| Sinj | 1.89 (-1.2, n=210) | 1.53 (-0.7, n=108) | 3.25 (-3.2, n=227) | 1.67 (-0.8, n=208) |
| Makarska | 3.14 (-3.1, n=1644) | 1.17 (-0.5, n=840) | 4.80 (-4.8, n=1767) | 2.26 (-2.3, n=1656) |
| Hvar | 0.99 (-0.3, n=1643) | 0.96 (-0.3, n=839) | 1.10 (-0.8, n=1765) | 1.31 (-0.9, n=1655) |
| Komiža | 1.74 (+1.2, n=771) | 1.33 (-0.2, n=390) | 1.70 (+0.7, n=831) | 1.10 (-0.1, n=773) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3009) | caught 61%, false 42%, 0.18 mm (n=1474) | caught 90%, false 64%, 0.20 mm (n=3230) | caught 52%, false 55%, 0.16 mm (n=3169) |
| 0-24 h | caught 36%, false 44%, 0.25 mm (n=1172) | caught 63%, false 33%, 0.22 mm (n=574) | caught 91%, false 62%, 0.29 mm (n=1214) | caught 59%, false 48%, 0.24 mm (n=1196) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=986) | caught 61%, false 50%, 0.21 mm (n=484) | caught 93%, false 61%, 0.21 mm (n=1028) | caught 51%, false 56%, 0.18 mm (n=1007) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=851) | caught 33%, false 70%, 0.08 mm (n=416) | caught 72%, false 82%, 0.09 mm (n=988) | caught 12%, false 92%, 0.05 mm (n=966) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.37 mm (n=7860) | caught 45%, false 35%, 0.35 mm (n=3840) | caught 79%, false 52%, 0.37 mm (n=8460) | caught 46%, false 41%, 0.36 mm (n=8280) |
| 0-24 h | caught 39%, false 29%, 0.58 mm (n=3100) | caught 48%, false 26%, 0.52 mm (n=1520) | caught 82%, false 43%, 0.51 mm (n=3210) | caught 51%, false 31%, 0.53 mm (n=3160) |
| 25-48 h | caught 17%, false 57%, 0.36 mm (n=2620) | caught 46%, false 40%, 0.31 mm (n=1280) | caught 83%, false 53%, 0.41 mm (n=2740) | caught 46%, false 46%, 0.39 mm (n=2680) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2140) | caught 14%, false 82%, 0.14 mm (n=1040) | caught 56%, false 79%, 0.15 mm (n=2510) | caught 17%, false 79%, 0.11 mm (n=2440) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1558) | 1.91 (-0.8, n=840) | 2.12 (-1.5, n=1767) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
