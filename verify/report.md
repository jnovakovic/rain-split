# Forecast check

Updated 2026-12-29T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=8912) | 1.17 (+0.1, n=4517) | 2.49 (-1.9, n=9465) | 1.62 (-1.2, n=9074) |
| 0-24 h | 2.02 (-0.1, n=3314) | 1.09 (+0.0, n=1677) | 2.29 (-1.7, n=3375) | 1.33 (-1.0, n=3270) |
| 25-48 h | 2.13 (-0.1, n=2971) | 1.15 (+0.1, n=1506) | 2.51 (-1.9, n=3057) | 1.45 (-1.0, n=2927) |
| 49-72 h | 2.23 (+0.1, n=2627) | 1.28 (+0.3, n=1334) | 2.69 (-2.1, n=3033) | 2.12 (-1.6, n=2877) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=2484) | 0.93 (+0.6, n=1260) | 1.73 (-1.7, n=2637) | 1.63 (-1.4, n=2532) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.0, n=329) | 2.18 (-0.3, n=307) |
| Makarska | 3.04 (-3.0, n=2484) | 1.30 (-0.1, n=1260) | 4.66 (-4.7, n=2637) | 2.09 (-2.0, n=2532) |
| Hvar | 1.08 (-0.0, n=2483) | 1.06 (-0.0, n=1259) | 1.22 (-0.5, n=2635) | 1.27 (-0.8, n=2531) |
| Komiža | 2.06 (+1.6, n=1155) | 1.37 (+0.0, n=582) | 1.95 (+0.8, n=1227) | 1.17 (-0.0, n=1172) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4689) | caught 61%, false 42%, 0.11 mm (n=2314) | caught 90%, false 64%, 0.13 mm (n=4970) | caught 52%, false 55%, 0.10 mm (n=4921) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1732) | caught 63%, false 33%, 0.15 mm (n=854) | caught 91%, false 62%, 0.20 mm (n=1766) | caught 59%, false 48%, 0.16 mm (n=1756) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1546) | caught 61%, false 50%, 0.13 mm (n=764) | caught 93%, false 61%, 0.14 mm (n=1588) | caught 51%, false 56%, 0.11 mm (n=1567) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1411) | caught 33%, false 70%, 0.05 mm (n=696) | caught 72%, false 82%, 0.05 mm (n=1616) | caught 12%, false 92%, 0.03 mm (n=1598) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12060) | caught 44%, false 35%, 0.22 mm (n=5940) | caught 78%, false 52%, 0.24 mm (n=12810) | caught 45%, false 41%, 0.24 mm (n=12660) |
| 0-24 h | caught 38%, false 29%, 0.40 mm (n=4500) | caught 48%, false 26%, 0.36 mm (n=2220) | caught 81%, false 43%, 0.36 mm (n=4590) | caught 50%, false 31%, 0.37 mm (n=4560) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4020) | caught 45%, false 40%, 0.20 mm (n=1980) | caught 81%, false 53%, 0.27 mm (n=4140) | caught 45%, false 46%, 0.26 mm (n=4080) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3540) | caught 12%, false 82%, 0.08 mm (n=1740) | caught 52%, false 79%, 0.09 mm (n=4080) | caught 16%, false 79%, 0.06 mm (n=4020) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.9, n=2328) | 1.84 (-1.1, n=1260) | 1.83 (-1.3, n=2637) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
