# Forecast check

Updated 2026-12-27T15:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=6944) | 1.14 (+0.1, n=3533) | 2.48 (-2.0, n=7433) | 1.61 (-1.2, n=7022) |
| 0-24 h | 1.95 (-0.2, n=2658) | 1.06 (-0.1, n=1349) | 2.24 (-1.8, n=2735) | 1.33 (-1.0, n=2614) |
| 25-48 h | 2.12 (-0.3, n=2315) | 1.11 (+0.0, n=1178) | 2.51 (-2.1, n=2401) | 1.48 (-1.1, n=2271) |
| 49-72 h | 2.21 (-0.0, n=1971) | 1.29 (+0.2, n=1006) | 2.72 (-2.2, n=2297) | 2.11 (-1.6, n=2137) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=1932) | 0.97 (+0.8, n=984) | 1.59 (-1.6, n=2067) | 1.54 (-1.2, n=1956) |
| Sinj | 2.14 (-1.1, n=246) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=265) | 1.92 (-0.6, n=245) |
| Makarska | 3.15 (-3.1, n=1932) | 1.26 (-0.4, n=984) | 4.92 (-4.9, n=2067) | 2.21 (-2.2, n=1956) |
| Hvar | 1.03 (-0.2, n=1931) | 1.02 (-0.1, n=983) | 1.12 (-0.6, n=2065) | 1.28 (-0.8, n=1955) |
| Komiža | 1.90 (+1.4, n=903) | 1.34 (-0.1, n=456) | 1.79 (+0.7, n=969) | 1.14 (-0.0, n=910) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3585) | caught 61%, false 42%, 0.15 mm (n=1762) | caught 90%, false 64%, 0.17 mm (n=3830) | caught 52%, false 55%, 0.14 mm (n=3769) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1364) | caught 63%, false 33%, 0.19 mm (n=670) | caught 91%, false 62%, 0.25 mm (n=1406) | caught 59%, false 48%, 0.20 mm (n=1388) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1178) | caught 61%, false 50%, 0.18 mm (n=580) | caught 93%, false 61%, 0.18 mm (n=1220) | caught 51%, false 56%, 0.15 mm (n=1199) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1043) | caught 33%, false 70%, 0.06 mm (n=512) | caught 72%, false 82%, 0.07 mm (n=1204) | caught 12%, false 92%, 0.04 mm (n=1182) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.32 mm (n=9300) | caught 45%, false 35%, 0.29 mm (n=4560) | caught 79%, false 52%, 0.31 mm (n=9960) | caught 46%, false 41%, 0.31 mm (n=9780) |
| 0-24 h | caught 39%, false 29%, 0.50 mm (n=3580) | caught 48%, false 26%, 0.45 mm (n=1760) | caught 82%, false 43%, 0.44 mm (n=3690) | caught 51%, false 31%, 0.46 mm (n=3640) |
| 25-48 h | caught 17%, false 57%, 0.30 mm (n=3100) | caught 46%, false 40%, 0.26 mm (n=1520) | caught 83%, false 53%, 0.35 mm (n=3220) | caught 46%, false 46%, 0.33 mm (n=3160) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2620) | caught 14%, false 82%, 0.11 mm (n=1280) | caught 56%, false 79%, 0.12 mm (n=3050) | caught 17%, false 79%, 0.09 mm (n=2980) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.05 (-0.9, n=1822) | 1.89 (-1.0, n=984) | 1.97 (-1.4, n=2067) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
