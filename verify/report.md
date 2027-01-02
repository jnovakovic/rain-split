# Forecast check

Updated 2027-01-02T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=13115) | 1.16 (+0.1, n=6574) | 2.31 (-1.7, n=13887) | 1.55 (-1.1, n=13465) |
| 0-24 h | 1.99 (-0.2, n=4722) | 1.12 (+0.1, n=2326) | 2.19 (-1.6, n=4796) | 1.27 (-0.9, n=4678) |
| 25-48 h | 2.09 (-0.2, n=4379) | 1.14 (+0.1, n=2210) | 2.33 (-1.8, n=4465) | 1.39 (-1.0, n=4335) |
| 49-72 h | 2.18 (-0.1, n=4014) | 1.24 (+0.2, n=2038) | 2.42 (-1.8, n=4626) | 2.01 (-1.6, n=4452) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=3666) | 0.95 (+0.7, n=1839) | 1.53 (-1.4, n=3879) | 1.41 (-1.1, n=3768) |
| Sinj | 2.29 (-0.6, n=461) | 2.11 (+0.1, n=232) | 3.28 (-2.5, n=493) | 2.19 (-0.2, n=467) |
| Makarska | 3.17 (-3.1, n=3666) | 1.35 (-0.2, n=1839) | 4.38 (-4.4, n=3879) | 2.18 (-2.1, n=3768) |
| Hvar | 1.06 (-0.1, n=3641) | 1.02 (-0.0, n=1826) | 1.18 (-0.4, n=3852) | 1.23 (-0.8, n=3742) |
| Komiža | 1.74 (+1.3, n=1681) | 1.27 (-0.2, n=838) | 1.68 (+0.7, n=1784) | 1.04 (-0.1, n=1720) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 45%, false 52%, 0.11 mm (n=7065) | caught 68%, false 54%, 0.12 mm (n=3472) | caught 93%, false 75%, 0.20 mm (n=7454) | caught 63%, false 58%, 0.11 mm (n=7393) |
| 0-24 h | caught 44%, false 49%, 0.15 mm (n=2524) | caught 67%, false 44%, 0.14 mm (n=1220) | caught 93%, false 72%, 0.24 mm (n=2564) | caught 64%, false 48%, 0.14 mm (n=2548) |
| 25-48 h | caught 38%, false 54%, 0.10 mm (n=2338) | caught 73%, false 58%, 0.13 mm (n=1160) | caught 95%, false 74%, 0.21 mm (n=2380) | caught 62%, false 52%, 0.11 mm (n=2359) |
| 49-72 h | caught 61%, false 55%, 0.06 mm (n=2203) | caught 63%, false 66%, 0.08 mm (n=1092) | caught 91%, false 82%, 0.15 mm (n=2510) | caught 61%, false 76%, 0.08 mm (n=2486) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 32%, 0.24 mm (n=18000) | caught 44%, false 36%, 0.22 mm (n=8835) | caught 78%, false 55%, 0.26 mm (n=19020) | caught 48%, false 40%, 0.23 mm (n=18840) |
| 0-24 h | caught 40%, false 27%, 0.35 mm (n=6480) | caught 46%, false 29%, 0.31 mm (n=3135) | caught 80%, false 48%, 0.33 mm (n=6585) | caught 50%, false 31%, 0.33 mm (n=6540) |
| 25-48 h | caught 31%, false 37%, 0.23 mm (n=6000) | caught 47%, false 38%, 0.20 mm (n=2970) | caught 80%, false 55%, 0.28 mm (n=6120) | caught 47%, false 40%, 0.24 mm (n=6060) |
| 49-72 h | caught 35%, false 36%, 0.13 mm (n=5520) | caught 38%, false 45%, 0.14 mm (n=2730) | caught 73%, false 64%, 0.17 mm (n=6315) | caught 45%, false 53%, 0.13 mm (n=6240) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.5, n=3417) | 1.84 (-0.9, n=1839) | 1.88 (-1.3, n=3879) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
