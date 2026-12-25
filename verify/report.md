# Forecast check

Updated 2026-12-25T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.3, n=4496) | 1.08 (+0.2, n=2309) | 2.21 (-1.8, n=4865) | 1.54 (-1.2, n=4478) |
| 0-24 h | 1.77 (-0.3, n=1842) | 0.98 (+0.0, n=941) | 1.99 (-1.6, n=1907) | 1.26 (-1.0, n=1798) |
| 25-48 h | 2.04 (-0.4, n=1499) | 1.03 (+0.2, n=770) | 2.26 (-1.8, n=1585) | 1.46 (-1.1, n=1455) |
| 49-72 h | 2.20 (-0.1, n=1155) | 1.31 (+0.6, n=598) | 2.47 (-1.9, n=1373) | 2.05 (-1.5, n=1225) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=1260) | 1.08 (+1.0, n=648) | 1.19 (-1.1, n=1362) | 1.35 (-1.0, n=1257) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.11 (-3.1, n=176) | 1.96 (-0.9, n=159) |
| Makarska | 2.99 (-3.0, n=1260) | 1.08 (-0.2, n=648) | 4.48 (-4.5, n=1362) | 2.08 (-2.1, n=1257) |
| Hvar | 1.01 (-0.3, n=1259) | 0.89 (-0.1, n=647) | 1.02 (-0.7, n=1360) | 1.30 (-0.9, n=1256) |
| Komiža | 1.92 (+1.2, n=555) | 1.36 (+0.1, n=282) | 1.85 (+0.9, n=605) | 1.18 (-0.2, n=549) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.21 mm (n=2241) | caught 61%, false 42%, 0.24 mm (n=1090) | caught 90%, false 64%, 0.27 mm (n=2420) | caught 52%, false 55%, 0.22 mm (n=2371) |
| 0-24 h | caught 36%, false 44%, 0.32 mm (n=916) | caught 63%, false 33%, 0.29 mm (n=446) | caught 91%, false 62%, 0.37 mm (n=950) | caught 59%, false 48%, 0.30 mm (n=940) |
| 25-48 h | caught 10%, false 73%, 0.19 mm (n=730) | caught 61%, false 50%, 0.29 mm (n=356) | caught 93%, false 61%, 0.28 mm (n=772) | caught 51%, false 56%, 0.24 mm (n=751) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=595) | caught 33%, false 70%, 0.11 mm (n=288) | caught 72%, false 82%, 0.12 mm (n=698) | caught 12%, false 92%, 0.08 mm (n=680) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.49 mm (n=5940) | caught 45%, false 35%, 0.46 mm (n=2880) | caught 79%, false 52%, 0.49 mm (n=6435) | caught 46%, false 40%, 0.48 mm (n=6285) |
| 0-24 h | caught 39%, false 29%, 0.73 mm (n=2460) | caught 48%, false 26%, 0.66 mm (n=1200) | caught 82%, false 43%, 0.64 mm (n=2550) | caught 51%, false 30%, 0.67 mm (n=2520) |
| 25-48 h | caught 17%, false 57%, 0.48 mm (n=1980) | caught 46%, false 40%, 0.42 mm (n=960) | caught 83%, false 53%, 0.53 mm (n=2100) | caught 46%, false 45%, 0.51 mm (n=2040) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1500) | caught 14%, false 82%, 0.20 mm (n=720) | caught 56%, false 78%, 0.21 mm (n=1785) | caught 17%, false 79%, 0.15 mm (n=1725) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.4, n=1206) | 1.70 (-0.5, n=648) | 1.73 (-0.9, n=1362) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
