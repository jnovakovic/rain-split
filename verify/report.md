# Forecast check

Updated 2026-12-23T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.87 (-0.3, n=2576) | 1.10 (+0.4, n=1349) | 1.82 (-1.4, n=2877) | 1.38 (-0.9, n=2474) |
| 0-24 h | 1.61 (-0.3, n=1202) | 0.96 (+0.1, n=621) | 1.67 (-1.3, n=1275) | 1.20 (-0.9, n=1158) |
| 25-48 h | 1.97 (-0.5, n=859) | 1.01 (+0.3, n=450) | 1.85 (-1.4, n=945) | 1.40 (-1.0, n=815) |
| 49-72 h | 2.32 (-0.0, n=515) | 1.59 (+1.1, n=278) | 2.09 (-1.5, n=657) | 1.76 (-0.8, n=501) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=720) | 1.30 (+1.3, n=378) | 0.91 (-0.8, n=804) | 0.94 (-0.3, n=693) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.69 (-2.7, n=101) | 1.31 (-0.7, n=85) |
| Makarska | 2.85 (-2.8, n=720) | 1.13 (+0.0, n=378) | 3.71 (-3.7, n=804) | 1.98 (-2.0, n=693) |
| Hvar | 0.94 (-0.4, n=719) | 0.81 (+0.1, n=377) | 0.82 (-0.5, n=802) | 1.29 (-0.9, n=692) |
| Komiža | 1.81 (+1.1, n=327) | 1.30 (+0.3, n=168) | 1.65 (+1.0, n=366) | 1.26 (+0.0, n=311) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.40 mm (n=1161) | caught 61%, false 40%, 0.48 mm (n=550) | caught 90%, false 64%, 0.50 mm (n=1304) | caught 52%, false 55%, 0.41 mm (n=1243) |
| 0-24 h | caught 36%, false 44%, 0.53 mm (n=556) | caught 63%, false 30%, 0.48 mm (n=266) | caught 91%, false 61%, 0.59 mm (n=596) | caught 59%, false 48%, 0.48 mm (n=580) |
| 25-48 h | caught 10%, false 72%, 0.38 mm (n=370) | caught 61%, false 50%, 0.58 mm (n=176) | caught 93%, false 60%, 0.52 mm (n=412) | caught 51%, false 56%, 0.46 mm (n=391) |
| 49-72 h | caught 11%, false 60%, 0.11 mm (n=235) | caught 33%, false 70%, 0.30 mm (n=108) | caught 72%, false 82%, 0.29 mm (n=296) | caught 12%, false 91%, 0.19 mm (n=272) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.88 mm (n=3240) | caught 50%, false 35%, 0.85 mm (n=1530) | caught 87%, false 52%, 0.84 mm (n=3645) | caught 51%, false 40%, 0.84 mm (n=3465) |
| 0-24 h | caught 41%, false 29%, 1.13 mm (n=1560) | caught 51%, false 25%, 1.03 mm (n=750) | caught 85%, false 42%, 0.97 mm (n=1665) | caught 54%, false 30%, 1.03 mm (n=1620) |
| 25-48 h | caught 19%, false 57%, 0.85 mm (n=1080) | caught 54%, false 40%, 0.76 mm (n=510) | caught 90%, false 53%, 0.91 mm (n=1200) | caught 51%, false 45%, 0.90 mm (n=1140) |
| 49-72 h | caught 10%, false 80%, 0.30 mm (n=600) | caught 25%, false 82%, 0.50 mm (n=270) | caught 82%, false 78%, 0.44 mm (n=780) | caught 28%, false 78%, 0.33 mm (n=705) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.1, n=711) | 1.73 (-0.2, n=378) | 1.82 (-1.1, n=804) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
