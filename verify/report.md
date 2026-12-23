# Forecast check

Updated 2026-12-23T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.75 (-0.4, n=2156) | 1.06 (+0.3, n=1139) | 1.74 (-1.4, n=2430) | 1.37 (-0.9, n=2040) |
| 0-24 h | 1.49 (-0.3, n=1062) | 0.95 (+0.0, n=551) | 1.60 (-1.3, n=1129) | 1.20 (-0.9, n=1018) |
| 25-48 h | 1.86 (-0.6, n=719) | 0.97 (+0.2, n=380) | 1.74 (-1.4, n=805) | 1.40 (-1.0, n=675) |
| 49-72 h | 2.28 (-0.2, n=375) | 1.52 (+0.9, n=208) | 2.05 (-1.5, n=496) | 1.82 (-0.8, n=347) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.65 (+1.6, n=600) | 1.30 (+1.3, n=318) | 0.85 (-0.8, n=676) | 0.99 (-0.4, n=569) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=88) | 1.22 (-1.2, n=72) |
| Makarska | 2.81 (-2.8, n=600) | 1.09 (-0.2, n=318) | 3.56 (-3.6, n=676) | 2.01 (-2.0, n=569) |
| Hvar | 0.88 (-0.3, n=599) | 0.81 (+0.0, n=317) | 0.80 (-0.5, n=674) | 1.20 (-0.7, n=568) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.40 (+0.6, n=316) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.50 mm (n=921) | caught 61%, false 39%, 0.60 mm (n=430) | caught 90%, false 64%, 0.62 mm (n=1048) | caught 52%, false 55%, 0.52 mm (n=995) |
| 0-24 h | caught 36%, false 44%, 0.62 mm (n=476) | caught 63%, false 30%, 0.56 mm (n=226) | caught 91%, false 61%, 0.68 mm (n=512) | caught 59%, false 48%, 0.56 mm (n=500) |
| 25-48 h | caught 10%, false 72%, 0.48 mm (n=290) | caught 61%, false 49%, 0.74 mm (n=136) | caught 93%, false 60%, 0.64 mm (n=332) | caught 51%, false 56%, 0.58 mm (n=311) |
| 49-72 h | caught 11%, false 60%, 0.16 mm (n=155) | caught 33%, false 70%, 0.48 mm (n=68) | caught 72%, false 82%, 0.41 mm (n=204) | caught 12%, false 91%, 0.28 mm (n=184) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.08 mm (n=2640) | caught 50%, false 33%, 1.04 mm (n=1230) | caught 87%, false 50%, 1.01 mm (n=3005) | caught 51%, false 39%, 1.02 mm (n=2845) |
| 0-24 h | caught 41%, false 29%, 1.30 mm (n=1360) | caught 51%, false 25%, 1.19 mm (n=650) | caught 85%, false 41%, 1.10 mm (n=1455) | caught 54%, false 30%, 1.17 mm (n=1420) |
| 25-48 h | caught 19%, false 57%, 1.04 mm (n=880) | caught 54%, false 39%, 0.95 mm (n=410) | caught 90%, false 52%, 1.09 mm (n=1000) | caught 51%, false 45%, 1.09 mm (n=940) |
| 49-72 h | caught 10%, false 79%, 0.45 mm (n=400) | caught 25%, false 75%, 0.65 mm (n=170) | caught 82%, false 76%, 0.59 mm (n=550) | caught 28%, false 75%, 0.46 mm (n=485) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (+0.1, n=595) | 1.78 (+0.0, n=318) | 1.94 (-1.1, n=676) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
