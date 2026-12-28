# Forecast check

Updated 2026-12-28T10:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.05 (-0.1, n=7736) | 1.15 (+0.1, n=3929) | 2.50 (-2.0, n=8257) | 1.64 (-1.2, n=7844) |
| 0-24 h | 1.95 (-0.2, n=2922) | 1.07 (-0.0, n=1481) | 2.28 (-1.8, n=2995) | 1.35 (-1.0, n=2878) |
| 25-48 h | 2.08 (-0.2, n=2579) | 1.13 (+0.1, n=1310) | 2.54 (-2.1, n=2665) | 1.46 (-1.0, n=2535) |
| 49-72 h | 2.16 (+0.0, n=2235) | 1.28 (+0.3, n=1138) | 2.71 (-2.2, n=2597) | 2.17 (-1.7, n=2431) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.15 (+2.1, n=2160) | 0.96 (+0.6, n=1098) | 1.65 (-1.6, n=2304) | 1.66 (-1.4, n=2193) |
| Sinj | 2.14 (-1.1, n=270) | 1.81 (-0.6, n=138) | 3.53 (-3.5, n=291) | 1.96 (-0.7, n=270) |
| Makarska | 2.96 (-2.9, n=2160) | 1.29 (-0.2, n=1098) | 4.86 (-4.9, n=2304) | 2.13 (-2.0, n=2193) |
| Hvar | 1.06 (-0.1, n=2159) | 1.04 (-0.1, n=1097) | 1.16 (-0.7, n=2302) | 1.31 (-0.8, n=2192) |
| Komiža | 1.99 (+1.5, n=987) | 1.32 (+0.0, n=498) | 1.82 (+0.8, n=1056) | 1.15 (-0.0, n=996) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4041) | caught 61%, false 42%, 0.13 mm (n=1990) | caught 90%, false 64%, 0.15 mm (n=4304) | caught 52%, false 55%, 0.12 mm (n=4243) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1516) | caught 63%, false 33%, 0.17 mm (n=746) | caught 91%, false 62%, 0.23 mm (n=1556) | caught 59%, false 48%, 0.18 mm (n=1540) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1330) | caught 61%, false 50%, 0.16 mm (n=656) | caught 93%, false 61%, 0.16 mm (n=1372) | caught 51%, false 56%, 0.13 mm (n=1351) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1195) | caught 33%, false 70%, 0.06 mm (n=588) | caught 72%, false 82%, 0.06 mm (n=1376) | caught 12%, false 92%, 0.04 mm (n=1352) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.28 mm (n=10440) | caught 44%, false 35%, 0.26 mm (n=5130) | caught 78%, false 52%, 0.28 mm (n=11145) | caught 45%, false 41%, 0.27 mm (n=10965) |
| 0-24 h | caught 38%, false 29%, 0.45 mm (n=3960) | caught 48%, false 26%, 0.40 mm (n=1950) | caught 81%, false 43%, 0.40 mm (n=4065) | caught 50%, false 31%, 0.42 mm (n=4020) |
| 25-48 h | caught 17%, false 57%, 0.27 mm (n=3480) | caught 45%, false 40%, 0.23 mm (n=1710) | caught 81%, false 53%, 0.31 mm (n=3600) | caught 45%, false 46%, 0.30 mm (n=3540) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=3000) | caught 12%, false 82%, 0.10 mm (n=1470) | caught 52%, false 79%, 0.11 mm (n=3480) | caught 16%, false 79%, 0.08 mm (n=3405) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-1.0, n=2031) | 1.92 (-1.1, n=1098) | 1.94 (-1.4, n=2304) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
