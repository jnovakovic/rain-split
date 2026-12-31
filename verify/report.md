# Forecast check

Updated 2026-12-31T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10559) | 1.19 (+0.2, n=5351) | 2.42 (-1.8, n=11221) | 1.61 (-1.2, n=10805) |
| 0-24 h | 2.11 (-0.2, n=3870) | 1.13 (+0.1, n=1955) | 2.28 (-1.7, n=3943) | 1.33 (-0.9, n=3826) |
| 25-48 h | 2.22 (-0.1, n=3527) | 1.17 (+0.2, n=1784) | 2.44 (-1.8, n=3613) | 1.45 (-1.0, n=3483) |
| 49-72 h | 2.30 (+0.1, n=3162) | 1.28 (+0.3, n=1612) | 2.56 (-1.9, n=3665) | 2.08 (-1.6, n=3496) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.32 (+2.3, n=2958) | 0.96 (+0.6, n=1500) | 1.64 (-1.6, n=3140) | 1.52 (-1.2, n=3031) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.39 (-2.4, n=393) | 2.42 (+0.1, n=368) |
| Makarska | 3.21 (-3.2, n=2958) | 1.36 (+0.0, n=1500) | 4.49 (-4.5, n=3140) | 2.12 (-2.0, n=3031) |
| Hvar | 1.14 (-0.1, n=2945) | 1.04 (+0.1, n=1493) | 1.23 (-0.5, n=3126) | 1.31 (-0.9, n=3017) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1422) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5649) | caught 61%, false 45%, 0.10 mm (n=2794) | caught 90%, false 66%, 0.11 mm (n=5976) | caught 52%, false 57%, 0.09 mm (n=5919) |
| 0-24 h | caught 36%, false 44%, 0.14 mm (n=2052) | caught 63%, false 35%, 0.13 mm (n=1014) | caught 91%, false 62%, 0.17 mm (n=2090) | caught 59%, false 48%, 0.14 mm (n=2076) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1866) | caught 61%, false 52%, 0.11 mm (n=924) | caught 93%, false 62%, 0.12 mm (n=1908) | caught 51%, false 57%, 0.10 mm (n=1887) |
| 49-72 h | caught 11%, false 60%, 0.01 mm (n=1731) | caught 33%, false 77%, 0.04 mm (n=856) | caught 72%, false 86%, 0.05 mm (n=1978) | caught 12%, false 94%, 0.03 mm (n=1956) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.20 mm (n=14460) | caught 44%, false 38%, 0.19 mm (n=7140) | caught 78%, false 54%, 0.21 mm (n=15325) | caught 45%, false 45%, 0.20 mm (n=15155) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5300) | caught 48%, false 27%, 0.30 mm (n=2620) | caught 81%, false 43%, 0.30 mm (n=5400) | caught 50%, false 32%, 0.32 mm (n=5360) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4820) | caught 45%, false 42%, 0.17 mm (n=2380) | caught 81%, false 54%, 0.23 mm (n=4940) | caught 45%, false 48%, 0.22 mm (n=4880) |
| 49-72 h | caught 6%, false 82%, 0.05 mm (n=4340) | caught 12%, false 85%, 0.07 mm (n=2140) | caught 52%, false 82%, 0.08 mm (n=4985) | caught 16%, false 85%, 0.05 mm (n=4915) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2768) | 1.77 (-0.9, n=1500) | 1.77 (-1.2, n=3140) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
