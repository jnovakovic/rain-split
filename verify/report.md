# Forecast check

Updated 2026-12-25T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=4688) | 1.07 (+0.2, n=2405) | 2.21 (-1.8, n=5073) | 1.54 (-1.2, n=4674) |
| 0-24 h | 1.77 (-0.3, n=1906) | 0.97 (+0.0, n=973) | 2.01 (-1.6, n=1975) | 1.27 (-1.0, n=1862) |
| 25-48 h | 2.03 (-0.4, n=1563) | 1.02 (+0.2, n=802) | 2.26 (-1.8, n=1649) | 1.46 (-1.1, n=1519) |
| 49-72 h | 2.18 (-0.1, n=1219) | 1.27 (+0.5, n=630) | 2.44 (-1.9, n=1449) | 2.04 (-1.5, n=1293) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.91 (+1.9, n=1308) | 1.07 (+1.0, n=672) | 1.20 (-1.1, n=1415) | 1.37 (-1.0, n=1306) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.13 (-3.1, n=177) | 1.96 (-0.9, n=159) |
| Makarska | 3.05 (-3.0, n=1308) | 1.08 (-0.2, n=672) | 4.52 (-4.5, n=1415) | 2.12 (-2.1, n=1306) |
| Hvar | 0.99 (-0.3, n=1307) | 0.87 (-0.1, n=671) | 1.00 (-0.7, n=1413) | 1.28 (-0.8, n=1305) |
| Komiža | 1.82 (+1.2, n=603) | 1.31 (+0.1, n=306) | 1.76 (+0.9, n=653) | 1.12 (-0.2, n=598) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.20 mm (n=2337) | caught 61%, false 42%, 0.23 mm (n=1138) | caught 90%, false 64%, 0.26 mm (n=2526) | caught 52%, false 55%, 0.21 mm (n=2469) |
| 0-24 h | caught 36%, false 44%, 0.31 mm (n=948) | caught 63%, false 33%, 0.28 mm (n=462) | caught 91%, false 62%, 0.36 mm (n=986) | caught 59%, false 48%, 0.29 mm (n=972) |
| 25-48 h | caught 10%, false 73%, 0.18 mm (n=762) | caught 61%, false 50%, 0.28 mm (n=372) | caught 93%, false 61%, 0.27 mm (n=804) | caught 51%, false 56%, 0.23 mm (n=783) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=627) | caught 33%, false 70%, 0.11 mm (n=304) | caught 72%, false 82%, 0.12 mm (n=736) | caught 12%, false 92%, 0.07 mm (n=714) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.47 mm (n=6180) | caught 45%, false 35%, 0.44 mm (n=3000) | caught 79%, false 52%, 0.47 mm (n=6700) | caught 46%, false 40%, 0.46 mm (n=6530) |
| 0-24 h | caught 39%, false 29%, 0.70 mm (n=2540) | caught 48%, false 26%, 0.64 mm (n=1240) | caught 82%, false 43%, 0.62 mm (n=2640) | caught 51%, false 30%, 0.65 mm (n=2600) |
| 25-48 h | caught 17%, false 57%, 0.46 mm (n=2060) | caught 46%, false 40%, 0.40 mm (n=1000) | caught 83%, false 53%, 0.52 mm (n=2180) | caught 46%, false 45%, 0.49 mm (n=2120) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1580) | caught 14%, false 82%, 0.19 mm (n=760) | caught 56%, false 78%, 0.20 mm (n=1880) | caught 17%, false 79%, 0.14 mm (n=1810) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.4, n=1250) | 1.72 (-0.6, n=672) | 1.72 (-1.0, n=1415) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
