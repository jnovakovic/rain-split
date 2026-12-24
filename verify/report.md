# Forecast check

Updated 2026-12-24T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.88 (-0.3, n=3188) | 1.12 (+0.4, n=1655) | 1.88 (-1.4, n=3506) | 1.39 (-1.0, n=3114) |
| 0-24 h | 1.64 (-0.2, n=1406) | 0.99 (+0.1, n=723) | 1.72 (-1.3, n=1473) | 1.19 (-0.9, n=1362) |
| 25-48 h | 1.97 (-0.4, n=1063) | 1.05 (+0.4, n=552) | 1.92 (-1.4, n=1149) | 1.42 (-1.0, n=1019) |
| 49-72 h | 2.20 (-0.0, n=719) | 1.48 (+1.0, n=380) | 2.10 (-1.4, n=884) | 1.73 (-1.0, n=733) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=888) | 1.28 (+1.3, n=462) | 0.85 (-0.8, n=976) | 1.02 (-0.5, n=869) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=126) | 1.47 (-0.7, n=109) |
| Makarska | 2.78 (-2.8, n=888) | 1.14 (+0.0, n=462) | 3.81 (-3.8, n=976) | 1.91 (-1.9, n=869) |
| Hvar | 0.96 (-0.4, n=887) | 0.83 (+0.0, n=461) | 0.90 (-0.5, n=974) | 1.29 (-1.0, n=868) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.87 (+1.0, n=454) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.31 mm (n=1497) | caught 61%, false 40%, 0.36 mm (n=718) | caught 90%, false 64%, 0.39 mm (n=1648) | caught 52%, false 55%, 0.32 mm (n=1595) |
| 0-24 h | caught 36%, false 44%, 0.44 mm (n=668) | caught 63%, false 30%, 0.39 mm (n=322) | caught 91%, false 61%, 0.50 mm (n=704) | caught 59%, false 48%, 0.41 mm (n=692) |
| 25-48 h | caught 10%, false 72%, 0.29 mm (n=482) | caught 61%, false 50%, 0.44 mm (n=232) | caught 93%, false 60%, 0.41 mm (n=524) | caught 51%, false 56%, 0.36 mm (n=503) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=347) | caught 33%, false 70%, 0.20 mm (n=164) | caught 72%, false 82%, 0.20 mm (n=420) | caught 12%, false 91%, 0.13 mm (n=400) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.70 mm (n=4080) | caught 50%, false 35%, 0.67 mm (n=1950) | caught 87%, false 52%, 0.68 mm (n=4505) | caught 51%, false 40%, 0.67 mm (n=4345) |
| 0-24 h | caught 41%, false 29%, 0.96 mm (n=1840) | caught 51%, false 25%, 0.87 mm (n=890) | caught 85%, false 42%, 0.83 mm (n=1935) | caught 54%, false 30%, 0.88 mm (n=1900) |
| 25-48 h | caught 19%, false 57%, 0.68 mm (n=1360) | caught 54%, false 40%, 0.60 mm (n=650) | caught 90%, false 53%, 0.74 mm (n=1480) | caught 51%, false 45%, 0.72 mm (n=1420) |
| 49-72 h | caught 10%, false 80%, 0.20 mm (n=880) | caught 25%, false 82%, 0.33 mm (n=410) | caught 82%, false 78%, 0.31 mm (n=1090) | caught 28%, false 78%, 0.22 mm (n=1025) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.84 (-0.1, n=865) | 1.68 (-0.1, n=462) | 1.76 (-0.9, n=976) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
