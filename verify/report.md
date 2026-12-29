# Forecast check

Updated 2026-12-29T09:58Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.14 (-0.1, n=8768) | 1.16 (+0.1, n=4445) | 2.50 (-1.9, n=9333) | 1.63 (-1.2, n=8918) |
| 0-24 h | 2.03 (-0.1, n=3266) | 1.09 (+0.0, n=1653) | 2.30 (-1.7, n=3339) | 1.34 (-1.0, n=3222) |
| 25-48 h | 2.15 (-0.1, n=2923) | 1.14 (+0.1, n=1482) | 2.53 (-2.0, n=3009) | 1.47 (-1.0, n=2879) |
| 49-72 h | 2.25 (+0.1, n=2579) | 1.29 (+0.3, n=1310) | 2.71 (-2.1, n=2985) | 2.15 (-1.6, n=2817) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.25 (+2.2, n=2448) | 0.91 (+0.6, n=1242) | 1.74 (-1.7, n=2604) | 1.65 (-1.4, n=2493) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.0, n=329) | 2.18 (-0.3, n=307) |
| Makarska | 3.07 (-3.0, n=2448) | 1.30 (-0.1, n=1242) | 4.69 (-4.7, n=2604) | 2.11 (-2.0, n=2493) |
| Hvar | 1.09 (-0.0, n=2447) | 1.07 (-0.0, n=1241) | 1.21 (-0.5, n=2602) | 1.28 (-0.8, n=2492) |
| Komiža | 2.10 (+1.6, n=1119) | 1.36 (+0.1, n=564) | 1.94 (+0.9, n=1194) | 1.19 (+0.0, n=1133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4617) | caught 61%, false 42%, 0.12 mm (n=2278) | caught 90%, false 64%, 0.13 mm (n=4904) | caught 52%, false 55%, 0.11 mm (n=4843) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1708) | caught 63%, false 33%, 0.15 mm (n=842) | caught 91%, false 62%, 0.20 mm (n=1748) | caught 59%, false 48%, 0.16 mm (n=1732) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1522) | caught 61%, false 50%, 0.14 mm (n=752) | caught 93%, false 61%, 0.14 mm (n=1564) | caught 51%, false 56%, 0.12 mm (n=1543) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1387) | caught 33%, false 70%, 0.05 mm (n=684) | caught 72%, false 82%, 0.05 mm (n=1592) | caught 12%, false 92%, 0.03 mm (n=1568) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11880) | caught 44%, false 35%, 0.23 mm (n=5850) | caught 78%, false 52%, 0.25 mm (n=12645) | caught 45%, false 41%, 0.24 mm (n=12465) |
| 0-24 h | caught 38%, false 29%, 0.40 mm (n=4440) | caught 48%, false 26%, 0.36 mm (n=2190) | caught 81%, false 43%, 0.36 mm (n=4545) | caught 50%, false 31%, 0.38 mm (n=4500) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=3960) | caught 45%, false 40%, 0.21 mm (n=1950) | caught 81%, false 53%, 0.28 mm (n=4080) | caught 45%, false 46%, 0.26 mm (n=4020) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3480) | caught 12%, false 82%, 0.09 mm (n=1710) | caught 52%, false 79%, 0.09 mm (n=4020) | caught 16%, false 79%, 0.07 mm (n=3945) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-1.0, n=2295) | 1.86 (-1.1, n=1242) | 1.85 (-1.3, n=2604) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
