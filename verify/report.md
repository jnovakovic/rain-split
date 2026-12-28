# Forecast check

Updated 2026-12-28T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.06 (-0.1, n=7592) | 1.15 (+0.1, n=3857) | 2.50 (-2.0, n=8093) | 1.64 (-1.2, n=7700) |
| 0-24 h | 1.95 (-0.2, n=2874) | 1.07 (-0.0, n=1457) | 2.27 (-1.8, n=2939) | 1.34 (-1.0, n=2830) |
| 25-48 h | 2.09 (-0.2, n=2531) | 1.12 (+0.1, n=1286) | 2.54 (-2.1, n=2617) | 1.46 (-1.0, n=2487) |
| 49-72 h | 2.17 (+0.0, n=2187) | 1.28 (+0.3, n=1114) | 2.72 (-2.2, n=2537) | 2.17 (-1.7, n=2383) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.16 (+2.1, n=2124) | 0.96 (+0.7, n=1080) | 1.65 (-1.6, n=2262) | 1.63 (-1.4, n=2157) |
| Sinj | 2.14 (-1.1, n=270) | 1.81 (-0.6, n=138) | 3.54 (-3.5, n=290) | 1.96 (-0.7, n=270) |
| Makarska | 2.98 (-3.0, n=2124) | 1.30 (-0.2, n=1080) | 4.88 (-4.9, n=2262) | 2.15 (-2.0, n=2157) |
| Hvar | 1.05 (-0.1, n=2123) | 1.03 (-0.1, n=1079) | 1.15 (-0.6, n=2260) | 1.31 (-0.8, n=2156) |
| Komiža | 1.96 (+1.5, n=951) | 1.32 (-0.0, n=480) | 1.80 (+0.8, n=1019) | 1.15 (-0.0, n=960) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3969) | caught 61%, false 42%, 0.13 mm (n=1954) | caught 90%, false 64%, 0.15 mm (n=4220) | caught 52%, false 55%, 0.12 mm (n=4171) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1492) | caught 63%, false 33%, 0.17 mm (n=734) | caught 91%, false 62%, 0.23 mm (n=1526) | caught 59%, false 48%, 0.19 mm (n=1516) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1306) | caught 61%, false 50%, 0.16 mm (n=644) | caught 93%, false 61%, 0.16 mm (n=1348) | caught 51%, false 56%, 0.14 mm (n=1327) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1171) | caught 33%, false 70%, 0.06 mm (n=576) | caught 72%, false 82%, 0.06 mm (n=1346) | caught 12%, false 92%, 0.04 mm (n=1328) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.29 mm (n=10260) | caught 44%, false 35%, 0.27 mm (n=5040) | caught 78%, false 52%, 0.29 mm (n=10935) | caught 45%, false 41%, 0.28 mm (n=10785) |
| 0-24 h | caught 38%, false 29%, 0.46 mm (n=3900) | caught 48%, false 26%, 0.41 mm (n=1920) | caught 81%, false 43%, 0.41 mm (n=3990) | caught 50%, false 31%, 0.43 mm (n=3960) |
| 25-48 h | caught 17%, false 57%, 0.28 mm (n=3420) | caught 45%, false 40%, 0.24 mm (n=1680) | caught 81%, false 53%, 0.32 mm (n=3540) | caught 45%, false 46%, 0.30 mm (n=3480) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2940) | caught 12%, false 82%, 0.10 mm (n=1440) | caught 52%, false 79%, 0.11 mm (n=3405) | caught 16%, false 79%, 0.08 mm (n=3345) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.05 (-1.0, n=1998) | 1.89 (-1.0, n=1080) | 1.93 (-1.4, n=2262) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
