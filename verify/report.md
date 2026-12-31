# Forecast check

Updated 2026-12-31T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10523) | 1.19 (+0.2, n=5333) | 2.42 (-1.8, n=11188) | 1.61 (-1.2, n=10766) |
| 0-24 h | 2.12 (-0.2, n=3858) | 1.13 (+0.1, n=1949) | 2.28 (-1.7, n=3934) | 1.33 (-0.9, n=3814) |
| 25-48 h | 2.22 (-0.1, n=3515) | 1.17 (+0.2, n=1778) | 2.43 (-1.8, n=3601) | 1.46 (-1.0, n=3471) |
| 49-72 h | 2.30 (+0.1, n=3150) | 1.28 (+0.3, n=1606) | 2.56 (-1.9, n=3653) | 2.08 (-1.6, n=3481) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.32 (+2.3, n=2946) | 0.96 (+0.6, n=1494) | 1.64 (-1.6, n=3129) | 1.52 (-1.3, n=3018) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.39 (-2.4, n=393) | 2.42 (+0.1, n=368) |
| Makarska | 3.21 (-3.2, n=2946) | 1.36 (+0.0, n=1494) | 4.49 (-4.5, n=3129) | 2.11 (-2.0, n=3018) |
| Hvar | 1.15 (-0.1, n=2933) | 1.04 (+0.1, n=1487) | 1.23 (-0.5, n=3115) | 1.31 (-0.9, n=3004) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1422) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5625) | caught 61%, false 43%, 0.10 mm (n=2782) | caught 90%, false 66%, 0.11 mm (n=5954) | caught 52%, false 57%, 0.09 mm (n=5893) |
| 0-24 h | caught 36%, false 44%, 0.14 mm (n=2044) | caught 63%, false 34%, 0.13 mm (n=1010) | caught 91%, false 62%, 0.17 mm (n=2084) | caught 59%, false 48%, 0.14 mm (n=2068) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1858) | caught 61%, false 52%, 0.11 mm (n=920) | caught 93%, false 61%, 0.12 mm (n=1900) | caught 51%, false 57%, 0.10 mm (n=1879) |
| 49-72 h | caught 11%, false 60%, 0.01 mm (n=1723) | caught 33%, false 73%, 0.04 mm (n=852) | caught 72%, false 85%, 0.05 mm (n=1970) | caught 12%, false 94%, 0.03 mm (n=1946) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.20 mm (n=14400) | caught 44%, false 37%, 0.19 mm (n=7110) | caught 78%, false 54%, 0.21 mm (n=15270) | caught 45%, false 44%, 0.20 mm (n=15090) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5280) | caught 48%, false 26%, 0.30 mm (n=2610) | caught 81%, false 43%, 0.30 mm (n=5385) | caught 50%, false 32%, 0.32 mm (n=5340) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4800) | caught 45%, false 42%, 0.17 mm (n=2370) | caught 81%, false 54%, 0.23 mm (n=4920) | caught 45%, false 48%, 0.22 mm (n=4860) |
| 49-72 h | caught 6%, false 82%, 0.05 mm (n=4320) | caught 12%, false 84%, 0.07 mm (n=2130) | caught 52%, false 81%, 0.08 mm (n=4965) | caught 16%, false 84%, 0.05 mm (n=4890) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2757) | 1.77 (-0.9, n=1494) | 1.77 (-1.2, n=3129) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
