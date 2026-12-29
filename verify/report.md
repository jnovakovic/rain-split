# Forecast check

Updated 2026-12-29T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.13 (-0.1, n=8816) | 1.16 (+0.1, n=4469) | 2.50 (-1.9, n=9377) | 1.63 (-1.2, n=8970) |
| 0-24 h | 2.03 (-0.1, n=3282) | 1.09 (+0.0, n=1661) | 2.29 (-1.7, n=3351) | 1.33 (-1.0, n=3238) |
| 25-48 h | 2.15 (-0.1, n=2939) | 1.14 (+0.1, n=1490) | 2.52 (-2.0, n=3025) | 1.46 (-1.0, n=2895) |
| 49-72 h | 2.25 (+0.1, n=2595) | 1.28 (+0.3, n=1318) | 2.70 (-2.1, n=3001) | 2.14 (-1.6, n=2837) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.25 (+2.2, n=2460) | 0.92 (+0.6, n=1248) | 1.74 (-1.7, n=2615) | 1.64 (-1.4, n=2506) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.0, n=329) | 2.18 (-0.3, n=307) |
| Makarska | 3.06 (-3.0, n=2460) | 1.30 (-0.1, n=1248) | 4.68 (-4.7, n=2615) | 2.10 (-2.0, n=2506) |
| Hvar | 1.09 (-0.0, n=2459) | 1.07 (-0.0, n=1247) | 1.21 (-0.5, n=2613) | 1.28 (-0.8, n=2505) |
| Komiža | 2.08 (+1.6, n=1131) | 1.36 (+0.1, n=570) | 1.93 (+0.9, n=1205) | 1.18 (+0.0, n=1146) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4641) | caught 61%, false 42%, 0.12 mm (n=2290) | caught 90%, false 64%, 0.13 mm (n=4926) | caught 52%, false 55%, 0.11 mm (n=4869) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1716) | caught 63%, false 33%, 0.15 mm (n=846) | caught 91%, false 62%, 0.20 mm (n=1754) | caught 59%, false 48%, 0.16 mm (n=1740) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1530) | caught 61%, false 50%, 0.14 mm (n=756) | caught 93%, false 61%, 0.14 mm (n=1572) | caught 51%, false 56%, 0.12 mm (n=1551) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1395) | caught 33%, false 70%, 0.05 mm (n=688) | caught 72%, false 82%, 0.05 mm (n=1600) | caught 12%, false 92%, 0.03 mm (n=1578) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11940) | caught 44%, false 35%, 0.23 mm (n=5880) | caught 78%, false 52%, 0.25 mm (n=12700) | caught 45%, false 41%, 0.24 mm (n=12530) |
| 0-24 h | caught 38%, false 29%, 0.40 mm (n=4460) | caught 48%, false 26%, 0.36 mm (n=2200) | caught 81%, false 43%, 0.36 mm (n=4560) | caught 50%, false 31%, 0.37 mm (n=4520) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=3980) | caught 45%, false 40%, 0.21 mm (n=1960) | caught 81%, false 53%, 0.27 mm (n=4100) | caught 45%, false 46%, 0.26 mm (n=4040) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3500) | caught 12%, false 82%, 0.08 mm (n=1720) | caught 52%, false 79%, 0.09 mm (n=4040) | caught 16%, false 79%, 0.07 mm (n=3970) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-1.0, n=2306) | 1.85 (-1.1, n=1248) | 1.84 (-1.3, n=2615) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
