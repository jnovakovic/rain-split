# Forecast check

Updated 2026-12-22T16:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.63 (-0.4, n=1820) | 1.09 (+0.2, n=971) | 1.69 (-1.4, n=2089) | 1.30 (-0.8, n=1688) |
| 0-24 h | 1.38 (-0.3, n=950) | 0.98 (-0.0, n=495) | 1.55 (-1.3, n=1024) | 1.15 (-0.8, n=906) |
| 25-48 h | 1.78 (-0.6, n=607) | 1.02 (+0.2, n=324) | 1.70 (-1.4, n=693) | 1.35 (-0.9, n=563) |
| 49-72 h | 2.21 (-0.3, n=263) | 1.57 (+0.8, n=152) | 2.05 (-1.6, n=372) | 1.78 (-0.4, n=219) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.48 (+1.4, n=504) | 1.34 (+1.3, n=270) | 0.82 (-0.7, n=579) | 0.95 (-0.3, n=468) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.60 (-2.6, n=504) | 1.17 (-0.3, n=270) | 3.45 (-3.5, n=579) | 1.90 (-1.9, n=468) |
| Hvar | 0.93 (-0.3, n=503) | 0.77 (-0.1, n=269) | 0.85 (-0.6, n=577) | 1.07 (-0.5, n=467) |
| Komiža | 1.38 (+0.5, n=243) | 1.07 (-0.3, n=126) | 1.24 (+0.4, n=279) | 1.24 (-0.1, n=225) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.71 mm (n=558) | caught 63%, false 30%, 0.74 mm (n=252) | caught 92%, false 54%, 0.77 mm (n=670) | caught 56%, false 49%, 0.71 mm (n=615) |
| 0-24 h | caught 37%, false 33%, 0.76 mm (n=348) | caught 64%, false 25%, 0.59 mm (n=162) | caught 93%, false 54%, 0.77 mm (n=391) | caught 61%, false 44%, 0.67 mm (n=372) |
| 25-48 h | caught 7%, false 69%, 0.69 mm (n=162) | caught 63%, false 39%, 1.05 mm (n=72) | caught 94%, false 47%, 0.85 mm (n=204) | caught 52%, false 49%, 0.80 mm (n=183) |
| 49-72 h | caught 0%, false 100%, 0.38 mm (n=48) | caught 40%, false 50%, 0.83 mm (n=18) | caught 83%, false 74%, 0.60 mm (n=75) | caught 15%, false 90%, 0.62 mm (n=60) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.32 mm (n=2160) | caught 51%, false 32%, 1.27 mm (n=990) | caught 87%, false 47%, 1.19 mm (n=2520) | caught 52%, false 38%, 1.24 mm (n=2340) |
| 0-24 h | caught 41%, false 29%, 1.47 mm (n=1200) | caught 51%, false 24%, 1.35 mm (n=570) | caught 86%, false 39%, 1.22 mm (n=1305) | caught 54%, false 30%, 1.32 mm (n=1260) |
| 25-48 h | caught 19%, false 57%, 1.28 mm (n=720) | caught 55%, false 39%, 1.17 mm (n=330) | caught 91%, false 49%, 1.28 mm (n=840) | caught 52%, false 45%, 1.31 mm (n=780) |
| 49-72 h | caught 11%, false 78%, 0.74 mm (n=240) | caught 27%, false 71%, 1.15 mm (n=90) | caught 87%, false 73%, 0.85 mm (n=375) | caught 29%, false 70%, 0.74 mm (n=300) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.03 (+0.2, n=504) | 1.96 (+0.0, n=270) | 2.14 (-1.3, n=579) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
