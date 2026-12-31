# Forecast check

Updated 2026-12-31T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=11327) | 1.18 (+0.2, n=5735) | 2.37 (-1.8, n=12024) | 1.58 (-1.2, n=11603) |
| 0-24 h | 2.04 (-0.1, n=4126) | 1.12 (+0.1, n=2083) | 2.24 (-1.7, n=4200) | 1.30 (-0.9, n=4082) |
| 25-48 h | 2.13 (-0.1, n=3783) | 1.16 (+0.2, n=1912) | 2.39 (-1.8, n=3869) | 1.42 (-1.0, n=3739) |
| 49-72 h | 2.21 (+0.0, n=3418) | 1.26 (+0.3, n=1740) | 2.50 (-1.9, n=3955) | 2.04 (-1.5, n=3782) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.26 (+2.2, n=3162) | 0.98 (+0.7, n=1602) | 1.60 (-1.5, n=3354) | 1.47 (-1.2, n=3243) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=430) | 2.29 (-0.0, n=405) |
| Makarska | 3.10 (-3.1, n=3162) | 1.36 (-0.1, n=1602) | 4.47 (-4.5, n=3354) | 2.13 (-2.0, n=3243) |
| Hvar | 1.09 (-0.1, n=3137) | 1.01 (+0.0, n=1589) | 1.20 (-0.5, n=3328) | 1.27 (-0.8, n=3217) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1558) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 65%, 0.08 mm (n=6057) | caught 61%, false 52%, 0.09 mm (n=2998) | caught 90%, false 76%, 0.13 mm (n=6404) | caught 51%, false 63%, 0.09 mm (n=6343) |
| 0-24 h | caught 37%, false 51%, 0.14 mm (n=2188) | caught 63%, false 38%, 0.12 mm (n=1082) | caught 91%, false 70%, 0.18 mm (n=2228) | caught 57%, false 50%, 0.13 mm (n=2212) |
| 25-48 h | caught 11%, false 81%, 0.07 mm (n=2002) | caught 63%, false 58%, 0.11 mm (n=992) | caught 93%, false 74%, 0.13 mm (n=2044) | caught 49%, false 61%, 0.09 mm (n=2023) |
| 49-72 h | caught 17%, false 89%, 0.02 mm (n=1867) | caught 36%, false 85%, 0.04 mm (n=924) | caught 76%, false 91%, 0.08 mm (n=2132) | caught 14%, false 96%, 0.04 mm (n=2108) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 42%, 0.20 mm (n=15480) | caught 37%, false 41%, 0.18 mm (n=7650) | caught 75%, false 58%, 0.21 mm (n=16395) | caught 43%, false 48%, 0.20 mm (n=16215) |
| 0-24 h | caught 37%, false 31%, 0.32 mm (n=5640) | caught 43%, false 28%, 0.29 mm (n=2790) | caught 79%, false 48%, 0.30 mm (n=5745) | caught 48%, false 35%, 0.30 mm (n=5700) |
| 25-48 h | caught 20%, false 56%, 0.19 mm (n=5160) | caught 37%, false 45%, 0.16 mm (n=2550) | caught 78%, false 58%, 0.23 mm (n=5280) | caught 42%, false 50%, 0.21 mm (n=5220) |
| 49-72 h | caught 20%, false 61%, 0.05 mm (n=4680) | caught 13%, false 79%, 0.07 mm (n=2310) | caught 58%, false 78%, 0.09 mm (n=5370) | caught 28%, false 73%, 0.06 mm (n=5295) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2955) | 1.83 (-0.9, n=1602) | 1.86 (-1.3, n=3354) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
