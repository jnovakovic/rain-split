# Forecast check

Updated 2026-12-30T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10319) | 1.19 (+0.2, n=5231) | 2.41 (-1.8, n=10972) | 1.62 (-1.2, n=10554) |
| 0-24 h | 2.11 (-0.1, n=3790) | 1.13 (+0.1, n=1915) | 2.27 (-1.7, n=3863) | 1.34 (-0.9, n=3746) |
| 25-48 h | 2.22 (-0.1, n=3447) | 1.17 (+0.2, n=1744) | 2.43 (-1.8, n=3533) | 1.47 (-1.0, n=3403) |
| 49-72 h | 2.31 (+0.1, n=3082) | 1.29 (+0.4, n=1572) | 2.56 (-1.9, n=3576) | 2.08 (-1.6, n=3405) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.33 (+2.3, n=2874) | 0.96 (+0.6, n=1458) | 1.64 (-1.6, n=3054) | 1.55 (-1.3, n=2943) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.40 (-2.4, n=392) | 2.42 (+0.1, n=368) |
| Makarska | 3.18 (-3.1, n=2874) | 1.37 (+0.1, n=1458) | 4.46 (-4.5, n=3054) | 2.11 (-2.0, n=2943) |
| Hvar | 1.16 (-0.1, n=2873) | 1.05 (+0.1, n=1457) | 1.25 (-0.5, n=3052) | 1.33 (-0.9, n=2942) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1420) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5481) | caught 61%, false 42%, 0.10 mm (n=2710) | caught 90%, false 64%, 0.11 mm (n=5804) | caught 52%, false 56%, 0.09 mm (n=5743) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1996) | caught 63%, false 33%, 0.13 mm (n=986) | caught 91%, false 62%, 0.17 mm (n=2036) | caught 59%, false 48%, 0.14 mm (n=2020) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1810) | caught 61%, false 51%, 0.12 mm (n=896) | caught 93%, false 61%, 0.12 mm (n=1852) | caught 51%, false 56%, 0.10 mm (n=1831) |
| 49-72 h | caught 11%, false 60%, 0.01 mm (n=1675) | caught 33%, false 70%, 0.04 mm (n=828) | caught 72%, false 82%, 0.05 mm (n=1916) | caught 12%, false 92%, 0.03 mm (n=1892) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=14040) | caught 44%, false 36%, 0.19 mm (n=6930) | caught 78%, false 52%, 0.21 mm (n=14895) | caught 45%, false 41%, 0.20 mm (n=14715) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5160) | caught 48%, false 26%, 0.31 mm (n=2550) | caught 81%, false 43%, 0.31 mm (n=5265) | caught 50%, false 31%, 0.32 mm (n=5220) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4680) | caught 45%, false 40%, 0.17 mm (n=2310) | caught 81%, false 53%, 0.24 mm (n=4800) | caught 45%, false 46%, 0.22 mm (n=4740) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4200) | caught 12%, false 82%, 0.07 mm (n=2070) | caught 52%, false 79%, 0.08 mm (n=4830) | caught 16%, false 79%, 0.05 mm (n=4755) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.7, n=2691) | 1.75 (-0.9, n=1458) | 1.77 (-1.2, n=3054) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
