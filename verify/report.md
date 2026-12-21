# Forecast check

Updated 2026-12-21T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.00 (+0.2, n=491) | 0.95 (-0.3, n=279) | 1.57 (-1.5, n=642) | 0.95 (-0.7, n=418) |
| 0-24 h | 0.97 (+0.2, n=410) | 0.94 (-0.3, n=225) | 1.58 (-1.5, n=489) | 0.94 (-0.7, n=366) |
| 25-48 h | 1.17 (+0.2, n=81) | 0.99 (-0.2, n=54) | 1.55 (-1.4, n=153) | 1.02 (-0.7, n=52) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.60 (+1.6, n=140) | 1.11 (+1.1, n=80) | 0.77 (-0.7, n=182) | 0.80 (-0.6, n=120) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.81 (-2.8, n=22) | 0.73 (-0.6, n=13) |
| Makarska | 1.17 (-1.2, n=140) | 1.22 (-1.2, n=80) | 3.73 (-3.7, n=182) | 1.85 (-1.8, n=120) |
| Hvar | 0.38 (+0.1, n=139) | 0.54 (-0.5, n=79) | 0.50 (-0.5, n=180) | 0.38 (-0.1, n=119) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.50 (+0.2, n=76) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 12%, false 52%, 0.40 mm (n=204) | caught 50%, false 42%, 0.35 mm (n=84) | caught 94%, false 59%, 0.62 mm (n=274) | caught 39%, false 59%, 0.43 mm (n=240) |
| 0-24 h | caught 14%, false 50%, 0.38 mm (n=184) | caught 47%, false 43%, 0.34 mm (n=80) | caught 96%, false 62%, 0.63 mm (n=226) | caught 44%, false 59%, 0.41 mm (n=208) |
| 25-48 h | caught 0%, false 100%, 0.55 mm (n=20) | caught 100%, false 33%, 0.66 mm (n=4) | caught 89%, false 43%, 0.56 mm (n=48) | caught 21%, false 60%, 0.53 mm (n=32) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 24%, false 14%, 1.79 mm (n=510) | caught 41%, false 10%, 1.81 mm (n=210) | caught 80%, false 20%, 1.40 mm (n=690) | caught 41%, false 18%, 1.63 mm (n=600) |
| 0-24 h | caught 25%, false 14%, 1.69 mm (n=460) | caught 39%, false 11%, 1.79 mm (n=200) | caught 80%, false 23%, 1.24 mm (n=570) | caught 42%, false 21%, 1.52 mm (n=520) |
| 25-48 h | caught 14%, false 0%, 2.70 mm (n=50) | caught 70%, false 0%, 2.16 mm (n=10) | caught 82%, false 5%, 2.18 mm (n=120) | caught 36%, false 0%, 2.36 mm (n=80) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.70 (+0.3, n=140) | 2.78 (-0.2, n=80) | 3.50 (-2.3, n=182) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
