# Forecast check

Updated 2027-01-01T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11507) | 1.18 (+0.2, n=5825) | 2.38 (-1.8, n=12215) | 1.58 (-1.2, n=11792) |
| 0-24 h | 2.02 (-0.1, n=4186) | 1.13 (+0.1, n=2113) | 2.25 (-1.7, n=4265) | 1.30 (-0.9, n=4142) |
| 25-48 h | 2.12 (-0.1, n=3843) | 1.16 (+0.1, n=1942) | 2.40 (-1.8, n=3929) | 1.42 (-1.0, n=3799) |
| 49-72 h | 2.20 (+0.0, n=3478) | 1.26 (+0.3, n=1770) | 2.50 (-1.9, n=4021) | 2.04 (-1.6, n=3851) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=3222) | 0.98 (+0.7, n=1632) | 1.60 (-1.5, n=3417) | 1.47 (-1.2, n=3306) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=431) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3222) | 1.37 (-0.1, n=1632) | 4.49 (-4.5, n=3417) | 2.15 (-2.1, n=3306) |
| Hvar | 1.08 (-0.1, n=3197) | 1.01 (+0.0, n=1619) | 1.20 (-0.5, n=3390) | 1.26 (-0.8, n=3280) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1560) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 32%, false 64%, 0.09 mm (n=6177) | caught 64%, false 55%, 0.10 mm (n=3058) | caught 91%, false 77%, 0.18 mm (n=6530) | caught 54%, false 64%, 0.10 mm (n=6469) |
| 0-24 h | caught 39%, false 52%, 0.14 mm (n=2228) | caught 65%, false 42%, 0.13 mm (n=1102) | caught 91%, false 71%, 0.22 mm (n=2270) | caught 59%, false 51%, 0.14 mm (n=2252) |
| 25-48 h | caught 17%, false 77%, 0.09 mm (n=2042) | caught 67%, false 60%, 0.12 mm (n=1012) | caught 93%, false 74%, 0.18 mm (n=2084) | caught 52%, false 61%, 0.10 mm (n=2063) |
| 49-72 h | caught 35%, false 79%, 0.03 mm (n=1907) | caught 53%, false 79%, 0.05 mm (n=944) | caught 82%, false 90%, 0.13 mm (n=2176) | caught 31%, false 91%, 0.06 mm (n=2154) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=15780) | caught 42%, false 39%, 0.20 mm (n=7800) | caught 78%, false 56%, 0.24 mm (n=16710) | caught 46%, false 43%, 0.21 mm (n=16530) |
| 0-24 h | caught 40%, false 28%, 0.33 mm (n=5740) | caught 45%, false 28%, 0.31 mm (n=2840) | caught 80%, false 47%, 0.32 mm (n=5850) | caught 49%, false 33%, 0.32 mm (n=5800) |
| 25-48 h | caught 26%, false 47%, 0.21 mm (n=5260) | caught 42%, false 42%, 0.18 mm (n=2600) | caught 80%, false 55%, 0.26 mm (n=5380) | caught 46%, false 46%, 0.22 mm (n=5320) |
| 49-72 h | caught 30%, false 45%, 0.07 mm (n=4780) | caught 30%, false 60%, 0.09 mm (n=2360) | caught 68%, false 71%, 0.13 mm (n=5480) | caught 39%, false 61%, 0.08 mm (n=5410) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=3010) | 1.83 (-0.9, n=1632) | 1.88 (-1.3, n=3417) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
