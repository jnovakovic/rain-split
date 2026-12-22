# Forecast check

Updated 2026-12-22T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.51 (-0.1, n=1544) | 1.03 (+0.3, n=833) | 1.51 (-1.1, n=1801) | 1.13 (-0.6, n=1412) |
| 0-24 h | 1.28 (-0.1, n=858) | 0.93 (+0.1, n=449) | 1.46 (-1.2, n=931) | 1.02 (-0.7, n=814) |
| 25-48 h | 1.67 (-0.3, n=515) | 0.98 (+0.3, n=278) | 1.51 (-1.1, n=601) | 1.23 (-0.7, n=471) |
| 49-72 h | 2.20 (+0.4, n=171) | 1.60 (+1.4, n=106) | 1.66 (-1.1, n=269) | 1.46 (+0.8, n=127) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.62 (+1.6, n=432) | 1.35 (+1.3, n=234) | 0.74 (-0.6, n=504) | 0.88 (-0.1, n=396) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.55 (-2.5, n=63) | 0.69 (-0.6, n=48) |
| Makarska | 2.30 (-2.3, n=432) | 1.09 (-0.1, n=234) | 3.22 (-3.2, n=504) | 1.69 (-1.6, n=396) |
| Hvar | 0.75 (-0.1, n=431) | 0.71 (+0.0, n=233) | 0.61 (-0.3, n=502) | 0.90 (-0.3, n=395) |
| Komiža | 1.30 (+1.0, n=195) | 1.02 (-0.1, n=102) | 1.09 (+0.9, n=228) | 1.07 (+0.2, n=177) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 36%, 0.80 mm (n=489) | caught 63%, false 30%, 0.85 mm (n=219) | caught 92%, false 47%, 0.81 mm (n=595) | caught 56%, false 45%, 0.78 mm (n=543) |
| 0-24 h | caught 37%, false 30%, 0.81 mm (n=324) | caught 64%, false 25%, 0.64 mm (n=150) | caught 93%, false 51%, 0.80 mm (n=367) | caught 61%, false 43%, 0.71 mm (n=348) |
| 25-48 h | caught 7%, false 67%, 0.81 mm (n=138) | caught 63%, false 39%, 1.26 mm (n=60) | caught 94%, false 39%, 0.88 mm (n=180) | caught 52%, false 48%, 0.92 mm (n=159) |
| 49-72 h | caught 0%, false 100%, 0.68 mm (n=27) | caught 40%, false 50%, 1.65 mm (n=9) | caught 83%, false 50%, 0.66 mm (n=48) | caught 15%, false 71%, 0.83 mm (n=36) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 1.55 mm (n=1815) | caught 52%, false 29%, 1.50 mm (n=825) | caught 87%, false 39%, 1.32 mm (n=2145) | caught 52%, false 35%, 1.44 mm (n=1980) |
| 0-24 h | caught 41%, false 28%, 1.61 mm (n=1080) | caught 52%, false 24%, 1.51 mm (n=510) | caught 86%, false 33%, 1.31 mm (n=1185) | caught 54%, false 29%, 1.45 mm (n=1140) |
| 25-48 h | caught 20%, false 55%, 1.51 mm (n=600) | caught 57%, false 36%, 1.42 mm (n=270) | caught 90%, false 41%, 1.43 mm (n=720) | caught 53%, false 43%, 1.53 mm (n=660) |
| 49-72 h | caught 12%, false 65%, 1.20 mm (n=135) | caught 30%, false 57%, 1.98 mm (n=45) | caught 85%, false 59%, 1.06 mm (n=240) | caught 28%, false 49%, 1.06 mm (n=180) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.20 (+0.0, n=432) | 2.04 (-0.1, n=234) | 2.35 (-1.6, n=504) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
