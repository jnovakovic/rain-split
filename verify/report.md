# Forecast check

Updated 2026-12-21T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.28 (-0.2, n=970) | 0.93 (-0.1, n=536) | 1.50 (-1.2, n=1165) | 1.10 (-0.9, n=871) |
| 0-24 h | 1.13 (-0.1, n=646) | 0.91 (-0.2, n=343) | 1.49 (-1.3, n=710) | 1.02 (-0.9, n=602) |
| 25-48 h | 1.56 (-0.5, n=303) | 0.95 (-0.0, n=172) | 1.49 (-1.1, n=389) | 1.26 (-1.1, n=259) |
| 49-72 h | 2.18 (-0.9, n=21) | 1.06 (+0.2, n=21) | 1.61 (-1.1, n=66) | 1.40 (-1.0, n=10) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.43 (+1.4, n=270) | 1.29 (+1.3, n=150) | 0.66 (-0.5, n=324) | 0.71 (-0.6, n=243) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 2.09 (-2.1, n=270) | 0.97 (-0.8, n=150) | 3.50 (-3.5, n=324) | 2.05 (-2.1, n=243) |
| Hvar | 0.55 (-0.2, n=269) | 0.54 (-0.4, n=149) | 0.53 (-0.4, n=322) | 0.67 (-0.5, n=242) |
| Komiža | 0.82 (+0.4, n=128) | 0.95 (-0.7, n=68) | 0.81 (+0.5, n=156) | 0.88 (-0.2, n=115) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 23%, 0.68 mm (n=342) | caught 63%, false 28%, 0.69 mm (n=150) | caught 93%, false 47%, 0.86 mm (n=430) | caught 61%, false 38%, 0.68 mm (n=390) |
| 0-24 h | caught 37%, false 22%, 0.69 mm (n=264) | caught 62%, false 27%, 0.64 mm (n=120) | caught 94%, false 52%, 0.82 mm (n=304) | caught 60%, false 42%, 0.66 mm (n=288) |
| 25-48 h | caught 6%, false 40%, 0.64 mm (n=78) | caught 65%, false 32%, 0.90 mm (n=30) | caught 92%, false 34%, 0.99 mm (n=120) | caught 62%, false 28%, 0.77 mm (n=99) |
| 49-72 h | – | – | caught 100%, false 50%, 0.53 mm (n=6) | caught –, false –, 0.00 mm (n=3) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 17%, 1.62 mm (n=1080) | caught 58%, false 19%, 1.56 mm (n=480) | caught 87%, false 27%, 1.43 mm (n=1320) | caught 57%, false 22%, 1.51 mm (n=1215) |
| 0-24 h | caught 40%, false 15%, 1.62 mm (n=780) | caught 54%, false 17%, 1.66 mm (n=360) | caught 85%, false 24%, 1.36 mm (n=870) | caught 56%, false 20%, 1.48 mm (n=840) |
| 25-48 h | caught 26%, false 22%, 1.62 mm (n=300) | caught 73%, false 27%, 1.26 mm (n=120) | caught 91%, false 29%, 1.63 mm (n=420) | caught 62%, false 23%, 1.63 mm (n=360) |
| 49-72 h | – | – | caught 100%, false 75%, 0.46 mm (n=30) | caught 0%, false 100%, 0.20 mm (n=15) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.26 (-0.1, n=270) | 2.15 (-0.4, n=150) | 2.76 (-1.9, n=324) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
