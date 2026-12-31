# Forecast check

Updated 2026-12-31T16:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.14 (-0.1, n=11075) | 1.18 (+0.2, n=5609) | 2.38 (-1.8, n=11761) | 1.58 (-1.1, n=11341) |
| 0-24 h | 2.06 (-0.1, n=4042) | 1.12 (+0.1, n=2041) | 2.25 (-1.7, n=4116) | 1.30 (-0.9, n=3998) |
| 25-48 h | 2.16 (-0.1, n=3699) | 1.16 (+0.2, n=1870) | 2.40 (-1.8, n=3785) | 1.42 (-1.0, n=3655) |
| 49-72 h | 2.23 (+0.1, n=3334) | 1.26 (+0.3, n=1698) | 2.51 (-1.9, n=3860) | 2.03 (-1.5, n=3688) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.29 (+2.3, n=3090) | 0.98 (+0.7, n=1566) | 1.61 (-1.5, n=3279) | 1.48 (-1.2, n=3168) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.12 (-3.1, n=3090) | 1.35 (-0.0, n=1566) | 4.47 (-4.5, n=3279) | 2.10 (-2.0, n=3168) |
| Hvar | 1.10 (-0.1, n=3077) | 1.02 (+0.0, n=1559) | 1.21 (-0.5, n=3265) | 1.28 (-0.8, n=3154) |
| Komiža | 1.90 (+1.5, n=1429) | 1.29 (-0.1, n=720) | 1.80 (+0.7, n=1521) | 1.10 (-0.0, n=1458) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 58%, 0.08 mm (n=5913) | caught 61%, false 48%, 0.09 mm (n=2926) | caught 90%, false 73%, 0.12 mm (n=6254) | caught 51%, false 60%, 0.09 mm (n=6193) |
| 0-24 h | caught 37%, false 47%, 0.14 mm (n=2140) | caught 63%, false 35%, 0.12 mm (n=1058) | caught 91%, false 67%, 0.18 mm (n=2180) | caught 57%, false 49%, 0.13 mm (n=2164) |
| 25-48 h | caught 11%, false 75%, 0.07 mm (n=1954) | caught 63%, false 56%, 0.11 mm (n=968) | caught 93%, false 70%, 0.13 mm (n=1996) | caught 49%, false 59%, 0.09 mm (n=1975) |
| 49-72 h | caught 17%, false 85%, 0.02 mm (n=1819) | caught 36%, false 80%, 0.04 mm (n=900) | caught 76%, false 90%, 0.06 mm (n=2078) | caught 14%, false 94%, 0.03 mm (n=2054) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 46%, 0.20 mm (n=15120) | caught 38%, false 40%, 0.18 mm (n=7470) | caught 73%, false 59%, 0.21 mm (n=16020) | caught 41%, false 49%, 0.20 mm (n=15840) |
| 0-24 h | caught 36%, false 32%, 0.33 mm (n=5520) | caught 44%, false 27%, 0.29 mm (n=2730) | caught 78%, false 48%, 0.30 mm (n=5625) | caught 48%, false 36%, 0.31 mm (n=5580) |
| 25-48 h | caught 15%, false 64%, 0.19 mm (n=5040) | caught 39%, false 46%, 0.17 mm (n=2490) | caught 76%, false 59%, 0.23 mm (n=5160) | caught 41%, false 53%, 0.21 mm (n=5100) |
| 49-72 h | caught 8%, false 82%, 0.05 mm (n=4560) | caught 10%, false 84%, 0.07 mm (n=2250) | caught 49%, false 82%, 0.09 mm (n=5235) | caught 18%, false 82%, 0.06 mm (n=5160) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.6, n=2889) | 1.80 (-0.9, n=1566) | 1.83 (-1.3, n=3279) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
