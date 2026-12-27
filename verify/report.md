# Forecast check

Updated 2026-12-27T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.07 (-0.2, n=6604) | 1.12 (+0.1, n=3365) | 2.47 (-2.0, n=7061) | 1.62 (-1.2, n=6674) |
| 0-24 h | 1.93 (-0.2, n=2542) | 1.03 (-0.0, n=1293) | 2.22 (-1.8, n=2603) | 1.32 (-1.0, n=2502) |
| 25-48 h | 2.12 (-0.3, n=2203) | 1.09 (+0.1, n=1122) | 2.51 (-2.0, n=2289) | 1.49 (-1.1, n=2159) |
| 49-72 h | 2.22 (-0.0, n=1859) | 1.28 (+0.3, n=950) | 2.72 (-2.2, n=2169) | 2.14 (-1.6, n=2013) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.12 (+2.1, n=1847) | 0.95 (+0.7, n=942) | 1.60 (-1.6, n=1973) | 1.58 (-1.3, n=1869) |
| Sinj | 2.09 (-1.0, n=234) | 1.73 (-0.4, n=120) | 3.33 (-3.3, n=252) | 1.87 (-0.5, n=233) |
| Makarska | 3.14 (-3.1, n=1847) | 1.21 (-0.3, n=942) | 4.92 (-4.9, n=1973) | 2.19 (-2.2, n=1869) |
| Hvar | 1.03 (-0.2, n=1846) | 1.04 (-0.1, n=941) | 1.10 (-0.6, n=1971) | 1.28 (-0.9, n=1868) |
| Komiža | 1.91 (+1.4, n=830) | 1.32 (-0.1, n=420) | 1.74 (+0.8, n=892) | 1.16 (-0.1, n=835) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3415) | caught 61%, false 42%, 0.16 mm (n=1678) | caught 90%, false 64%, 0.18 mm (n=3642) | caught 52%, false 55%, 0.14 mm (n=3595) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1306) | caught 63%, false 33%, 0.20 mm (n=642) | caught 91%, false 62%, 0.26 mm (n=1338) | caught 59%, false 48%, 0.21 mm (n=1332) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1122) | caught 61%, false 50%, 0.19 mm (n=552) | caught 93%, false 61%, 0.19 mm (n=1164) | caught 51%, false 56%, 0.16 mm (n=1143) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=987) | caught 33%, false 70%, 0.07 mm (n=484) | caught 72%, false 82%, 0.07 mm (n=1140) | caught 12%, false 92%, 0.05 mm (n=1120) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.33 mm (n=8875) | caught 45%, false 35%, 0.31 mm (n=4350) | caught 79%, false 52%, 0.33 mm (n=9490) | caught 46%, false 41%, 0.32 mm (n=9345) |
| 0-24 h | caught 39%, false 29%, 0.52 mm (n=3435) | caught 48%, false 26%, 0.47 mm (n=1690) | caught 82%, false 43%, 0.46 mm (n=3520) | caught 51%, false 31%, 0.48 mm (n=3500) |
| 25-48 h | caught 17%, false 57%, 0.32 mm (n=2960) | caught 46%, false 40%, 0.28 mm (n=1450) | caught 83%, false 53%, 0.37 mm (n=3080) | caught 46%, false 46%, 0.35 mm (n=3020) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2480) | caught 14%, false 82%, 0.12 mm (n=1210) | caught 56%, false 79%, 0.13 mm (n=2890) | caught 17%, false 79%, 0.09 mm (n=2825) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.11 (-0.9, n=1744) | 1.95 (-1.0, n=942) | 2.04 (-1.4, n=1973) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
