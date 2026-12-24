# Forecast check

Updated 2026-12-24T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.88 (-0.3, n=3224) | 1.11 (+0.4, n=1673) | 1.89 (-1.4, n=3539) | 1.40 (-1.0, n=3153) |
| 0-24 h | 1.64 (-0.2, n=1418) | 0.98 (+0.1, n=729) | 1.73 (-1.3, n=1482) | 1.20 (-0.9, n=1374) |
| 25-48 h | 1.97 (-0.4, n=1075) | 1.04 (+0.3, n=558) | 1.93 (-1.4, n=1161) | 1.42 (-1.1, n=1031) |
| 49-72 h | 2.20 (-0.0, n=731) | 1.47 (+0.9, n=386) | 2.12 (-1.5, n=896) | 1.75 (-1.1, n=748) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=900) | 1.27 (+1.3, n=468) | 0.86 (-0.8, n=987) | 1.05 (-0.6, n=882) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=126) | 1.47 (-0.7, n=109) |
| Makarska | 2.79 (-2.8, n=900) | 1.14 (+0.0, n=468) | 3.84 (-3.8, n=987) | 1.90 (-1.9, n=882) |
| Hvar | 0.96 (-0.4, n=899) | 0.82 (+0.0, n=467) | 0.91 (-0.5, n=985) | 1.30 (-1.0, n=881) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.87 (+1.0, n=454) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.30 mm (n=1521) | caught 61%, false 40%, 0.36 mm (n=730) | caught 90%, false 64%, 0.39 mm (n=1670) | caught 52%, false 55%, 0.32 mm (n=1621) |
| 0-24 h | caught 36%, false 44%, 0.44 mm (n=676) | caught 63%, false 30%, 0.39 mm (n=326) | caught 91%, false 61%, 0.49 mm (n=710) | caught 59%, false 48%, 0.40 mm (n=700) |
| 25-48 h | caught 10%, false 72%, 0.29 mm (n=490) | caught 61%, false 50%, 0.44 mm (n=236) | caught 93%, false 60%, 0.40 mm (n=532) | caught 51%, false 56%, 0.35 mm (n=511) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=355) | caught 33%, false 70%, 0.19 mm (n=168) | caught 72%, false 82%, 0.20 mm (n=428) | caught 12%, false 91%, 0.13 mm (n=410) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.69 mm (n=4140) | caught 50%, false 35%, 0.66 mm (n=1980) | caught 87%, false 52%, 0.67 mm (n=4560) | caught 51%, false 40%, 0.66 mm (n=4410) |
| 0-24 h | caught 41%, false 29%, 0.95 mm (n=1860) | caught 51%, false 25%, 0.86 mm (n=900) | caught 85%, false 42%, 0.83 mm (n=1950) | caught 54%, false 30%, 0.87 mm (n=1920) |
| 25-48 h | caught 19%, false 57%, 0.67 mm (n=1380) | caught 54%, false 40%, 0.59 mm (n=660) | caught 90%, false 53%, 0.73 mm (n=1500) | caught 51%, false 45%, 0.71 mm (n=1440) |
| 49-72 h | caught 10%, false 80%, 0.20 mm (n=900) | caught 25%, false 82%, 0.32 mm (n=420) | caught 82%, false 78%, 0.31 mm (n=1110) | caught 28%, false 78%, 0.22 mm (n=1050) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.85 (-0.1, n=876) | 1.68 (-0.2, n=468) | 1.76 (-0.9, n=987) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
