# Forecast check

Updated 2026-12-21T23:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.33 (-0.3, n=1120) | 0.92 (+0.0, n=611) | 1.53 (-1.2, n=1336) | 1.08 (-0.9, n=1009) |
| 0-24 h | 1.16 (-0.1, n=706) | 0.90 (-0.1, n=373) | 1.49 (-1.3, n=776) | 1.01 (-0.8, n=662) |
| 25-48 h | 1.56 (-0.5, n=363) | 0.91 (+0.1, n=202) | 1.53 (-1.1, n=449) | 1.23 (-1.0, n=319) |
| 49-72 h | 1.95 (-0.4, n=51) | 1.20 (+0.6, n=36) | 1.78 (-1.2, n=111) | 1.07 (-0.4, n=28) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.37 (+1.3, n=310) | 1.23 (+1.2, n=170) | 0.76 (-0.6, n=370) | 0.68 (-0.6, n=280) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.56 (-2.6, n=50) | 0.79 (-0.8, n=37) |
| Makarska | 2.18 (-2.2, n=310) | 1.01 (-0.6, n=170) | 3.40 (-3.4, n=370) | 1.96 (-2.0, n=280) |
| Hvar | 0.55 (-0.2, n=309) | 0.55 (-0.3, n=169) | 0.54 (-0.4, n=368) | 0.71 (-0.6, n=279) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 0.99 (+0.7, n=178) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 26%, 0.63 mm (n=378) | caught 63%, false 29%, 0.63 mm (n=166) | caught 93%, false 48%, 0.80 mm (n=472) | caught 61%, false 41%, 0.64 mm (n=427) |
| 0-24 h | caught 37%, false 22%, 0.65 mm (n=280) | caught 62%, false 27%, 0.60 mm (n=128) | caught 94%, false 52%, 0.78 mm (n=322) | caught 60%, false 42%, 0.62 mm (n=304) |
| 25-48 h | caught 6%, false 57%, 0.58 mm (n=94) | caught 65%, false 35%, 0.71 mm (n=38) | caught 92%, false 38%, 0.91 mm (n=136) | caught 62%, false 38%, 0.71 mm (n=115) |
| 49-72 h | caught –, false 100%, 0.07 mm (n=4) | – | caught 100%, false 50%, 0.23 mm (n=14) | caught –, false 100%, 0.01 mm (n=8) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 21%, 1.49 mm (n=1260) | caught 58%, false 20%, 1.41 mm (n=560) | caught 87%, false 31%, 1.30 mm (n=1530) | caught 56%, false 25%, 1.39 mm (n=1400) |
| 0-24 h | caught 40%, false 16%, 1.53 mm (n=860) | caught 54%, false 17%, 1.55 mm (n=400) | caught 85%, false 28%, 1.28 mm (n=960) | caught 55%, false 21%, 1.40 mm (n=920) |
| 25-48 h | caught 25%, false 37%, 1.44 mm (n=380) | caught 72%, false 26%, 1.07 mm (n=160) | caught 91%, false 34%, 1.47 mm (n=500) | caught 61%, false 32%, 1.47 mm (n=440) |
| 49-72 h | caught 0%, false 100%, 0.58 mm (n=20) | – | caught 86%, false 66%, 0.48 mm (n=70) | caught 14%, false 75%, 0.37 mm (n=40) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.17 (-0.2, n=310) | 2.08 (-0.4, n=170) | 2.57 (-1.8, n=370) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
