# Forecast check

Updated 2026-12-21T09:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.05 (+0.1, n=653) | 0.90 (-0.2, n=367) | 1.57 (-1.3, n=796) | 0.94 (-0.7, n=569) |
| 0-24 h | 0.96 (+0.1, n=498) | 0.90 (-0.2, n=269) | 1.57 (-1.4, n=547) | 0.92 (-0.7, n=454) |
| 25-48 h | 1.33 (+0.0, n=155) | 0.90 (+0.0, n=98) | 1.55 (-1.1, n=241) | 1.05 (-0.7, n=115) |
| 49-72 h | – | – | 1.44 (+0.2, n=8) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.49 (+1.5, n=184) | 1.18 (+1.2, n=104) | 0.72 (-0.6, n=224) | 0.69 (-0.5, n=161) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.64 (-2.6, n=29) | 0.70 (-0.6, n=20) |
| Makarska | 1.34 (-1.3, n=184) | 1.10 (-1.0, n=104) | 3.66 (-3.7, n=224) | 1.88 (-1.9, n=161) |
| Hvar | 0.43 (+0.0, n=183) | 0.50 (-0.4, n=103) | 0.51 (-0.3, n=222) | 0.44 (-0.2, n=160) |
| Komiža | 0.71 (+0.6, n=78) | 0.70 (-0.6, n=42) | 0.80 (+0.5, n=97) | 0.61 (+0.2, n=67) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 21%, 0.76 mm (n=266) | caught 72%, false 22%, 0.78 mm (n=114) | caught 96%, false 47%, 0.89 mm (n=334) | caught 60%, false 36%, 0.76 mm (n=308) |
| 0-24 h | caught 38%, false 20%, 0.74 mm (n=224) | caught 66%, false 26%, 0.69 mm (n=100) | caught 97%, false 54%, 0.79 mm (n=254) | caught 62%, false 40%, 0.69 mm (n=248) |
| 25-48 h | caught 3%, false 50%, 0.91 mm (n=42) | caught 100%, false 8%, 1.38 mm (n=14) | caught 95%, false 24%, 1.19 mm (n=80) | caught 55%, false 19%, 1.04 mm (n=60) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 35%, false 8%, 2.27 mm (n=700) | caught 59%, false 7%, 2.24 mm (n=300) | caught 84%, false 15%, 1.75 mm (n=870) | caught 54%, false 11%, 2.08 mm (n=805) |
| 0-24 h | caught 38%, false 9%, 2.04 mm (n=580) | caught 55%, false 8%, 2.12 mm (n=260) | caught 83%, false 20%, 1.46 mm (n=650) | caught 54%, false 14%, 1.83 mm (n=640) |
| 25-48 h | caught 20%, false 0%, 3.39 mm (n=120) | caught 85%, false 3%, 3.02 mm (n=40) | caught 88%, false 5%, 2.59 mm (n=220) | caught 53%, false 0%, 3.06 mm (n=165) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.51 (-0.2, n=184) | 2.52 (-0.5, n=104) | 3.30 (-2.3, n=224) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
