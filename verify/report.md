# Forecast check

Updated 2026-12-25T14:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4839) | 1.08 (+0.1, n=2483) | 2.21 (-1.8, n=5216) | 1.54 (-1.2, n=4838) |
| 0-24 h | 1.75 (-0.3, n=1953) | 0.98 (-0.0, n=999) | 2.01 (-1.6, n=2009) | 1.26 (-1.0, n=1914) |
| 25-48 h | 2.00 (-0.5, n=1615) | 1.04 (+0.1, n=828) | 2.26 (-1.8, n=1701) | 1.46 (-1.1, n=1571) |
| 49-72 h | 2.13 (-0.2, n=1271) | 1.28 (+0.5, n=656) | 2.43 (-1.9, n=1506) | 2.02 (-1.5, n=1353) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=1343) | 1.06 (+1.0, n=690) | 1.20 (-1.1, n=1448) | 1.36 (-1.0, n=1344) |
| Sinj | 2.08 (-1.3, n=173) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=188) | 1.89 (-0.9, n=171) |
| Makarska | 3.00 (-3.0, n=1343) | 1.12 (-0.3, n=690) | 4.54 (-4.5, n=1448) | 2.14 (-2.1, n=1344) |
| Hvar | 0.99 (-0.3, n=1342) | 0.89 (-0.1, n=689) | 1.02 (-0.7, n=1446) | 1.27 (-0.8, n=1343) |
| Komiža | 1.75 (+1.1, n=638) | 1.32 (-0.0, n=324) | 1.70 (+0.8, n=686) | 1.11 (-0.2, n=636) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.19 mm (n=2407) | caught 61%, false 42%, 0.22 mm (n=1174) | caught 90%, false 64%, 0.25 mm (n=2592) | caught 52%, false 55%, 0.20 mm (n=2545) |
| 0-24 h | caught 36%, false 44%, 0.31 mm (n=970) | caught 63%, false 33%, 0.27 mm (n=474) | caught 91%, false 62%, 0.35 mm (n=1002) | caught 59%, false 48%, 0.28 mm (n=996) |
| 25-48 h | caught 10%, false 73%, 0.18 mm (n=786) | caught 61%, false 50%, 0.27 mm (n=384) | caught 93%, false 61%, 0.26 mm (n=828) | caught 51%, false 56%, 0.22 mm (n=807) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=651) | caught 33%, false 70%, 0.10 mm (n=316) | caught 72%, false 82%, 0.11 mm (n=762) | caught 12%, false 92%, 0.07 mm (n=742) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.46 mm (n=6355) | caught 45%, false 35%, 0.43 mm (n=3090) | caught 79%, false 52%, 0.46 mm (n=6865) | caught 46%, false 40%, 0.45 mm (n=6720) |
| 0-24 h | caught 39%, false 29%, 0.69 mm (n=2595) | caught 48%, false 26%, 0.62 mm (n=1270) | caught 82%, false 43%, 0.61 mm (n=2680) | caught 51%, false 30%, 0.64 mm (n=2660) |
| 25-48 h | caught 17%, false 57%, 0.44 mm (n=2120) | caught 46%, false 40%, 0.39 mm (n=1030) | caught 83%, false 53%, 0.50 mm (n=2240) | caught 46%, false 45%, 0.48 mm (n=2180) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1640) | caught 14%, false 82%, 0.18 mm (n=790) | caught 56%, false 78%, 0.19 mm (n=1945) | caught 17%, false 79%, 0.14 mm (n=1880) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.4, n=1282) | 1.70 (-0.5, n=690) | 1.72 (-1.0, n=1448) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
