# Forecast check

Updated 2026-12-27T20:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=7208) | 1.14 (+0.1, n=3665) | 2.46 (-2.0, n=7678) | 1.60 (-1.2, n=7296) |
| 0-24 h | 1.97 (-0.2, n=2746) | 1.06 (-0.0, n=1393) | 2.24 (-1.8, n=2792) | 1.32 (-1.0, n=2702) |
| 25-48 h | 2.13 (-0.2, n=2403) | 1.11 (+0.1, n=1222) | 2.49 (-2.0, n=2489) | 1.45 (-1.1, n=2359) |
| 49-72 h | 2.23 (+0.0, n=2059) | 1.28 (+0.3, n=1050) | 2.70 (-2.2, n=2397) | 2.11 (-1.6, n=2235) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=2004) | 0.96 (+0.7, n=1020) | 1.59 (-1.5, n=2134) | 1.52 (-1.2, n=2031) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.52 (-3.4, n=276) | 2.01 (-0.7, n=257) |
| Makarska | 3.12 (-3.1, n=2004) | 1.26 (-0.3, n=1020) | 4.88 (-4.9, n=2134) | 2.18 (-2.2, n=2031) |
| Hvar | 1.06 (-0.1, n=2003) | 1.03 (-0.1, n=1019) | 1.11 (-0.6, n=2132) | 1.28 (-0.8, n=2030) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1002) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3729) | caught 61%, false 42%, 0.14 mm (n=1834) | caught 90%, false 64%, 0.16 mm (n=3964) | caught 52%, false 55%, 0.13 mm (n=3919) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1412) | caught 63%, false 33%, 0.18 mm (n=694) | caught 91%, false 62%, 0.24 mm (n=1438) | caught 59%, false 48%, 0.20 mm (n=1436) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1226) | caught 61%, false 50%, 0.17 mm (n=604) | caught 93%, false 61%, 0.17 mm (n=1268) | caught 51%, false 56%, 0.14 mm (n=1247) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1091) | caught 33%, false 70%, 0.06 mm (n=536) | caught 72%, false 82%, 0.07 mm (n=1258) | caught 12%, false 92%, 0.04 mm (n=1236) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.30 mm (n=9660) | caught 44%, false 35%, 0.28 mm (n=4740) | caught 78%, false 52%, 0.30 mm (n=10295) | caught 45%, false 41%, 0.30 mm (n=10155) |
| 0-24 h | caught 38%, false 29%, 0.48 mm (n=3700) | caught 48%, false 26%, 0.43 mm (n=1820) | caught 82%, false 43%, 0.43 mm (n=3770) | caught 50%, false 31%, 0.45 mm (n=3760) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3220) | caught 45%, false 40%, 0.25 mm (n=1580) | caught 81%, false 53%, 0.34 mm (n=3340) | caught 45%, false 46%, 0.32 mm (n=3280) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2740) | caught 12%, false 82%, 0.11 mm (n=1340) | caught 52%, false 79%, 0.12 mm (n=3185) | caught 16%, false 79%, 0.08 mm (n=3115) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.9, n=1888) | 1.85 (-1.0, n=1020) | 1.94 (-1.4, n=2134) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
