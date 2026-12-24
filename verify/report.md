# Forecast check

Updated 2026-12-24T20:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=4048) | 1.10 (+0.2, n=2087) | 2.08 (-1.6, n=4395) | 1.47 (-1.1, n=4014) |
| 0-24 h | 1.69 (-0.2, n=1690) | 0.99 (+0.0, n=867) | 1.87 (-1.4, n=1750) | 1.21 (-1.0, n=1650) |
| 25-48 h | 1.96 (-0.4, n=1351) | 1.04 (+0.2, n=696) | 2.11 (-1.6, n=1437) | 1.42 (-1.1, n=1307) |
| 49-72 h | 2.13 (-0.1, n=1007) | 1.37 (+0.6, n=524) | 2.34 (-1.7, n=1208) | 1.93 (-1.4, n=1057) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1127) | 1.13 (+1.1, n=582) | 0.96 (-0.9, n=1223) | 1.26 (-0.9, n=1119) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.82 (-2.8, n=1127) | 1.12 (-0.1, n=582) | 4.22 (-4.2, n=1223) | 1.93 (-1.9, n=1119) |
| Hvar | 0.97 (-0.5, n=1126) | 0.88 (-0.2, n=581) | 1.07 (-0.7, n=1221) | 1.32 (-1.1, n=1118) |
| Komiža | 1.96 (+1.2, n=530) | 1.38 (+0.2, n=270) | 1.90 (+0.9, n=577) | 1.21 (-0.1, n=524) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.23 mm (n=1975) | caught 61%, false 40%, 0.27 mm (n=958) | caught 90%, false 64%, 0.30 mm (n=2142) | caught 52%, false 55%, 0.24 mm (n=2095) |
| 0-24 h | caught 36%, false 44%, 0.36 mm (n=826) | caught 63%, false 31%, 0.32 mm (n=402) | caught 91%, false 61%, 0.41 mm (n=858) | caught 59%, false 48%, 0.33 mm (n=852) |
| 25-48 h | caught 10%, false 73%, 0.22 mm (n=642) | caught 61%, false 50%, 0.33 mm (n=312) | caught 93%, false 60%, 0.31 mm (n=684) | caught 51%, false 56%, 0.27 mm (n=663) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=507) | caught 33%, false 70%, 0.13 mm (n=244) | caught 72%, false 82%, 0.14 mm (n=600) | caught 12%, false 91%, 0.09 mm (n=580) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 39%, 0.55 mm (n=5275) | caught 45%, false 35%, 0.52 mm (n=2550) | caught 80%, false 52%, 0.54 mm (n=5740) | caught 46%, false 40%, 0.53 mm (n=5595) |
| 0-24 h | caught 39%, false 29%, 0.80 mm (n=2235) | caught 48%, false 25%, 0.72 mm (n=1090) | caught 83%, false 42%, 0.70 mm (n=2320) | caught 51%, false 30%, 0.73 mm (n=2300) |
| 25-48 h | caught 17%, false 57%, 0.53 mm (n=1760) | caught 47%, false 40%, 0.47 mm (n=850) | caught 83%, false 53%, 0.59 mm (n=1880) | caught 46%, false 45%, 0.57 mm (n=1820) |
| 49-72 h | caught 6%, false 80%, 0.16 mm (n=1280) | caught 14%, false 82%, 0.24 mm (n=610) | caught 58%, false 78%, 0.24 mm (n=1540) | caught 18%, false 78%, 0.17 mm (n=1475) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.3, n=1084) | 1.75 (-0.4, n=582) | 1.80 (-1.1, n=1223) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
