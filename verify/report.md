# Forecast check

Updated 2027-01-01T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11543) | 1.18 (+0.2, n=5843) | 2.38 (-1.8, n=12251) | 1.58 (-1.2, n=11828) |
| 0-24 h | 2.02 (-0.1, n=4198) | 1.13 (+0.1, n=2119) | 2.25 (-1.7, n=4274) | 1.30 (-0.9, n=4154) |
| 25-48 h | 2.12 (-0.1, n=3855) | 1.16 (+0.2, n=1948) | 2.39 (-1.8, n=3941) | 1.42 (-1.0, n=3811) |
| 49-72 h | 2.20 (+0.0, n=3490) | 1.26 (+0.3, n=1776) | 2.50 (-1.9, n=4036) | 2.03 (-1.5, n=3863) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=3234) | 0.98 (+0.7, n=1638) | 1.60 (-1.5, n=3429) | 1.46 (-1.2, n=3318) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=431) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3234) | 1.37 (-0.1, n=1638) | 4.48 (-4.5, n=3429) | 2.14 (-2.1, n=3318) |
| Hvar | 1.08 (-0.1, n=3209) | 1.01 (+0.0, n=1625) | 1.20 (-0.5, n=3402) | 1.26 (-0.8, n=3292) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1560) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 61%, 0.10 mm (n=6201) | caught 65%, false 55%, 0.11 mm (n=3070) | caught 91%, false 76%, 0.18 mm (n=6554) | caught 55%, false 63%, 0.10 mm (n=6493) |
| 0-24 h | caught 40%, false 51%, 0.16 mm (n=2236) | caught 64%, false 42%, 0.13 mm (n=1106) | caught 91%, false 71%, 0.23 mm (n=2276) | caught 60%, false 51%, 0.14 mm (n=2260) |
| 25-48 h | caught 20%, false 73%, 0.09 mm (n=2050) | caught 68%, false 59%, 0.13 mm (n=1016) | caught 94%, false 74%, 0.19 mm (n=2092) | caught 54%, false 61%, 0.10 mm (n=2071) |
| 49-72 h | caught 43%, false 75%, 0.04 mm (n=1915) | caught 59%, false 77%, 0.06 mm (n=948) | caught 84%, false 89%, 0.13 mm (n=2186) | caught 38%, false 88%, 0.06 mm (n=2162) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=15840) | caught 42%, false 39%, 0.20 mm (n=7830) | caught 78%, false 55%, 0.24 mm (n=16770) | caught 47%, false 43%, 0.21 mm (n=16590) |
| 0-24 h | caught 40%, false 28%, 0.34 mm (n=5760) | caught 45%, false 29%, 0.31 mm (n=2850) | caught 80%, false 47%, 0.32 mm (n=5865) | caught 50%, false 33%, 0.32 mm (n=5820) |
| 25-48 h | caught 26%, false 46%, 0.21 mm (n=5280) | caught 43%, false 42%, 0.18 mm (n=2610) | caught 80%, false 55%, 0.26 mm (n=5400) | caught 47%, false 45%, 0.22 mm (n=5340) |
| 49-72 h | caught 32%, false 44%, 0.08 mm (n=4800) | caught 32%, false 58%, 0.10 mm (n=2370) | caught 69%, false 70%, 0.13 mm (n=5505) | caught 41%, false 59%, 0.08 mm (n=5430) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=3021) | 1.83 (-0.9, n=1638) | 1.87 (-1.3, n=3429) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
