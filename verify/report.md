# Forecast check

Updated 2026-12-24T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.2, n=3608) | 1.10 (+0.4, n=1865) | 2.03 (-1.5, n=3953) | 1.48 (-1.1, n=3548) |
| 0-24 h | 1.73 (-0.2, n=1546) | 0.98 (+0.1, n=793) | 1.84 (-1.4, n=1619) | 1.24 (-1.0, n=1502) |
| 25-48 h | 2.05 (-0.4, n=1203) | 1.03 (+0.3, n=622) | 2.05 (-1.5, n=1289) | 1.46 (-1.1, n=1159) |
| 49-72 h | 2.28 (-0.1, n=859) | 1.41 (+0.8, n=450) | 2.30 (-1.6, n=1045) | 1.90 (-1.2, n=887) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.96 (+1.9, n=1008) | 1.20 (+1.2, n=522) | 0.92 (-0.8, n=1104) | 1.21 (-0.8, n=993) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.46 (-2.4, n=139) | 1.67 (-0.3, n=122) |
| Makarska | 2.89 (-2.9, n=1008) | 1.08 (+0.0, n=522) | 4.13 (-4.1, n=1104) | 1.92 (-1.9, n=993) |
| Hvar | 1.01 (-0.5, n=1007) | 0.84 (-0.1, n=521) | 1.01 (-0.7, n=1102) | 1.37 (-1.1, n=992) |
| Komiža | 2.12 (+1.5, n=459) | 1.39 (+0.4, n=234) | 1.96 (+1.2, n=504) | 1.27 (-0.0, n=448) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.27 mm (n=1737) | caught 61%, false 40%, 0.31 mm (n=838) | caught 90%, false 64%, 0.34 mm (n=1904) | caught 52%, false 55%, 0.28 mm (n=1843) |
| 0-24 h | caught 36%, false 44%, 0.40 mm (n=748) | caught 63%, false 30%, 0.35 mm (n=362) | caught 91%, false 61%, 0.44 mm (n=788) | caught 59%, false 48%, 0.36 mm (n=772) |
| 25-48 h | caught 10%, false 72%, 0.25 mm (n=562) | caught 61%, false 50%, 0.38 mm (n=272) | caught 93%, false 60%, 0.35 mm (n=604) | caught 51%, false 56%, 0.31 mm (n=583) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=427) | caught 33%, false 70%, 0.16 mm (n=204) | caught 72%, false 82%, 0.16 mm (n=512) | caught 12%, false 91%, 0.11 mm (n=488) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.61 mm (n=4680) | caught 50%, false 35%, 0.58 mm (n=2250) | caught 87%, false 52%, 0.59 mm (n=5145) | caught 51%, false 40%, 0.59 mm (n=4965) |
| 0-24 h | caught 41%, false 29%, 0.86 mm (n=2040) | caught 51%, false 25%, 0.78 mm (n=990) | caught 85%, false 42%, 0.75 mm (n=2145) | caught 54%, false 30%, 0.79 mm (n=2100) |
| 25-48 h | caught 19%, false 57%, 0.59 mm (n=1560) | caught 54%, false 40%, 0.52 mm (n=750) | caught 90%, false 53%, 0.65 mm (n=1680) | caught 51%, false 45%, 0.63 mm (n=1620) |
| 49-72 h | caught 10%, false 80%, 0.17 mm (n=1080) | caught 25%, false 82%, 0.26 mm (n=510) | caught 82%, false 78%, 0.26 mm (n=1320) | caught 28%, false 78%, 0.18 mm (n=1245) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.01 (-0.4, n=975) | 1.79 (-0.4, n=522) | 1.80 (-1.1, n=1104) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
