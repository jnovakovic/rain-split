# Forecast check

Updated 2027-01-02T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.2, n=12599) | 1.16 (+0.1, n=6359) | 2.34 (-1.8, n=13347) | 1.57 (-1.2, n=12929) |
| 0-24 h | 2.02 (-0.2, n=4550) | 1.12 (+0.1, n=2283) | 2.21 (-1.6, n=4623) | 1.29 (-0.9, n=4506) |
| 25-48 h | 2.12 (-0.2, n=4207) | 1.15 (+0.1, n=2124) | 2.36 (-1.8, n=4293) | 1.41 (-1.0, n=4163) |
| 49-72 h | 2.21 (-0.1, n=3842) | 1.24 (+0.2, n=1952) | 2.46 (-1.9, n=4431) | 2.03 (-1.6, n=4260) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.1, n=3534) | 0.95 (+0.7, n=1784) | 1.56 (-1.5, n=3740) | 1.43 (-1.2, n=3631) |
| Sinj | 2.32 (-0.6, n=437) | 2.13 (+0.2, n=222) | 3.29 (-2.4, n=469) | 2.22 (-0.1, n=442) |
| Makarska | 3.18 (-3.1, n=3534) | 1.35 (-0.1, n=1784) | 4.41 (-4.4, n=3740) | 2.18 (-2.1, n=3631) |
| Hvar | 1.08 (-0.1, n=3509) | 1.02 (-0.0, n=1771) | 1.19 (-0.4, n=3713) | 1.25 (-0.8, n=3605) |
| Komiža | 1.82 (+1.4, n=1585) | 1.28 (-0.1, n=798) | 1.76 (+0.7, n=1685) | 1.07 (-0.1, n=1620) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6801) | caught 66%, false 55%, 0.11 mm (n=3362) | caught 92%, false 77%, 0.18 mm (n=7176) | caught 57%, false 63%, 0.10 mm (n=7119) |
| 0-24 h | caught 41%, false 50%, 0.14 mm (n=2436) | caught 65%, false 43%, 0.14 mm (n=1198) | caught 92%, false 72%, 0.23 mm (n=2474) | caught 60%, false 51%, 0.13 mm (n=2460) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2250) | caught 67%, false 60%, 0.12 mm (n=1116) | caught 94%, false 75%, 0.19 mm (n=2292) | caught 55%, false 59%, 0.10 mm (n=2271) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2115) | caught 67%, false 73%, 0.06 mm (n=1048) | caught 86%, false 87%, 0.13 mm (n=2410) | caught 48%, false 85%, 0.06 mm (n=2388) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.20 mm (n=17340) | caught 41%, false 39%, 0.19 mm (n=8560) | caught 76%, false 57%, 0.23 mm (n=18325) | caught 46%, false 44%, 0.20 mm (n=18155) |
| 0-24 h | caught 38%, false 30%, 0.32 mm (n=6260) | caught 44%, false 29%, 0.30 mm (n=3080) | caught 79%, false 49%, 0.31 mm (n=6360) | caught 49%, false 34%, 0.30 mm (n=6320) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5780) | caught 41%, false 43%, 0.17 mm (n=2860) | caught 79%, false 58%, 0.25 mm (n=5900) | caught 46%, false 45%, 0.21 mm (n=5840) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5300) | caught 31%, false 57%, 0.09 mm (n=2620) | caught 68%, false 70%, 0.13 mm (n=6065) | caught 42%, false 60%, 0.09 mm (n=5995) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3296) | 1.78 (-0.9, n=1784) | 1.81 (-1.2, n=3740) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
