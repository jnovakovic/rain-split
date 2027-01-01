# Forecast check

Updated 2027-01-01T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=12167) | 1.17 (+0.1, n=6155) | 2.34 (-1.8, n=12890) | 1.57 (-1.1, n=12481) |
| 0-24 h | 2.01 (-0.2, n=4406) | 1.13 (+0.1, n=2223) | 2.22 (-1.7, n=4474) | 1.29 (-0.9, n=4362) |
| 25-48 h | 2.11 (-0.2, n=4063) | 1.15 (+0.1, n=2052) | 2.36 (-1.8, n=4149) | 1.41 (-1.0, n=4019) |
| 49-72 h | 2.19 (-0.0, n=3698) | 1.24 (+0.2, n=1880) | 2.46 (-1.9, n=4267) | 2.01 (-1.5, n=4100) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=3402) | 0.97 (+0.7, n=1722) | 1.57 (-1.5, n=3601) | 1.45 (-1.2, n=3494) |
| Sinj | 2.38 (-0.6, n=425) | 2.13 (+0.1, n=216) | 3.37 (-2.5, n=455) | 2.25 (-0.1, n=430) |
| Makarska | 3.12 (-3.1, n=3402) | 1.36 (-0.1, n=1722) | 4.41 (-4.4, n=3601) | 2.15 (-2.1, n=3494) |
| Hvar | 1.07 (-0.1, n=3377) | 1.01 (+0.0, n=1709) | 1.20 (-0.4, n=3574) | 1.24 (-0.8, n=3468) |
| Komiža | 1.81 (+1.4, n=1561) | 1.29 (-0.2, n=786) | 1.74 (+0.7, n=1659) | 1.07 (-0.1, n=1595) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6537) | caught 66%, false 54%, 0.11 mm (n=3238) | caught 92%, false 76%, 0.18 mm (n=6898) | caught 57%, false 62%, 0.10 mm (n=6845) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2348) | caught 65%, false 42%, 0.14 mm (n=1162) | caught 92%, false 70%, 0.23 mm (n=2384) | caught 60%, false 51%, 0.14 mm (n=2372) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2162) | caught 67%, false 58%, 0.13 mm (n=1072) | caught 94%, false 73%, 0.19 mm (n=2204) | caught 55%, false 59%, 0.10 mm (n=2183) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2027) | caught 67%, false 73%, 0.06 mm (n=1004) | caught 86%, false 87%, 0.13 mm (n=2310) | caught 48%, false 84%, 0.07 mm (n=2290) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=16680) | caught 41%, false 39%, 0.20 mm (n=8250) | caught 76%, false 55%, 0.24 mm (n=17630) | caught 46%, false 43%, 0.21 mm (n=17470) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=6040) | caught 44%, false 29%, 0.31 mm (n=2990) | caught 79%, false 46%, 0.32 mm (n=6135) | caught 49%, false 33%, 0.31 mm (n=6100) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5560) | caught 41%, false 42%, 0.18 mm (n=2750) | caught 79%, false 55%, 0.26 mm (n=5680) | caught 46%, false 45%, 0.22 mm (n=5620) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=5080) | caught 31%, false 57%, 0.10 mm (n=2510) | caught 68%, false 69%, 0.13 mm (n=5815) | caught 42%, false 59%, 0.09 mm (n=5750) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.6, n=3175) | 1.79 (-0.9, n=1722) | 1.84 (-1.3, n=3601) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
