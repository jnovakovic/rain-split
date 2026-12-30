# Forecast check

Updated 2026-12-30T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10055) | 1.21 (+0.2, n=5099) | 2.43 (-1.8, n=10697) | 1.62 (-1.2, n=10280) |
| 0-24 h | 2.11 (-0.1, n=3702) | 1.14 (+0.1, n=1871) | 2.28 (-1.7, n=3776) | 1.33 (-0.9, n=3658) |
| 25-48 h | 2.22 (-0.1, n=3359) | 1.19 (+0.2, n=1700) | 2.44 (-1.8, n=3445) | 1.47 (-1.0, n=3315) |
| 49-72 h | 2.31 (+0.1, n=2994) | 1.31 (+0.4, n=1528) | 2.58 (-1.9, n=3476) | 2.10 (-1.6, n=3307) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.35 (+2.3, n=2802) | 0.96 (+0.6, n=1422) | 1.66 (-1.6, n=2979) | 1.58 (-1.3, n=2868) |
| Sinj | 2.48 (-0.4, n=353) | 2.41 (+0.2, n=180) | 3.42 (-2.4, n=379) | 2.44 (+0.1, n=356) |
| Makarska | 3.15 (-3.1, n=2802) | 1.38 (+0.1, n=1422) | 4.47 (-4.5, n=2979) | 2.08 (-2.0, n=2868) |
| Hvar | 1.18 (-0.1, n=2801) | 1.07 (+0.1, n=1421) | 1.27 (-0.5, n=2977) | 1.33 (-0.9, n=2867) |
| Komiža | 1.98 (+1.5, n=1297) | 1.33 (-0.0, n=654) | 1.91 (+0.8, n=1383) | 1.13 (-0.1, n=1321) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5337) | caught 61%, false 42%, 0.10 mm (n=2638) | caught 90%, false 64%, 0.12 mm (n=5654) | caught 52%, false 55%, 0.09 mm (n=5593) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1948) | caught 63%, false 33%, 0.13 mm (n=962) | caught 91%, false 62%, 0.18 mm (n=1988) | caught 59%, false 48%, 0.14 mm (n=1972) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1762) | caught 61%, false 50%, 0.12 mm (n=872) | caught 93%, false 61%, 0.12 mm (n=1804) | caught 51%, false 56%, 0.10 mm (n=1783) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1627) | caught 33%, false 70%, 0.04 mm (n=804) | caught 72%, false 82%, 0.05 mm (n=1862) | caught 12%, false 92%, 0.03 mm (n=1838) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=13680) | caught 44%, false 35%, 0.20 mm (n=6750) | caught 78%, false 52%, 0.22 mm (n=14520) | caught 45%, false 41%, 0.21 mm (n=14340) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5040) | caught 48%, false 26%, 0.32 mm (n=2490) | caught 81%, false 43%, 0.32 mm (n=5145) | caught 50%, false 31%, 0.33 mm (n=5100) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4560) | caught 45%, false 40%, 0.18 mm (n=2250) | caught 81%, false 53%, 0.24 mm (n=4680) | caught 45%, false 46%, 0.23 mm (n=4620) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4080) | caught 12%, false 82%, 0.07 mm (n=2010) | caught 52%, false 79%, 0.08 mm (n=4695) | caught 16%, false 79%, 0.06 mm (n=4620) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.8, n=2625) | 1.75 (-1.0, n=1422) | 1.76 (-1.2, n=2979) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
