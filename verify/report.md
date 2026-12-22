# Forecast check

Updated 2026-12-22T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.50 (-0.1, n=1444) | 1.03 (+0.3, n=785) | 1.52 (-1.2, n=1681) | 1.12 (-0.6, n=1324) |
| 0-24 h | 1.27 (-0.1, n=822) | 0.93 (+0.1, n=433) | 1.47 (-1.2, n=883) | 1.02 (-0.7, n=782) |
| 25-48 h | 1.68 (-0.3, n=483) | 0.99 (+0.3, n=262) | 1.53 (-1.1, n=569) | 1.22 (-0.7, n=439) |
| 49-72 h | 2.28 (+0.4, n=139) | 1.63 (+1.4, n=90) | 1.72 (-1.1, n=229) | 1.53 (+0.7, n=103) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.65 (+1.6, n=407) | 1.36 (+1.4, n=222) | 0.77 (-0.6, n=473) | 0.86 (-0.1, n=374) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.56 (-2.6, n=62) | 0.69 (-0.6, n=48) |
| Makarska | 2.29 (-2.3, n=407) | 1.09 (-0.2, n=222) | 3.26 (-3.3, n=473) | 1.75 (-1.7, n=374) |
| Hvar | 0.70 (-0.0, n=406) | 0.69 (+0.0, n=221) | 0.57 (-0.3, n=471) | 0.85 (-0.3, n=373) |
| Komiža | 1.30 (+1.0, n=170) | 1.03 (-0.2, n=90) | 1.11 (+0.9, n=202) | 1.06 (+0.3, n=155) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 28%, 0.76 mm (n=466) | caught 63%, false 27%, 0.86 mm (n=209) | caught 92%, false 46%, 0.82 mm (n=566) | caught 56%, false 42%, 0.74 mm (n=521) |
| 0-24 h | caught 37%, false 23%, 0.72 mm (n=315) | caught 64%, false 25%, 0.65 mm (n=146) | caught 92%, false 51%, 0.79 mm (n=354) | caught 61%, false 40%, 0.66 mm (n=340) |
| 25-48 h | caught 7%, false 58%, 0.84 mm (n=130) | caught 63%, false 32%, 1.33 mm (n=56) | caught 94%, false 37%, 0.91 mm (n=172) | caught 52%, false 44%, 0.88 mm (n=151) |
| 49-72 h | caught 0%, false 100%, 0.87 mm (n=21) | caught 40%, false 33%, 1.50 mm (n=7) | caught 83%, false 38%, 0.76 mm (n=40) | caught 15%, false 60%, 0.89 mm (n=30) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 30%, 1.57 mm (n=1700) | caught 52%, false 26%, 1.56 mm (n=775) | caught 87%, false 36%, 1.35 mm (n=2000) | caught 52%, false 32%, 1.45 mm (n=1870) |
| 0-24 h | caught 41%, false 23%, 1.59 mm (n=1035) | caught 52%, false 22%, 1.55 mm (n=490) | caught 85%, false 31%, 1.30 mm (n=1120) | caught 54%, false 26%, 1.44 mm (n=1100) |
| 25-48 h | caught 19%, false 50%, 1.54 mm (n=560) | caught 56%, false 32%, 1.47 mm (n=250) | caught 91%, false 37%, 1.48 mm (n=680) | caught 52%, false 40%, 1.53 mm (n=620) |
| 49-72 h | caught 14%, false 54%, 1.45 mm (n=105) | caught 28%, false 55%, 2.40 mm (n=35) | caught 86%, false 53%, 1.21 mm (n=200) | caught 28%, false 47%, 1.21 mm (n=150) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.19 (-0.0, n=407) | 2.10 (-0.2, n=222) | 2.42 (-1.6, n=473) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
