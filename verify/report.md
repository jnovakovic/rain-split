# Forecast check

Updated 2027-01-02T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.2, n=12839) | 1.17 (+0.1, n=6459) | 2.33 (-1.8, n=13599) | 1.57 (-1.2, n=13177) |
| 0-24 h | 2.00 (-0.2, n=4630) | 1.12 (+0.1, n=2303) | 2.20 (-1.6, n=4703) | 1.28 (-0.9, n=4586) |
| 25-48 h | 2.11 (-0.2, n=4287) | 1.14 (+0.1, n=2164) | 2.35 (-1.8, n=4373) | 1.41 (-1.0, n=4243) |
| 49-72 h | 2.20 (-0.1, n=3922) | 1.24 (+0.2, n=1992) | 2.45 (-1.9, n=4523) | 2.03 (-1.6, n=4348) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.15 (+2.1, n=3594) | 0.94 (+0.6, n=1809) | 1.55 (-1.5, n=3804) | 1.42 (-1.2, n=3693) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=481) | 2.23 (-0.2, n=455) |
| Makarska | 3.19 (-3.2, n=3594) | 1.36 (-0.2, n=1809) | 4.41 (-4.4, n=3804) | 2.19 (-2.1, n=3693) |
| Hvar | 1.07 (-0.1, n=3569) | 1.02 (-0.0, n=1796) | 1.19 (-0.4, n=3777) | 1.24 (-0.8, n=3667) |
| Komiža | 1.78 (+1.3, n=1633) | 1.28 (-0.2, n=818) | 1.72 (+0.7, n=1733) | 1.06 (-0.1, n=1669) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6921) | caught 66%, false 57%, 0.11 mm (n=3412) | caught 92%, false 78%, 0.18 mm (n=7304) | caught 57%, false 64%, 0.10 mm (n=7243) |
| 0-24 h | caught 41%, false 51%, 0.14 mm (n=2476) | caught 65%, false 46%, 0.14 mm (n=1208) | caught 92%, false 74%, 0.23 mm (n=2516) | caught 60%, false 51%, 0.13 mm (n=2500) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2290) | caught 67%, false 63%, 0.12 mm (n=1136) | caught 94%, false 76%, 0.19 mm (n=2332) | caught 55%, false 59%, 0.09 mm (n=2311) |
| 49-72 h | caught 53%, false 68%, 0.04 mm (n=2155) | caught 67%, false 73%, 0.06 mm (n=1068) | caught 86%, false 88%, 0.13 mm (n=2456) | caught 48%, false 86%, 0.06 mm (n=2432) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 38%, 0.20 mm (n=17640) | caught 41%, false 42%, 0.19 mm (n=8685) | caught 76%, false 59%, 0.23 mm (n=18645) | caught 46%, false 45%, 0.20 mm (n=18465) |
| 0-24 h | caught 38%, false 30%, 0.31 mm (n=6360) | caught 44%, false 31%, 0.29 mm (n=3105) | caught 79%, false 51%, 0.31 mm (n=6465) | caught 48%, false 34%, 0.29 mm (n=6420) |
| 25-48 h | caught 26%, false 45%, 0.19 mm (n=5880) | caught 41%, false 47%, 0.17 mm (n=2910) | caught 78%, false 60%, 0.25 mm (n=6000) | caught 45%, false 45%, 0.21 mm (n=5940) |
| 49-72 h | caught 32%, false 46%, 0.08 mm (n=5400) | caught 31%, false 58%, 0.09 mm (n=2670) | caught 67%, false 72%, 0.13 mm (n=6180) | caught 41%, false 62%, 0.09 mm (n=6105) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3351) | 1.81 (-0.9, n=1809) | 1.85 (-1.3, n=3804) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
