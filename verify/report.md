# Forecast check

Updated 2027-01-01T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=12215) | 1.17 (+0.1, n=6179) | 2.35 (-1.8, n=12934) | 1.57 (-1.1, n=12533) |
| 0-24 h | 2.02 (-0.2, n=4422) | 1.13 (+0.1, n=2231) | 2.22 (-1.7, n=4486) | 1.29 (-0.9, n=4378) |
| 25-48 h | 2.11 (-0.2, n=4079) | 1.15 (+0.1, n=2060) | 2.36 (-1.8, n=4165) | 1.41 (-1.0, n=4035) |
| 49-72 h | 2.19 (-0.0, n=3714) | 1.24 (+0.2, n=1888) | 2.46 (-1.8, n=4283) | 2.01 (-1.5, n=4120) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=3414) | 0.96 (+0.7, n=1728) | 1.56 (-1.5, n=3612) | 1.44 (-1.2, n=3507) |
| Sinj | 2.38 (-0.6, n=425) | 2.13 (+0.1, n=216) | 3.37 (-2.5, n=455) | 2.25 (-0.1, n=430) |
| Makarska | 3.13 (-3.1, n=3414) | 1.36 (-0.1, n=1728) | 4.40 (-4.4, n=3612) | 2.15 (-2.1, n=3507) |
| Hvar | 1.08 (-0.1, n=3389) | 1.02 (+0.0, n=1715) | 1.21 (-0.4, n=3585) | 1.24 (-0.8, n=3481) |
| Komiža | 1.82 (+1.4, n=1573) | 1.28 (-0.1, n=792) | 1.75 (+0.7, n=1670) | 1.08 (-0.1, n=1608) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6561) | caught 66%, false 54%, 0.11 mm (n=3250) | caught 92%, false 76%, 0.18 mm (n=6920) | caught 57%, false 62%, 0.10 mm (n=6871) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2356) | caught 65%, false 42%, 0.14 mm (n=1166) | caught 92%, false 70%, 0.23 mm (n=2390) | caught 60%, false 51%, 0.14 mm (n=2380) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2170) | caught 67%, false 58%, 0.13 mm (n=1076) | caught 94%, false 73%, 0.19 mm (n=2212) | caught 55%, false 59%, 0.10 mm (n=2191) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2035) | caught 67%, false 73%, 0.06 mm (n=1008) | caught 86%, false 87%, 0.13 mm (n=2318) | caught 48%, false 84%, 0.07 mm (n=2300) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=16740) | caught 41%, false 39%, 0.20 mm (n=8280) | caught 76%, false 55%, 0.24 mm (n=17685) | caught 46%, false 43%, 0.21 mm (n=17535) |
| 0-24 h | caught 38%, false 29%, 0.33 mm (n=6060) | caught 44%, false 29%, 0.30 mm (n=3000) | caught 79%, false 46%, 0.32 mm (n=6150) | caught 49%, false 33%, 0.31 mm (n=6120) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5580) | caught 41%, false 42%, 0.18 mm (n=2760) | caught 79%, false 55%, 0.26 mm (n=5700) | caught 46%, false 45%, 0.22 mm (n=5640) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=5100) | caught 31%, false 57%, 0.10 mm (n=2520) | caught 68%, false 69%, 0.13 mm (n=5835) | caught 42%, false 59%, 0.09 mm (n=5775) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.6, n=3186) | 1.80 (-0.9, n=1728) | 1.84 (-1.3, n=3612) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
