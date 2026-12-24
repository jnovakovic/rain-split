# Forecast check

Updated 2026-12-24T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.90 (-0.3, n=3332) | 1.10 (+0.4, n=1727) | 1.94 (-1.5, n=3668) | 1.42 (-1.0, n=3261) |
| 0-24 h | 1.66 (-0.2, n=1454) | 0.98 (+0.1, n=747) | 1.77 (-1.4, n=1530) | 1.21 (-0.9, n=1410) |
| 25-48 h | 1.99 (-0.4, n=1111) | 1.03 (+0.3, n=576) | 1.97 (-1.5, n=1197) | 1.43 (-1.1, n=1067) |
| 49-72 h | 2.21 (-0.1, n=767) | 1.44 (+0.9, n=404) | 2.19 (-1.6, n=941) | 1.80 (-1.1, n=784) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.94 (+1.9, n=936) | 1.26 (+1.2, n=486) | 0.86 (-0.8, n=1029) | 1.10 (-0.6, n=918) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.59 (-2.6, n=127) | 1.47 (-0.7, n=109) |
| Makarska | 2.81 (-2.8, n=936) | 1.11 (+0.0, n=486) | 3.96 (-4.0, n=1029) | 1.89 (-1.9, n=918) |
| Hvar | 0.96 (-0.4, n=935) | 0.83 (-0.0, n=485) | 0.94 (-0.6, n=1027) | 1.33 (-1.0, n=917) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.88 (+1.0, n=456) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.29 mm (n=1593) | caught 61%, false 40%, 0.34 mm (n=766) | caught 90%, false 64%, 0.37 mm (n=1754) | caught 52%, false 55%, 0.30 mm (n=1693) |
| 0-24 h | caught 36%, false 44%, 0.42 mm (n=700) | caught 63%, false 30%, 0.37 mm (n=338) | caught 91%, false 61%, 0.47 mm (n=740) | caught 59%, false 48%, 0.39 mm (n=724) |
| 25-48 h | caught 10%, false 72%, 0.27 mm (n=514) | caught 61%, false 50%, 0.41 mm (n=248) | caught 93%, false 60%, 0.38 mm (n=556) | caught 51%, false 56%, 0.34 mm (n=535) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=379) | caught 33%, false 70%, 0.18 mm (n=180) | caught 72%, false 82%, 0.18 mm (n=458) | caught 12%, false 91%, 0.12 mm (n=434) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.66 mm (n=4320) | caught 50%, false 35%, 0.63 mm (n=2070) | caught 87%, false 52%, 0.64 mm (n=4770) | caught 51%, false 40%, 0.64 mm (n=4590) |
| 0-24 h | caught 41%, false 29%, 0.92 mm (n=1920) | caught 51%, false 25%, 0.83 mm (n=930) | caught 85%, false 42%, 0.80 mm (n=2025) | caught 54%, false 30%, 0.84 mm (n=1980) |
| 25-48 h | caught 19%, false 57%, 0.64 mm (n=1440) | caught 54%, false 40%, 0.57 mm (n=690) | caught 90%, false 53%, 0.70 mm (n=1560) | caught 51%, false 45%, 0.68 mm (n=1500) |
| 49-72 h | caught 10%, false 80%, 0.19 mm (n=960) | caught 25%, false 82%, 0.30 mm (n=450) | caught 82%, false 78%, 0.29 mm (n=1185) | caught 28%, false 78%, 0.21 mm (n=1110) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.87 (-0.2, n=909) | 1.67 (-0.2, n=486) | 1.74 (-0.9, n=1029) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
