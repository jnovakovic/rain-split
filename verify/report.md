# Forecast check

Updated 2026-12-26T21:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.99 (-0.3, n=6176) | 1.08 (-0.0, n=3149) | 2.39 (-2.0, n=6602) | 1.63 (-1.3, n=6222) |
| 0-24 h | 1.83 (-0.3, n=2402) | 1.00 (-0.1, n=1221) | 2.15 (-1.8, n=2448) | 1.33 (-1.0, n=2358) |
| 25-48 h | 2.06 (-0.4, n=2059) | 1.05 (-0.0, n=1050) | 2.42 (-2.0, n=2145) | 1.50 (-1.2, n=2015) |
| 49-72 h | 2.14 (-0.2, n=1715) | 1.24 (+0.2, n=878) | 2.64 (-2.2, n=2009) | 2.14 (-1.7, n=1849) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.94 (+1.9, n=1716) | 0.97 (+0.8, n=876) | 1.44 (-1.4, n=1834) | 1.58 (-1.3, n=1731) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.42 (-3.4, n=238) | 1.65 (-0.8, n=220) |
| Makarska | 3.12 (-3.1, n=1716) | 1.16 (-0.4, n=876) | 4.83 (-4.8, n=1834) | 2.22 (-2.2, n=1731) |
| Hvar | 1.00 (-0.3, n=1715) | 0.96 (-0.3, n=875) | 1.08 (-0.7, n=1832) | 1.30 (-0.9, n=1730) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.7, n=864) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3153) | caught 61%, false 42%, 0.17 mm (n=1546) | caught 90%, false 64%, 0.19 mm (n=3364) | caught 52%, false 55%, 0.15 mm (n=3319) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1220) | caught 63%, false 33%, 0.21 mm (n=598) | caught 91%, false 62%, 0.28 mm (n=1246) | caught 59%, false 48%, 0.23 mm (n=1244) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=1034) | caught 61%, false 50%, 0.20 mm (n=508) | caught 93%, false 61%, 0.20 mm (n=1076) | caught 51%, false 56%, 0.17 mm (n=1055) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=899) | caught 33%, false 70%, 0.07 mm (n=440) | caught 72%, false 82%, 0.08 mm (n=1042) | caught 12%, false 92%, 0.05 mm (n=1020) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.36 mm (n=8220) | caught 45%, false 35%, 0.33 mm (n=4020) | caught 79%, false 52%, 0.36 mm (n=8795) | caught 46%, false 41%, 0.35 mm (n=8655) |
| 0-24 h | caught 39%, false 29%, 0.56 mm (n=3220) | caught 48%, false 26%, 0.50 mm (n=1580) | caught 82%, false 43%, 0.50 mm (n=3290) | caught 51%, false 31%, 0.52 mm (n=3280) |
| 25-48 h | caught 17%, false 57%, 0.34 mm (n=2740) | caught 46%, false 40%, 0.30 mm (n=1340) | caught 83%, false 53%, 0.39 mm (n=2860) | caught 46%, false 46%, 0.37 mm (n=2800) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2260) | caught 14%, false 82%, 0.13 mm (n=1100) | caught 56%, false 79%, 0.14 mm (n=2645) | caught 17%, false 79%, 0.10 mm (n=2575) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.9, n=1624) | 1.92 (-0.9, n=876) | 2.11 (-1.5, n=1834) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
