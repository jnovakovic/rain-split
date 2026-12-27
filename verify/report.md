# Forecast check

Updated 2026-12-27T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.06 (-0.2, n=6560) | 1.12 (+0.1, n=3341) | 2.46 (-2.0, n=7017) | 1.62 (-1.2, n=6626) |
| 0-24 h | 1.91 (-0.2, n=2530) | 1.03 (-0.1, n=1285) | 2.22 (-1.8, n=2595) | 1.32 (-1.0, n=2486) |
| 25-48 h | 2.11 (-0.3, n=2187) | 1.09 (+0.0, n=1114) | 2.51 (-2.1, n=2273) | 1.49 (-1.1, n=2143) |
| 49-72 h | 2.20 (-0.1, n=1843) | 1.27 (+0.3, n=942) | 2.71 (-2.2, n=2149) | 2.14 (-1.6, n=1997) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.11 (+2.1, n=1836) | 0.95 (+0.7, n=936) | 1.60 (-1.6, n=1962) | 1.58 (-1.3, n=1857) |
| Sinj | 2.09 (-1.0, n=234) | 1.73 (-0.4, n=120) | 3.33 (-3.3, n=252) | 1.87 (-0.5, n=233) |
| Makarska | 3.13 (-3.1, n=1836) | 1.20 (-0.3, n=936) | 4.92 (-4.9, n=1962) | 2.18 (-2.2, n=1857) |
| Hvar | 1.02 (-0.2, n=1835) | 1.03 (-0.1, n=935) | 1.09 (-0.6, n=1960) | 1.28 (-0.9, n=1856) |
| Komiža | 1.88 (+1.3, n=819) | 1.33 (-0.1, n=414) | 1.73 (+0.8, n=881) | 1.15 (-0.1, n=823) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3393) | caught 61%, false 42%, 0.16 mm (n=1666) | caught 90%, false 64%, 0.18 mm (n=3620) | caught 52%, false 55%, 0.14 mm (n=3571) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1300) | caught 63%, false 33%, 0.20 mm (n=638) | caught 91%, false 62%, 0.26 mm (n=1334) | caught 59%, false 48%, 0.21 mm (n=1324) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1114) | caught 61%, false 50%, 0.19 mm (n=548) | caught 93%, false 61%, 0.19 mm (n=1156) | caught 51%, false 56%, 0.16 mm (n=1135) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=979) | caught 33%, false 70%, 0.07 mm (n=480) | caught 72%, false 82%, 0.08 mm (n=1130) | caught 12%, false 92%, 0.05 mm (n=1112) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.33 mm (n=8820) | caught 45%, false 35%, 0.31 mm (n=4320) | caught 79%, false 52%, 0.33 mm (n=9435) | caught 46%, false 41%, 0.32 mm (n=9285) |
| 0-24 h | caught 39%, false 29%, 0.52 mm (n=3420) | caught 48%, false 26%, 0.47 mm (n=1680) | caught 82%, false 43%, 0.47 mm (n=3510) | caught 51%, false 31%, 0.49 mm (n=3480) |
| 25-48 h | caught 17%, false 57%, 0.32 mm (n=2940) | caught 46%, false 40%, 0.28 mm (n=1440) | caught 83%, false 53%, 0.37 mm (n=3060) | caught 46%, false 46%, 0.35 mm (n=3000) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2460) | caught 14%, false 82%, 0.12 mm (n=1200) | caught 56%, false 79%, 0.13 mm (n=2865) | caught 17%, false 79%, 0.09 mm (n=2805) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.11 (-0.9, n=1734) | 1.95 (-1.0, n=936) | 2.04 (-1.4, n=1962) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
