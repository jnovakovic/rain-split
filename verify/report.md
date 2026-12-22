# Forecast check

Updated 2026-12-22T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.36 (-0.3, n=1210) | 0.94 (+0.1, n=659) | 1.53 (-1.2, n=1426) | 1.07 (-0.8, n=1099) |
| 0-24 h | 1.19 (-0.1, n=739) | 0.91 (-0.0, n=391) | 1.48 (-1.3, n=800) | 1.01 (-0.8, n=698) |
| 25-48 h | 1.57 (-0.5, n=399) | 0.90 (+0.1, n=220) | 1.53 (-1.2, n=485) | 1.21 (-1.0, n=355) |
| 49-72 h | 2.00 (-0.3, n=72) | 1.38 (+0.9, n=48) | 1.76 (-1.3, n=141) | 1.09 (-0.2, n=46) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.42 (+1.4, n=340) | 1.26 (+1.3, n=186) | 0.80 (-0.7, n=400) | 0.70 (-0.4, n=310) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.56 (-2.6, n=50) | 0.79 (-0.8, n=37) |
| Makarska | 2.25 (-2.2, n=340) | 1.03 (-0.5, n=186) | 3.35 (-3.4, n=400) | 1.90 (-1.9, n=310) |
| Hvar | 0.55 (-0.2, n=339) | 0.55 (-0.2, n=185) | 0.53 (-0.4, n=398) | 0.71 (-0.5, n=309) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 0.99 (+0.7, n=178) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 28%, 0.58 mm (n=405) | caught 63%, false 29%, 0.58 mm (n=179) | caught 93%, false 49%, 0.77 mm (n=499) | caught 61%, false 43%, 0.60 mm (n=457) |
| 0-24 h | caught 37%, false 23%, 0.62 mm (n=291) | caught 62%, false 27%, 0.58 mm (n=134) | caught 94%, false 52%, 0.77 mm (n=330) | caught 60%, false 43%, 0.60 mm (n=316) |
| 25-48 h | caught 6%, false 62%, 0.52 mm (n=106) | caught 65%, false 35%, 0.62 mm (n=44) | caught 92%, false 41%, 0.86 mm (n=148) | caught 62%, false 43%, 0.66 mm (n=127) |
| 49-72 h | caught –, false 100%, 0.03 mm (n=8) | caught –, false –, 0.00 mm (n=1) | caught 100%, false 67%, 0.25 mm (n=21) | caught –, false 100%, 0.01 mm (n=14) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 24%, 1.39 mm (n=1395) | caught 55%, false 20%, 1.30 mm (n=625) | caught 86%, false 33%, 1.23 mm (n=1665) | caught 55%, false 28%, 1.29 mm (n=1550) |
| 0-24 h | caught 39%, false 18%, 1.47 mm (n=915) | caught 53%, false 17%, 1.46 mm (n=430) | caught 85%, false 29%, 1.25 mm (n=1000) | caught 54%, false 23%, 1.34 mm (n=980) |
| 25-48 h | caught 23%, false 41%, 1.30 mm (n=440) | caught 64%, false 26%, 0.95 mm (n=190) | caught 89%, false 35%, 1.34 mm (n=560) | caught 58%, false 36%, 1.35 mm (n=500) |
| 49-72 h | caught 0%, false 100%, 0.52 mm (n=40) | caught 0%, false –, 0.64 mm (n=5) | caught 73%, false 63%, 0.47 mm (n=105) | caught 6%, false 80%, 0.35 mm (n=70) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.1, n=340) | 2.08 (-0.2, n=186) | 2.47 (-1.7, n=400) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
