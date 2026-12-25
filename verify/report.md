# Forecast check

Updated 2026-12-25T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4916) | 1.08 (+0.1, n=2519) | 2.22 (-1.8, n=5317) | 1.54 (-1.2, n=4910) |
| 0-24 h | 1.75 (-0.3, n=1982) | 0.99 (-0.0, n=1011) | 2.01 (-1.6, n=2056) | 1.26 (-1.0, n=1938) |
| 25-48 h | 2.00 (-0.5, n=1639) | 1.04 (+0.1, n=840) | 2.26 (-1.8, n=1725) | 1.45 (-1.1, n=1595) |
| 49-72 h | 2.12 (-0.2, n=1295) | 1.28 (+0.4, n=668) | 2.44 (-1.9, n=1536) | 2.02 (-1.5, n=1377) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1368) | 1.05 (+1.0, n=702) | 1.20 (-1.1, n=1479) | 1.35 (-1.0, n=1368) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.01 (-3.0, n=1368) | 1.13 (-0.3, n=702) | 4.55 (-4.5, n=1479) | 2.14 (-2.1, n=1368) |
| Hvar | 0.98 (-0.3, n=1367) | 0.90 (-0.2, n=701) | 1.02 (-0.7, n=1477) | 1.27 (-0.8, n=1367) |
| Komiža | 1.75 (+1.1, n=639) | 1.32 (-0.0, n=324) | 1.69 (+0.8, n=693) | 1.11 (-0.2, n=636) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.19 mm (n=2457) | caught 61%, false 42%, 0.22 mm (n=1198) | caught 90%, false 64%, 0.25 mm (n=2654) | caught 52%, false 55%, 0.20 mm (n=2593) |
| 0-24 h | caught 36%, false 44%, 0.30 mm (n=988) | caught 63%, false 33%, 0.27 mm (n=482) | caught 91%, false 62%, 0.34 mm (n=1028) | caught 59%, false 48%, 0.28 mm (n=1012) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=802) | caught 61%, false 50%, 0.26 mm (n=392) | caught 93%, false 61%, 0.26 mm (n=844) | caught 51%, false 56%, 0.22 mm (n=823) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=667) | caught 33%, false 70%, 0.10 mm (n=324) | caught 72%, false 82%, 0.11 mm (n=782) | caught 12%, false 92%, 0.07 mm (n=758) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.45 mm (n=6480) | caught 45%, false 35%, 0.42 mm (n=3150) | caught 79%, false 52%, 0.45 mm (n=7020) | caught 46%, false 40%, 0.44 mm (n=6840) |
| 0-24 h | caught 39%, false 29%, 0.68 mm (n=2640) | caught 48%, false 26%, 0.61 mm (n=1290) | caught 82%, false 43%, 0.60 mm (n=2745) | caught 51%, false 30%, 0.63 mm (n=2700) |
| 25-48 h | caught 17%, false 57%, 0.44 mm (n=2160) | caught 46%, false 40%, 0.38 mm (n=1050) | caught 83%, false 53%, 0.49 mm (n=2280) | caught 46%, false 45%, 0.47 mm (n=2220) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1680) | caught 14%, false 82%, 0.18 mm (n=810) | caught 56%, false 79%, 0.18 mm (n=1995) | caught 17%, false 79%, 0.14 mm (n=1920) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.5, n=1305) | 1.75 (-0.6, n=702) | 1.78 (-1.0, n=1479) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
