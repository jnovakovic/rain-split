# Forecast check

Updated 2026-12-23T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.82 (-0.3, n=2852) | 1.12 (+0.3, n=1487) | 1.82 (-1.4, n=3165) | 1.38 (-0.9, n=2762) |
| 0-24 h | 1.58 (-0.3, n=1294) | 0.98 (+0.1, n=667) | 1.68 (-1.3, n=1368) | 1.20 (-0.9, n=1250) |
| 25-48 h | 1.93 (-0.5, n=951) | 1.04 (+0.3, n=496) | 1.86 (-1.5, n=1037) | 1.41 (-1.0, n=907) |
| 49-72 h | 2.17 (-0.1, n=607) | 1.55 (+0.9, n=324) | 2.03 (-1.5, n=760) | 1.68 (-0.9, n=605) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.81 (+1.8, n=792) | 1.32 (+1.3, n=414) | 0.87 (-0.8, n=879) | 0.90 (-0.4, n=768) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.76 (-2.8, n=792) | 1.15 (-0.1, n=414) | 3.69 (-3.7, n=879) | 1.98 (-2.0, n=768) |
| Hvar | 1.00 (-0.5, n=791) | 0.83 (-0.0, n=413) | 0.91 (-0.6, n=877) | 1.31 (-0.9, n=767) |
| Komiža | 1.70 (+0.9, n=375) | 1.30 (+0.1, n=192) | 1.65 (+0.7, n=417) | 1.27 (-0.2, n=362) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.35 mm (n=1305) | caught 61%, false 40%, 0.42 mm (n=622) | caught 90%, false 64%, 0.45 mm (n=1454) | caught 52%, false 55%, 0.37 mm (n=1393) |
| 0-24 h | caught 36%, false 44%, 0.49 mm (n=604) | caught 63%, false 30%, 0.44 mm (n=290) | caught 91%, false 61%, 0.54 mm (n=644) | caught 59%, false 48%, 0.45 mm (n=628) |
| 25-48 h | caught 10%, false 72%, 0.33 mm (n=418) | caught 61%, false 50%, 0.51 mm (n=200) | caught 93%, false 60%, 0.46 mm (n=460) | caught 51%, false 56%, 0.41 mm (n=439) |
| 49-72 h | caught 11%, false 60%, 0.09 mm (n=283) | caught 33%, false 70%, 0.25 mm (n=132) | caught 72%, false 82%, 0.24 mm (n=350) | caught 12%, false 91%, 0.16 mm (n=326) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.80 mm (n=3600) | caught 50%, false 35%, 0.76 mm (n=1710) | caught 87%, false 52%, 0.76 mm (n=4020) | caught 51%, false 40%, 0.76 mm (n=3840) |
| 0-24 h | caught 41%, false 29%, 1.05 mm (n=1680) | caught 51%, false 25%, 0.96 mm (n=810) | caught 85%, false 42%, 0.90 mm (n=1785) | caught 54%, false 30%, 0.96 mm (n=1740) |
| 25-48 h | caught 19%, false 57%, 0.77 mm (n=1200) | caught 54%, false 40%, 0.68 mm (n=570) | caught 90%, false 53%, 0.83 mm (n=1320) | caught 51%, false 45%, 0.81 mm (n=1260) |
| 49-72 h | caught 10%, false 80%, 0.25 mm (n=720) | caught 25%, false 82%, 0.41 mm (n=330) | caught 82%, false 78%, 0.37 mm (n=915) | caught 28%, false 78%, 0.27 mm (n=840) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.79 (-0.1, n=777) | 1.66 (-0.2, n=414) | 1.74 (-1.0, n=879) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
