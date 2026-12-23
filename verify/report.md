# Forecast check

Updated 2026-12-23T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.85 (-0.3, n=2720) | 1.12 (+0.3, n=1421) | 1.83 (-1.4, n=3009) | 1.38 (-0.9, n=2630) |
| 0-24 h | 1.60 (-0.3, n=1250) | 0.98 (+0.1, n=645) | 1.67 (-1.3, n=1311) | 1.20 (-0.9, n=1206) |
| 25-48 h | 1.96 (-0.5, n=907) | 1.03 (+0.3, n=474) | 1.87 (-1.4, n=993) | 1.41 (-1.0, n=863) |
| 49-72 h | 2.24 (-0.1, n=563) | 1.58 (+1.0, n=302) | 2.07 (-1.5, n=705) | 1.72 (-0.9, n=561) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.83 (+1.8, n=756) | 1.31 (+1.3, n=396) | 0.89 (-0.8, n=837) | 0.91 (-0.3, n=732) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.69 (-2.7, n=101) | 1.31 (-0.7, n=85) |
| Makarska | 2.80 (-2.8, n=756) | 1.15 (-0.1, n=396) | 3.69 (-3.7, n=837) | 1.99 (-2.0, n=732) |
| Hvar | 1.00 (-0.5, n=755) | 0.84 (-0.0, n=395) | 0.89 (-0.6, n=835) | 1.31 (-0.9, n=731) |
| Komiža | 1.72 (+0.9, n=363) | 1.29 (+0.1, n=186) | 1.64 (+0.8, n=399) | 1.26 (-0.1, n=350) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.37 mm (n=1233) | caught 61%, false 40%, 0.45 mm (n=586) | caught 90%, false 64%, 0.47 mm (n=1370) | caught 52%, false 55%, 0.39 mm (n=1321) |
| 0-24 h | caught 36%, false 44%, 0.51 mm (n=580) | caught 63%, false 30%, 0.46 mm (n=278) | caught 91%, false 61%, 0.57 mm (n=614) | caught 59%, false 48%, 0.47 mm (n=604) |
| 25-48 h | caught 10%, false 72%, 0.35 mm (n=394) | caught 61%, false 50%, 0.55 mm (n=188) | caught 93%, false 60%, 0.49 mm (n=436) | caught 51%, false 56%, 0.43 mm (n=415) |
| 49-72 h | caught 11%, false 60%, 0.10 mm (n=259) | caught 33%, false 70%, 0.27 mm (n=120) | caught 72%, false 82%, 0.26 mm (n=320) | caught 12%, false 91%, 0.17 mm (n=302) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.84 mm (n=3420) | caught 50%, false 35%, 0.80 mm (n=1620) | caught 87%, false 52%, 0.80 mm (n=3810) | caught 51%, false 40%, 0.80 mm (n=3660) |
| 0-24 h | caught 41%, false 29%, 1.09 mm (n=1620) | caught 51%, false 25%, 0.99 mm (n=780) | caught 85%, false 42%, 0.94 mm (n=1710) | caught 54%, false 30%, 0.99 mm (n=1680) |
| 25-48 h | caught 19%, false 57%, 0.81 mm (n=1140) | caught 54%, false 40%, 0.72 mm (n=540) | caught 90%, false 53%, 0.87 mm (n=1260) | caught 51%, false 45%, 0.85 mm (n=1200) |
| 49-72 h | caught 10%, false 80%, 0.27 mm (n=660) | caught 25%, false 82%, 0.45 mm (n=300) | caught 82%, false 78%, 0.41 mm (n=840) | caught 28%, false 78%, 0.29 mm (n=780) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.83 (-0.1, n=744) | 1.68 (-0.2, n=396) | 1.78 (-1.1, n=837) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
