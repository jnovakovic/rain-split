# Forecast check

Updated 2026-12-24T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=3956) | 1.11 (+0.3, n=2039) | 2.06 (-1.6, n=4307) | 1.46 (-1.1, n=3914) |
| 0-24 h | 1.68 (-0.2, n=1662) | 0.99 (+0.1, n=851) | 1.86 (-1.4, n=1730) | 1.21 (-1.0, n=1618) |
| 25-48 h | 1.97 (-0.4, n=1319) | 1.05 (+0.2, n=680) | 2.09 (-1.6, n=1405) | 1.42 (-1.1, n=1275) |
| 49-72 h | 2.13 (-0.1, n=975) | 1.39 (+0.6, n=508) | 2.31 (-1.7, n=1172) | 1.90 (-1.3, n=1021) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1104) | 1.15 (+1.1, n=570) | 0.94 (-0.9, n=1201) | 1.23 (-0.8, n=1094) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.78 (-2.8, n=1104) | 1.12 (-0.1, n=570) | 4.16 (-4.2, n=1201) | 1.89 (-1.9, n=1094) |
| Hvar | 0.99 (-0.5, n=1103) | 0.88 (-0.2, n=569) | 1.07 (-0.7, n=1199) | 1.33 (-1.1, n=1093) |
| Komiža | 1.99 (+1.2, n=507) | 1.41 (+0.2, n=258) | 1.94 (+0.9, n=555) | 1.24 (-0.1, n=499) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.24 mm (n=1929) | caught 61%, false 40%, 0.28 mm (n=934) | caught 90%, false 64%, 0.31 mm (n=2098) | caught 52%, false 55%, 0.25 mm (n=2045) |
| 0-24 h | caught 36%, false 44%, 0.36 mm (n=812) | caught 63%, false 30%, 0.32 mm (n=394) | caught 91%, false 61%, 0.41 mm (n=848) | caught 59%, false 48%, 0.34 mm (n=836) |
| 25-48 h | caught 10%, false 72%, 0.22 mm (n=626) | caught 61%, false 50%, 0.34 mm (n=304) | caught 93%, false 60%, 0.32 mm (n=668) | caught 51%, false 56%, 0.28 mm (n=647) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=491) | caught 33%, false 70%, 0.14 mm (n=236) | caught 72%, false 82%, 0.15 mm (n=582) | caught 12%, false 91%, 0.09 mm (n=562) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.56 mm (n=5160) | caught 50%, false 35%, 0.52 mm (n=2490) | caught 86%, false 52%, 0.54 mm (n=5630) | caught 51%, false 40%, 0.53 mm (n=5470) |
| 0-24 h | caught 41%, false 29%, 0.80 mm (n=2200) | caught 51%, false 25%, 0.73 mm (n=1070) | caught 85%, false 42%, 0.70 mm (n=2295) | caught 54%, false 30%, 0.74 mm (n=2260) |
| 25-48 h | caught 19%, false 57%, 0.54 mm (n=1720) | caught 53%, false 40%, 0.47 mm (n=830) | caught 89%, false 53%, 0.60 mm (n=1840) | caught 51%, false 45%, 0.58 mm (n=1780) |
| 49-72 h | caught 10%, false 80%, 0.15 mm (n=1240) | caught 23%, false 82%, 0.23 mm (n=590) | caught 79%, false 78%, 0.23 mm (n=1495) | caught 26%, false 78%, 0.16 mm (n=1430) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.4, n=1063) | 1.77 (-0.5, n=570) | 1.81 (-1.1, n=1201) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
