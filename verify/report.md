# Forecast check

Updated 2027-01-02T12:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.2, n=12983) | 1.16 (+0.1, n=6519) | 2.32 (-1.8, n=13731) | 1.56 (-1.2, n=13333) |
| 0-24 h | 2.00 (-0.2, n=4678) | 1.12 (+0.1, n=2315) | 2.20 (-1.6, n=4739) | 1.27 (-0.9, n=4634) |
| 25-48 h | 2.10 (-0.2, n=4335) | 1.14 (+0.1, n=2188) | 2.34 (-1.8, n=4421) | 1.40 (-1.0, n=4291) |
| 49-72 h | 2.18 (-0.1, n=3970) | 1.24 (+0.2, n=2016) | 2.44 (-1.9, n=4571) | 2.02 (-1.6, n=4408) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=3630) | 0.94 (+0.6, n=1824) | 1.54 (-1.5, n=3837) | 1.41 (-1.2, n=3732) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=481) | 2.23 (-0.2, n=455) |
| Makarska | 3.18 (-3.1, n=3630) | 1.36 (-0.2, n=1824) | 4.40 (-4.4, n=3837) | 2.19 (-2.1, n=3732) |
| Hvar | 1.06 (-0.1, n=3605) | 1.02 (-0.0, n=1811) | 1.19 (-0.4, n=3810) | 1.24 (-0.8, n=3706) |
| Komiža | 1.75 (+1.3, n=1669) | 1.28 (-0.2, n=833) | 1.69 (+0.7, n=1766) | 1.04 (-0.1, n=1708) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 61%, 0.09 mm (n=6993) | caught 66%, false 59%, 0.11 mm (n=3442) | caught 92%, false 78%, 0.19 mm (n=7370) | caught 57%, false 64%, 0.10 mm (n=7321) |
| 0-24 h | caught 40%, false 54%, 0.15 mm (n=2500) | caught 65%, false 47%, 0.14 mm (n=1214) | caught 92%, false 74%, 0.23 mm (n=2534) | caught 60%, false 53%, 0.13 mm (n=2524) |
| 25-48 h | caught 26%, false 68%, 0.08 mm (n=2314) | caught 68%, false 65%, 0.12 mm (n=1148) | caught 94%, false 77%, 0.20 mm (n=2356) | caught 55%, false 60%, 0.10 mm (n=2335) |
| 49-72 h | caught 51%, false 69%, 0.04 mm (n=2179) | caught 65%, false 74%, 0.06 mm (n=1080) | caught 87%, false 88%, 0.14 mm (n=2480) | caught 49%, false 85%, 0.07 mm (n=2462) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 36%, 0.21 mm (n=17820) | caught 42%, false 39%, 0.20 mm (n=8760) | caught 77%, false 57%, 0.24 mm (n=18810) | caught 45%, false 43%, 0.20 mm (n=18660) |
| 0-24 h | caught 39%, false 29%, 0.32 mm (n=6420) | caught 45%, false 30%, 0.30 mm (n=3120) | caught 79%, false 50%, 0.32 mm (n=6510) | caught 48%, false 33%, 0.30 mm (n=6480) |
| 25-48 h | caught 26%, false 43%, 0.20 mm (n=5940) | caught 42%, false 43%, 0.18 mm (n=2940) | caught 78%, false 58%, 0.26 mm (n=6060) | caught 44%, false 44%, 0.21 mm (n=6000) |
| 49-72 h | caught 30%, false 43%, 0.09 mm (n=5460) | caught 35%, false 51%, 0.10 mm (n=2700) | caught 69%, false 68%, 0.13 mm (n=6240) | caught 42%, false 58%, 0.10 mm (n=6180) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3384) | 1.82 (-0.9, n=1824) | 1.86 (-1.3, n=3837) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
