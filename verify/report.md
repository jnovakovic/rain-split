# Forecast check

Updated 2026-12-31T21:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=11303) | 1.18 (+0.2, n=5723) | 2.37 (-1.8, n=11970) | 1.58 (-1.1, n=11579) |
| 0-24 h | 2.04 (-0.1, n=4118) | 1.12 (+0.1, n=2079) | 2.25 (-1.7, n=4164) | 1.30 (-0.9, n=4074) |
| 25-48 h | 2.13 (-0.1, n=3775) | 1.16 (+0.2, n=1908) | 2.39 (-1.8, n=3861) | 1.42 (-1.0, n=3731) |
| 49-72 h | 2.21 (+0.0, n=3410) | 1.26 (+0.3, n=1736) | 2.50 (-1.9, n=3945) | 2.03 (-1.5, n=3774) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.27 (+2.3, n=3150) | 0.98 (+0.7, n=1596) | 1.60 (-1.5, n=3334) | 1.48 (-1.2, n=3231) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=428) | 2.29 (-0.0, n=405) |
| Makarska | 3.10 (-3.1, n=3150) | 1.36 (-0.1, n=1596) | 4.47 (-4.5, n=3334) | 2.12 (-2.0, n=3231) |
| Hvar | 1.09 (-0.1, n=3137) | 1.01 (+0.0, n=1589) | 1.20 (-0.5, n=3320) | 1.27 (-0.8, n=3217) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.77 (+0.7, n=1554) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 64%, 0.08 mm (n=6033) | caught 61%, false 50%, 0.09 mm (n=2986) | caught 90%, false 76%, 0.13 mm (n=6364) | caught 51%, false 63%, 0.09 mm (n=6319) |
| 0-24 h | caught 37%, false 50%, 0.14 mm (n=2180) | caught 63%, false 36%, 0.12 mm (n=1078) | caught 91%, false 69%, 0.18 mm (n=2206) | caught 57%, false 50%, 0.13 mm (n=2204) |
| 25-48 h | caught 11%, false 81%, 0.07 mm (n=1994) | caught 63%, false 56%, 0.11 mm (n=988) | caught 93%, false 73%, 0.13 mm (n=2036) | caught 49%, false 61%, 0.09 mm (n=2015) |
| 49-72 h | caught 17%, false 89%, 0.02 mm (n=1859) | caught 36%, false 83%, 0.04 mm (n=920) | caught 76%, false 91%, 0.07 mm (n=2122) | caught 14%, false 96%, 0.03 mm (n=2100) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 43%, 0.20 mm (n=15420) | caught 36%, false 41%, 0.18 mm (n=7620) | caught 75%, false 58%, 0.21 mm (n=16295) | caught 43%, false 48%, 0.20 mm (n=16155) |
| 0-24 h | caught 37%, false 31%, 0.32 mm (n=5620) | caught 43%, false 28%, 0.29 mm (n=2780) | caught 79%, false 48%, 0.30 mm (n=5690) | caught 48%, false 36%, 0.30 mm (n=5680) |
| 25-48 h | caught 20%, false 57%, 0.19 mm (n=5140) | caught 36%, false 45%, 0.16 mm (n=2540) | caught 77%, false 58%, 0.23 mm (n=5260) | caught 42%, false 51%, 0.21 mm (n=5200) |
| 49-72 h | caught 19%, false 64%, 0.05 mm (n=4660) | caught 10%, false 84%, 0.07 mm (n=2300) | caught 56%, false 79%, 0.09 mm (n=5345) | caught 27%, false 75%, 0.06 mm (n=5275) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2944) | 1.82 (-0.9, n=1596) | 1.85 (-1.3, n=3334) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
