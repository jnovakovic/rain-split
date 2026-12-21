# Forecast check

Updated 2026-12-21T08:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.03 (+0.1, n=617) | 0.90 (-0.2, n=351) | 1.57 (-1.4, n=768) | 0.95 (-0.7, n=541) |
| 0-24 h | 0.96 (+0.1, n=478) | 0.91 (-0.2, n=261) | 1.58 (-1.4, n=539) | 0.92 (-0.7, n=438) |
| 25-48 h | 1.28 (+0.0, n=139) | 0.90 (-0.0, n=90) | 1.56 (-1.2, n=225) | 1.06 (-0.8, n=103) |
| 49-72 h | – | – | 1.60 (+0.2, n=4) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.48 (+1.5, n=175) | 1.15 (+1.2, n=100) | 0.72 (-0.6, n=217) | 0.70 (-0.5, n=154) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.64 (-2.6, n=29) | 0.70 (-0.6, n=20) |
| Makarska | 1.29 (-1.3, n=175) | 1.12 (-1.1, n=100) | 3.69 (-3.7, n=217) | 1.88 (-1.9, n=154) |
| Hvar | 0.43 (+0.0, n=174) | 0.51 (-0.4, n=99) | 0.50 (-0.3, n=215) | 0.44 (-0.2, n=153) |
| Komiža | 0.68 (+0.6, n=69) | 0.74 (-0.6, n=38) | 0.74 (+0.5, n=90) | 0.57 (+0.2, n=60) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 23%, 0.73 mm (n=258) | caught 71%, false 23%, 0.76 mm (n=111) | caught 96%, false 48%, 0.87 mm (n=328) | caught 61%, false 37%, 0.73 mm (n=301) |
| 0-24 h | caught 35%, false 22%, 0.72 mm (n=219) | caught 65%, false 27%, 0.68 mm (n=98) | caught 97%, false 55%, 0.79 mm (n=252) | caught 61%, false 42%, 0.67 mm (n=244) |
| 25-48 h | caught 3%, false 50%, 0.79 mm (n=39) | caught 100%, false 8%, 1.35 mm (n=13) | caught 95%, false 26%, 1.16 mm (n=76) | caught 59%, false 19%, 0.97 mm (n=57) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 8%, 2.32 mm (n=660) | caught 57%, false 5%, 2.30 mm (n=285) | caught 84%, false 15%, 1.78 mm (n=840) | caught 53%, false 11%, 2.13 mm (n=770) |
| 0-24 h | caught 36%, false 8%, 2.06 mm (n=555) | caught 53%, false 7%, 2.16 mm (n=250) | caught 82%, false 20%, 1.47 mm (n=640) | caught 53%, false 14%, 1.86 mm (n=620) |
| 25-48 h | caught 18%, false 0%, 3.72 mm (n=105) | caught 86%, false 0%, 3.29 mm (n=35) | caught 88%, false 3%, 2.78 mm (n=200) | caught 54%, false 0%, 3.24 mm (n=150) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.56 (-0.1, n=175) | 2.56 (-0.5, n=100) | 3.38 (-2.3, n=217) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
