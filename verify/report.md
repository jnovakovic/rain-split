# Forecast check

Updated 2026-12-22T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.52 (-0.2, n=1592) | 1.03 (+0.3, n=857) | 1.51 (-1.2, n=1845) | 1.15 (-0.6, n=1460) |
| 0-24 h | 1.29 (-0.2, n=874) | 0.93 (+0.1, n=457) | 1.46 (-1.2, n=943) | 1.04 (-0.7, n=830) |
| 25-48 h | 1.68 (-0.4, n=531) | 0.97 (+0.3, n=286) | 1.52 (-1.1, n=617) | 1.24 (-0.7, n=487) |
| 49-72 h | 2.17 (+0.3, n=187) | 1.55 (+1.3, n=114) | 1.68 (-1.1, n=285) | 1.46 (+0.6, n=143) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.59 (+1.6, n=444) | 1.34 (+1.3, n=240) | 0.75 (-0.6, n=515) | 0.90 (-0.1, n=408) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.55 (-2.5, n=63) | 0.69 (-0.6, n=48) |
| Makarska | 2.34 (-2.3, n=444) | 1.08 (-0.1, n=240) | 3.23 (-3.2, n=515) | 1.70 (-1.7, n=408) |
| Hvar | 0.79 (-0.1, n=443) | 0.72 (+0.0, n=239) | 0.65 (-0.4, n=513) | 0.93 (-0.3, n=407) |
| Komiža | 1.27 (+0.9, n=207) | 0.99 (-0.1, n=108) | 1.06 (+0.8, n=239) | 1.08 (+0.2, n=189) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.79 mm (n=500) | caught 63%, false 30%, 0.83 mm (n=224) | caught 92%, false 49%, 0.81 mm (n=606) | caught 56%, false 46%, 0.77 mm (n=555) |
| 0-24 h | caught 37%, false 33%, 0.81 mm (n=328) | caught 64%, false 25%, 0.63 mm (n=152) | caught 93%, false 52%, 0.79 mm (n=370) | caught 61%, false 44%, 0.71 mm (n=352) |
| 25-48 h | caught 7%, false 69%, 0.79 mm (n=142) | caught 63%, false 39%, 1.22 mm (n=62) | caught 94%, false 41%, 0.88 mm (n=184) | caught 52%, false 49%, 0.90 mm (n=163) |
| 49-72 h | caught 0%, false 100%, 0.61 mm (n=30) | caught 40%, false 50%, 1.49 mm (n=10) | caught 83%, false 56%, 0.66 mm (n=52) | caught 15%, false 75%, 0.82 mm (n=40) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 1.52 mm (n=1870) | caught 51%, false 30%, 1.47 mm (n=850) | caught 87%, false 40%, 1.30 mm (n=2200) | caught 52%, false 36%, 1.42 mm (n=2040) |
| 0-24 h | caught 41%, false 29%, 1.60 mm (n=1100) | caught 51%, false 24%, 1.48 mm (n=520) | caught 86%, false 34%, 1.29 mm (n=1200) | caught 55%, false 30%, 1.43 mm (n=1160) |
| 25-48 h | caught 20%, false 56%, 1.48 mm (n=620) | caught 56%, false 38%, 1.38 mm (n=280) | caught 91%, false 42%, 1.40 mm (n=740) | caught 53%, false 44%, 1.50 mm (n=680) |
| 49-72 h | caught 12%, false 71%, 1.12 mm (n=150) | caught 29%, false 60%, 1.81 mm (n=50) | caught 86%, false 61%, 1.02 mm (n=260) | caught 28%, false 55%, 1.02 mm (n=200) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.18 (+0.1, n=444) | 2.02 (-0.1, n=240) | 2.31 (-1.5, n=515) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
