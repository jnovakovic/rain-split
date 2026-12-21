# Forecast check

Updated 2026-12-21T12:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.09 (-0.0, n=749) | 0.91 (-0.1, n=415) | 1.48 (-1.2, n=920) | 0.96 (-0.8, n=661) |
| 0-24 h | 0.99 (+0.0, n=546) | 0.91 (-0.2, n=293) | 1.52 (-1.3, n=611) | 0.93 (-0.8, n=502) |
| 25-48 h | 1.35 (-0.1, n=203) | 0.92 (-0.0, n=122) | 1.43 (-1.0, n=289) | 1.05 (-0.8, n=159) |
| 49-72 h | – | – | 1.12 (-0.3, n=20) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.46 (+1.4, n=208) | 1.22 (+1.2, n=116) | 0.67 (-0.5, n=256) | 0.71 (-0.6, n=184) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.62 (-2.6, n=30) | 0.70 (-0.6, n=20) |
| Makarska | 1.51 (-1.5, n=208) | 1.04 (-0.9, n=116) | 3.50 (-3.5, n=256) | 1.83 (-1.8, n=184) |
| Hvar | 0.48 (-0.1, n=207) | 0.52 (-0.4, n=115) | 0.49 (-0.3, n=254) | 0.46 (-0.3, n=183) |
| Komiža | 0.65 (+0.4, n=102) | 0.81 (-0.7, n=54) | 0.74 (+0.5, n=124) | 0.73 (-0.1, n=90) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 23%, 0.72 mm (n=287) | caught 72%, false 26%, 0.75 mm (n=123) | caught 97%, false 47%, 0.91 mm (n=369) | caught 61%, false 40%, 0.74 mm (n=331) |
| 0-24 h | caught 40%, false 23%, 0.72 mm (n=236) | caught 66%, false 28%, 0.67 mm (n=106) | caught 98%, false 53%, 0.85 mm (n=277) | caught 64%, false 42%, 0.68 mm (n=260) |
| 25-48 h | caught 3%, false 50%, 0.75 mm (n=51) | caught 100%, false 19%, 1.23 mm (n=17) | caught 95%, false 30%, 1.10 mm (n=92) | caught 56%, false 30%, 0.93 mm (n=71) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 9%, 2.09 mm (n=805) | caught 61%, false 10%, 2.07 mm (n=345) | caught 86%, false 17%, 1.69 mm (n=1015) | caught 57%, false 14%, 1.91 mm (n=920) |
| 0-24 h | caught 41%, false 10%, 1.93 mm (n=640) | caught 56%, false 10%, 2.00 mm (n=290) | caught 84%, false 20%, 1.50 mm (n=735) | caught 56%, false 16%, 1.74 mm (n=700) |
| 25-48 h | caught 23%, false 0%, 2.70 mm (n=165) | caught 87%, false 11%, 2.40 mm (n=55) | caught 90%, false 11%, 2.18 mm (n=280) | caught 59%, false 6%, 2.47 mm (n=220) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.41 (-0.1, n=208) | 2.38 (-0.3, n=116) | 3.03 (-2.1, n=256) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
