# Forecast check

Updated 2026-12-25T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4988) | 1.08 (+0.1, n=2555) | 2.22 (-1.8, n=5383) | 1.54 (-1.2, n=4988) |
| 0-24 h | 1.75 (-0.3, n=2006) | 0.98 (-0.0, n=1023) | 2.01 (-1.6, n=2074) | 1.26 (-1.0, n=1962) |
| 25-48 h | 2.00 (-0.5, n=1663) | 1.04 (+0.1, n=852) | 2.26 (-1.8, n=1749) | 1.45 (-1.1, n=1619) |
| 49-72 h | 2.12 (-0.2, n=1319) | 1.27 (+0.4, n=680) | 2.44 (-1.9, n=1560) | 2.02 (-1.5, n=1407) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=1392) | 1.03 (+1.0, n=714) | 1.20 (-1.1, n=1501) | 1.36 (-1.0, n=1394) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.02 (-3.0, n=1392) | 1.13 (-0.3, n=714) | 4.55 (-4.6, n=1501) | 2.15 (-2.1, n=1394) |
| Hvar | 0.97 (-0.3, n=1391) | 0.90 (-0.2, n=713) | 1.02 (-0.7, n=1499) | 1.26 (-0.8, n=1393) |
| Komiža | 1.75 (+1.1, n=639) | 1.32 (-0.0, n=324) | 1.69 (+0.8, n=693) | 1.11 (-0.2, n=636) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2505) | caught 61%, false 42%, 0.22 mm (n=1222) | caught 90%, false 64%, 0.24 mm (n=2698) | caught 52%, false 55%, 0.19 mm (n=2645) |
| 0-24 h | caught 36%, false 44%, 0.29 mm (n=1004) | caught 63%, false 33%, 0.26 mm (n=490) | caught 91%, false 62%, 0.34 mm (n=1040) | caught 59%, false 48%, 0.27 mm (n=1028) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=818) | caught 61%, false 50%, 0.26 mm (n=400) | caught 93%, false 61%, 0.25 mm (n=860) | caught 51%, false 56%, 0.21 mm (n=839) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=683) | caught 33%, false 70%, 0.10 mm (n=332) | caught 72%, false 82%, 0.11 mm (n=798) | caught 12%, false 92%, 0.07 mm (n=778) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.44 mm (n=6600) | caught 45%, false 35%, 0.42 mm (n=3210) | caught 79%, false 52%, 0.44 mm (n=7130) | caught 46%, false 40%, 0.43 mm (n=6970) |
| 0-24 h | caught 39%, false 29%, 0.67 mm (n=2680) | caught 48%, false 26%, 0.60 mm (n=1310) | caught 82%, false 43%, 0.59 mm (n=2775) | caught 51%, false 30%, 0.62 mm (n=2740) |
| 25-48 h | caught 17%, false 57%, 0.43 mm (n=2200) | caught 46%, false 40%, 0.38 mm (n=1070) | caught 83%, false 53%, 0.48 mm (n=2320) | caught 46%, false 45%, 0.46 mm (n=2260) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1720) | caught 14%, false 82%, 0.18 mm (n=830) | caught 56%, false 79%, 0.18 mm (n=2035) | caught 17%, false 79%, 0.13 mm (n=1970) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.5, n=1327) | 1.74 (-0.6, n=714) | 1.76 (-1.0, n=1501) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
