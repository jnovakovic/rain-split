# Forecast check

Updated 2026-12-24T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=3704) | 1.12 (+0.3, n=1913) | 2.05 (-1.5, n=4041) | 1.48 (-1.1, n=3652) |
| 0-24 h | 1.72 (-0.2, n=1578) | 0.99 (+0.1, n=809) | 1.85 (-1.4, n=1643) | 1.24 (-1.0, n=1534) |
| 25-48 h | 2.04 (-0.4, n=1235) | 1.05 (+0.3, n=638) | 2.07 (-1.6, n=1321) | 1.45 (-1.1, n=1191) |
| 49-72 h | 2.25 (-0.1, n=891) | 1.43 (+0.7, n=466) | 2.32 (-1.7, n=1077) | 1.90 (-1.2, n=927) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.93 (+1.9, n=1032) | 1.20 (+1.2, n=534) | 0.93 (-0.9, n=1126) | 1.22 (-0.8, n=1019) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.46 (-2.4, n=139) | 1.67 (-0.3, n=122) |
| Makarska | 2.87 (-2.9, n=1032) | 1.12 (-0.0, n=534) | 4.16 (-4.2, n=1126) | 1.94 (-1.9, n=1019) |
| Hvar | 1.03 (-0.5, n=1031) | 0.87 (-0.1, n=533) | 1.05 (-0.7, n=1124) | 1.37 (-1.1, n=1018) |
| Komiža | 2.04 (+1.4, n=483) | 1.40 (+0.3, n=246) | 1.95 (+1.1, n=526) | 1.24 (-0.1, n=474) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.26 mm (n=1785) | caught 61%, false 40%, 0.30 mm (n=862) | caught 90%, false 64%, 0.33 mm (n=1948) | caught 52%, false 55%, 0.27 mm (n=1895) |
| 0-24 h | caught 36%, false 44%, 0.39 mm (n=764) | caught 63%, false 30%, 0.34 mm (n=370) | caught 91%, false 61%, 0.44 mm (n=800) | caught 59%, false 48%, 0.36 mm (n=788) |
| 25-48 h | caught 10%, false 72%, 0.24 mm (n=578) | caught 61%, false 50%, 0.37 mm (n=280) | caught 93%, false 60%, 0.34 mm (n=620) | caught 51%, false 56%, 0.30 mm (n=599) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=443) | caught 33%, false 70%, 0.15 mm (n=212) | caught 72%, false 82%, 0.16 mm (n=528) | caught 12%, false 91%, 0.10 mm (n=508) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.60 mm (n=4800) | caught 50%, false 35%, 0.56 mm (n=2310) | caught 87%, false 52%, 0.58 mm (n=5255) | caught 51%, false 40%, 0.57 mm (n=5095) |
| 0-24 h | caught 41%, false 29%, 0.85 mm (n=2080) | caught 51%, false 25%, 0.77 mm (n=1010) | caught 85%, false 42%, 0.74 mm (n=2175) | caught 54%, false 30%, 0.78 mm (n=2140) |
| 25-48 h | caught 19%, false 57%, 0.57 mm (n=1600) | caught 54%, false 40%, 0.51 mm (n=770) | caught 90%, false 53%, 0.64 mm (n=1720) | caught 51%, false 45%, 0.62 mm (n=1660) |
| 49-72 h | caught 10%, false 80%, 0.16 mm (n=1120) | caught 25%, false 82%, 0.25 mm (n=530) | caught 82%, false 78%, 0.25 mm (n=1360) | caught 28%, false 78%, 0.18 mm (n=1295) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-0.4, n=997) | 1.76 (-0.4, n=534) | 1.79 (-1.1, n=1126) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
