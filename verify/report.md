# Forecast check

Updated 2026-12-23T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.77 (-0.4, n=2192) | 1.06 (+0.3, n=1157) | 1.74 (-1.4, n=2463) | 1.38 (-0.9, n=2079) |
| 0-24 h | 1.50 (-0.3, n=1074) | 0.95 (+0.0, n=557) | 1.60 (-1.3, n=1138) | 1.20 (-0.9, n=1030) |
| 25-48 h | 1.88 (-0.6, n=731) | 0.97 (+0.2, n=386) | 1.76 (-1.4, n=817) | 1.41 (-1.0, n=687) |
| 49-72 h | 2.29 (-0.2, n=387) | 1.52 (+0.9, n=214) | 2.05 (-1.5, n=508) | 1.82 (-0.9, n=362) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.68 (+1.6, n=612) | 1.30 (+1.3, n=324) | 0.85 (-0.8, n=687) | 0.99 (-0.4, n=582) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=88) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=612) | 1.09 (-0.2, n=324) | 3.58 (-3.6, n=687) | 2.02 (-2.0, n=582) |
| Hvar | 0.89 (-0.3, n=611) | 0.80 (+0.0, n=323) | 0.80 (-0.5, n=685) | 1.22 (-0.8, n=581) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.40 (+0.6, n=316) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.49 mm (n=945) | caught 61%, false 39%, 0.59 mm (n=442) | caught 90%, false 64%, 0.60 mm (n=1070) | caught 52%, false 55%, 0.50 mm (n=1021) |
| 0-24 h | caught 36%, false 44%, 0.61 mm (n=484) | caught 63%, false 30%, 0.55 mm (n=230) | caught 91%, false 61%, 0.67 mm (n=518) | caught 59%, false 48%, 0.55 mm (n=508) |
| 25-48 h | caught 10%, false 72%, 0.47 mm (n=298) | caught 61%, false 49%, 0.72 mm (n=140) | caught 93%, false 60%, 0.63 mm (n=340) | caught 51%, false 56%, 0.56 mm (n=319) |
| 49-72 h | caught 11%, false 60%, 0.15 mm (n=163) | caught 33%, false 70%, 0.45 mm (n=72) | caught 72%, false 82%, 0.40 mm (n=212) | caught 12%, false 91%, 0.27 mm (n=194) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.06 mm (n=2700) | caught 50%, false 33%, 1.01 mm (n=1260) | caught 87%, false 50%, 0.99 mm (n=3060) | caught 51%, false 39%, 1.00 mm (n=2910) |
| 0-24 h | caught 41%, false 29%, 1.28 mm (n=1380) | caught 51%, false 25%, 1.17 mm (n=660) | caught 85%, false 41%, 1.09 mm (n=1470) | caught 54%, false 30%, 1.16 mm (n=1440) |
| 25-48 h | caught 19%, false 57%, 1.02 mm (n=900) | caught 54%, false 39%, 0.92 mm (n=420) | caught 90%, false 52%, 1.07 mm (n=1020) | caught 51%, false 45%, 1.07 mm (n=960) |
| 49-72 h | caught 10%, false 79%, 0.43 mm (n=420) | caught 25%, false 76%, 0.61 mm (n=180) | caught 82%, false 76%, 0.57 mm (n=570) | caught 28%, false 76%, 0.44 mm (n=510) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (+0.1, n=606) | 1.77 (+0.0, n=324) | 1.93 (-1.1, n=687) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
