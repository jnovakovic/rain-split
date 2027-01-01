# Forecast check

Updated 2027-01-01T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11435) | 1.17 (+0.2, n=5789) | 2.38 (-1.8, n=12123) | 1.58 (-1.2, n=11720) |
| 0-24 h | 2.03 (-0.1, n=4162) | 1.12 (+0.1, n=2101) | 2.25 (-1.7, n=4227) | 1.30 (-0.9, n=4118) |
| 25-48 h | 2.12 (-0.1, n=3819) | 1.16 (+0.2, n=1930) | 2.40 (-1.8, n=3905) | 1.42 (-1.0, n=3775) |
| 49-72 h | 2.20 (+0.0, n=3454) | 1.26 (+0.3, n=1758) | 2.50 (-1.9, n=3991) | 2.03 (-1.6, n=3827) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.25 (+2.2, n=3198) | 0.97 (+0.7, n=1620) | 1.61 (-1.5, n=3387) | 1.47 (-1.2, n=3282) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=430) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3198) | 1.36 (-0.1, n=1620) | 4.48 (-4.5, n=3387) | 2.14 (-2.1, n=3282) |
| Hvar | 1.08 (-0.1, n=3173) | 1.01 (+0.0, n=1607) | 1.20 (-0.5, n=3361) | 1.26 (-0.8, n=3256) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1558) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 67%, 0.08 mm (n=6129) | caught 61%, false 57%, 0.10 mm (n=3034) | caught 90%, false 78%, 0.16 mm (n=6470) | caught 51%, false 65%, 0.09 mm (n=6421) |
| 0-24 h | caught 37%, false 53%, 0.14 mm (n=2212) | caught 63%, false 42%, 0.12 mm (n=1094) | caught 91%, false 71%, 0.20 mm (n=2246) | caught 57%, false 51%, 0.13 mm (n=2236) |
| 25-48 h | caught 11%, false 83%, 0.07 mm (n=2026) | caught 63%, false 62%, 0.11 mm (n=1004) | caught 93%, false 75%, 0.17 mm (n=2068) | caught 49%, false 62%, 0.09 mm (n=2047) |
| 49-72 h | caught 17%, false 90%, 0.02 mm (n=1891) | caught 36%, false 88%, 0.04 mm (n=936) | caught 76%, false 92%, 0.11 mm (n=2156) | caught 14%, false 96%, 0.05 mm (n=2138) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 39%, 0.20 mm (n=15660) | caught 39%, false 40%, 0.19 mm (n=7740) | caught 76%, false 57%, 0.23 mm (n=16560) | caught 44%, false 46%, 0.20 mm (n=16410) |
| 0-24 h | caught 38%, false 29%, 0.33 mm (n=5700) | caught 44%, false 29%, 0.29 mm (n=2820) | caught 80%, false 48%, 0.31 mm (n=5790) | caught 48%, false 34%, 0.31 mm (n=5760) |
| 25-48 h | caught 23%, false 50%, 0.20 mm (n=5220) | caught 38%, false 45%, 0.17 mm (n=2580) | caught 79%, false 56%, 0.25 mm (n=5340) | caught 43%, false 48%, 0.21 mm (n=5280) |
| 49-72 h | caught 23%, false 53%, 0.06 mm (n=4740) | caught 23%, false 67%, 0.08 mm (n=2340) | caught 63%, false 75%, 0.11 mm (n=5430) | caught 33%, false 66%, 0.07 mm (n=5370) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2988) | 1.82 (-0.9, n=1620) | 1.86 (-1.3, n=3387) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
