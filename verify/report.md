# Forecast check

Updated 2026-12-25T08:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=4592) | 1.07 (+0.2, n=2357) | 2.22 (-1.8, n=4953) | 1.55 (-1.2, n=4574) |
| 0-24 h | 1.78 (-0.3, n=1874) | 0.97 (+0.0, n=957) | 2.00 (-1.6, n=1923) | 1.27 (-1.0, n=1830) |
| 25-48 h | 2.04 (-0.4, n=1531) | 1.02 (+0.2, n=786) | 2.27 (-1.8, n=1617) | 1.46 (-1.1, n=1487) |
| 49-72 h | 2.20 (-0.1, n=1187) | 1.29 (+0.5, n=614) | 2.46 (-1.9, n=1413) | 2.06 (-1.5, n=1257) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=1284) | 1.07 (+1.0, n=660) | 1.20 (-1.1, n=1384) | 1.37 (-1.0, n=1281) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.11 (-3.1, n=176) | 1.96 (-0.9, n=159) |
| Makarska | 3.03 (-3.0, n=1284) | 1.08 (-0.2, n=660) | 4.51 (-4.5, n=1384) | 2.11 (-2.1, n=1281) |
| Hvar | 1.00 (-0.3, n=1283) | 0.88 (-0.1, n=659) | 1.01 (-0.7, n=1382) | 1.29 (-0.9, n=1280) |
| Komiža | 1.88 (+1.2, n=579) | 1.34 (+0.1, n=294) | 1.82 (+0.9, n=627) | 1.15 (-0.2, n=573) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.20 mm (n=2289) | caught 61%, false 42%, 0.24 mm (n=1114) | caught 90%, false 64%, 0.27 mm (n=2464) | caught 52%, false 55%, 0.21 mm (n=2419) |
| 0-24 h | caught 36%, false 44%, 0.32 mm (n=932) | caught 63%, false 33%, 0.28 mm (n=454) | caught 91%, false 62%, 0.37 mm (n=958) | caught 59%, false 48%, 0.29 mm (n=956) |
| 25-48 h | caught 10%, false 73%, 0.19 mm (n=746) | caught 61%, false 50%, 0.28 mm (n=364) | caught 93%, false 61%, 0.28 mm (n=788) | caught 51%, false 56%, 0.23 mm (n=767) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=611) | caught 33%, false 70%, 0.11 mm (n=296) | caught 72%, false 82%, 0.12 mm (n=718) | caught 12%, false 92%, 0.08 mm (n=696) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.48 mm (n=6060) | caught 45%, false 35%, 0.45 mm (n=2940) | caught 79%, false 52%, 0.48 mm (n=6545) | caught 46%, false 40%, 0.47 mm (n=6405) |
| 0-24 h | caught 39%, false 29%, 0.72 mm (n=2500) | caught 48%, false 26%, 0.65 mm (n=1220) | caught 82%, false 43%, 0.64 mm (n=2570) | caught 51%, false 30%, 0.66 mm (n=2560) |
| 25-48 h | caught 17%, false 57%, 0.47 mm (n=2020) | caught 46%, false 40%, 0.41 mm (n=980) | caught 83%, false 53%, 0.52 mm (n=2140) | caught 46%, false 45%, 0.50 mm (n=2080) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1540) | caught 14%, false 82%, 0.20 mm (n=740) | caught 56%, false 78%, 0.20 mm (n=1835) | caught 17%, false 79%, 0.15 mm (n=1765) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.4, n=1228) | 1.70 (-0.5, n=660) | 1.72 (-0.9, n=1384) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
