# Forecast check

Updated 2027-01-01T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=12347) | 1.17 (+0.1, n=6245) | 2.34 (-1.8, n=13087) | 1.57 (-1.1, n=12665) |
| 0-24 h | 2.02 (-0.2, n=4466) | 1.13 (+0.1, n=2253) | 2.22 (-1.6, n=4540) | 1.29 (-0.9, n=4422) |
| 25-48 h | 2.12 (-0.2, n=4123) | 1.15 (+0.1, n=2082) | 2.36 (-1.8, n=4209) | 1.41 (-1.0, n=4079) |
| 49-72 h | 2.20 (-0.0, n=3758) | 1.24 (+0.2, n=1910) | 2.46 (-1.8, n=4338) | 2.02 (-1.5, n=4164) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=3450) | 0.96 (+0.7, n=1746) | 1.56 (-1.5, n=3654) | 1.44 (-1.2, n=3543) |
| Sinj | 2.32 (-0.6, n=437) | 2.13 (+0.2, n=222) | 3.30 (-2.4, n=468) | 2.22 (-0.1, n=442) |
| Makarska | 3.14 (-3.1, n=3450) | 1.35 (-0.1, n=1746) | 4.40 (-4.4, n=3654) | 2.16 (-2.1, n=3543) |
| Hvar | 1.09 (-0.1, n=3425) | 1.02 (+0.0, n=1733) | 1.21 (-0.4, n=3627) | 1.25 (-0.8, n=3517) |
| Komiža | 1.82 (+1.4, n=1585) | 1.28 (-0.1, n=798) | 1.76 (+0.7, n=1684) | 1.07 (-0.1, n=1620) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6633) | caught 66%, false 54%, 0.11 mm (n=3286) | caught 92%, false 76%, 0.18 mm (n=7004) | caught 57%, false 62%, 0.10 mm (n=6943) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2380) | caught 65%, false 42%, 0.14 mm (n=1178) | caught 92%, false 71%, 0.23 mm (n=2420) | caught 60%, false 51%, 0.13 mm (n=2404) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2194) | caught 67%, false 59%, 0.12 mm (n=1088) | caught 94%, false 73%, 0.19 mm (n=2236) | caught 55%, false 59%, 0.10 mm (n=2215) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2059) | caught 67%, false 73%, 0.06 mm (n=1020) | caught 86%, false 87%, 0.13 mm (n=2348) | caught 48%, false 84%, 0.06 mm (n=2324) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.21 mm (n=16920) | caught 41%, false 39%, 0.20 mm (n=8370) | caught 76%, false 56%, 0.23 mm (n=17895) | caught 46%, false 43%, 0.20 mm (n=17715) |
| 0-24 h | caught 38%, false 29%, 0.32 mm (n=6120) | caught 44%, false 29%, 0.30 mm (n=3030) | caught 79%, false 47%, 0.32 mm (n=6225) | caught 49%, false 33%, 0.30 mm (n=6180) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5640) | caught 41%, false 42%, 0.18 mm (n=2790) | caught 79%, false 56%, 0.26 mm (n=5760) | caught 46%, false 45%, 0.22 mm (n=5700) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5160) | caught 31%, false 57%, 0.10 mm (n=2550) | caught 68%, false 69%, 0.13 mm (n=5910) | caught 42%, false 59%, 0.09 mm (n=5835) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3219) | 1.79 (-0.9, n=1746) | 1.83 (-1.3, n=3654) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
