# Forecast check

Updated 2026-12-25T04:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=4364) | 1.08 (+0.2, n=2243) | 2.18 (-1.7, n=4744) | 1.52 (-1.2, n=4335) |
| 0-24 h | 1.75 (-0.2, n=1798) | 0.98 (+0.0, n=919) | 1.95 (-1.5, n=1874) | 1.24 (-1.0, n=1754) |
| 25-48 h | 2.01 (-0.4, n=1455) | 1.03 (+0.2, n=748) | 2.22 (-1.8, n=1541) | 1.44 (-1.1, n=1411) |
| 49-72 h | 2.18 (-0.1, n=1111) | 1.32 (+0.6, n=576) | 2.44 (-1.9, n=1329) | 2.03 (-1.5, n=1170) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=1224) | 1.10 (+1.1, n=630) | 1.13 (-1.1, n=1329) | 1.32 (-1.0, n=1218) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.84 (-2.8, n=165) | 1.83 (-0.7, n=146) |
| Makarska | 2.95 (-2.9, n=1224) | 1.09 (-0.2, n=630) | 4.42 (-4.4, n=1329) | 2.04 (-2.0, n=1218) |
| Hvar | 1.00 (-0.4, n=1223) | 0.89 (-0.1, n=629) | 1.03 (-0.7, n=1327) | 1.30 (-1.0, n=1217) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=594) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.21 mm (n=2169) | caught 61%, false 42%, 0.25 mm (n=1054) | caught 90%, false 64%, 0.28 mm (n=2354) | caught 52%, false 55%, 0.22 mm (n=2293) |
| 0-24 h | caught 36%, false 44%, 0.33 mm (n=892) | caught 63%, false 33%, 0.30 mm (n=434) | caught 91%, false 62%, 0.38 mm (n=932) | caught 59%, false 48%, 0.31 mm (n=916) |
| 25-48 h | caught 10%, false 73%, 0.20 mm (n=706) | caught 61%, false 50%, 0.30 mm (n=344) | caught 93%, false 61%, 0.29 mm (n=748) | caught 51%, false 56%, 0.25 mm (n=727) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=571) | caught 33%, false 70%, 0.12 mm (n=276) | caught 72%, false 82%, 0.13 mm (n=674) | caught 12%, false 92%, 0.08 mm (n=650) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.51 mm (n=5760) | caught 45%, false 35%, 0.48 mm (n=2790) | caught 79%, false 52%, 0.50 mm (n=6270) | caught 46%, false 40%, 0.49 mm (n=6090) |
| 0-24 h | caught 39%, false 29%, 0.74 mm (n=2400) | caught 48%, false 26%, 0.67 mm (n=1170) | caught 82%, false 43%, 0.65 mm (n=2505) | caught 51%, false 30%, 0.69 mm (n=2460) |
| 25-48 h | caught 17%, false 57%, 0.49 mm (n=1920) | caught 46%, false 40%, 0.43 mm (n=930) | caught 83%, false 53%, 0.55 mm (n=2040) | caught 46%, false 45%, 0.53 mm (n=1980) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1440) | caught 14%, false 82%, 0.21 mm (n=690) | caught 56%, false 78%, 0.21 mm (n=1725) | caught 17%, false 79%, 0.16 mm (n=1650) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.3, n=1173) | 1.70 (-0.5, n=630) | 1.76 (-1.0, n=1329) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
