# Forecast check

Updated 2026-12-22T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.49 (-0.2, n=1400) | 1.02 (+0.3, n=761) | 1.53 (-1.2, n=1637) | 1.12 (-0.6, n=1280) |
| 0-24 h | 1.26 (-0.1, n=810) | 0.93 (+0.0, n=425) | 1.47 (-1.2, n=875) | 1.02 (-0.7, n=766) |
| 25-48 h | 1.68 (-0.4, n=467) | 0.99 (+0.3, n=254) | 1.54 (-1.2, n=553) | 1.22 (-0.8, n=423) |
| 49-72 h | 2.26 (+0.3, n=123) | 1.62 (+1.3, n=82) | 1.74 (-1.2, n=209) | 1.47 (+0.6, n=91) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.64 (+1.6, n=396) | 1.37 (+1.4, n=216) | 0.77 (-0.6, n=462) | 0.87 (-0.1, n=363) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.56 (-2.6, n=62) | 0.69 (-0.6, n=48) |
| Makarska | 2.31 (-2.3, n=396) | 1.08 (-0.2, n=216) | 3.30 (-3.3, n=462) | 1.79 (-1.8, n=363) |
| Hvar | 0.67 (-0.1, n=395) | 0.67 (-0.0, n=215) | 0.57 (-0.3, n=460) | 0.81 (-0.4, n=362) |
| Komiža | 1.20 (+0.9, n=159) | 1.00 (-0.3, n=84) | 1.06 (+0.8, n=191) | 1.02 (+0.2, n=144) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 25%, 0.73 mm (n=456) | caught 63%, false 24%, 0.88 mm (n=204) | caught 92%, false 45%, 0.83 mm (n=556) | caught 56%, false 40%, 0.72 mm (n=510) |
| 0-24 h | caught 37%, false 21%, 0.71 mm (n=312) | caught 64%, false 23%, 0.66 mm (n=144) | caught 92%, false 50%, 0.79 mm (n=352) | caught 61%, false 39%, 0.66 mm (n=336) |
| 25-48 h | caught 7%, false 50%, 0.74 mm (n=126) | caught 63%, false 27%, 1.36 mm (n=54) | caught 94%, false 35%, 0.92 mm (n=168) | caught 52%, false 41%, 0.82 mm (n=147) |
| 49-72 h | caught 0%, false 100%, 1.01 mm (n=18) | caught 40%, false 0%, 1.71 mm (n=6) | caught 83%, false 29%, 0.82 mm (n=36) | caught 15%, false 33%, 0.90 mm (n=27) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 26%, 1.57 mm (n=1650) | caught 52%, false 22%, 1.57 mm (n=750) | caught 87%, false 33%, 1.37 mm (n=1950) | caught 52%, false 29%, 1.47 mm (n=1815) |
| 0-24 h | caught 41%, false 21%, 1.58 mm (n=1020) | caught 52%, false 19%, 1.57 mm (n=480) | caught 85%, false 31%, 1.30 mm (n=1110) | caught 54%, false 24%, 1.44 mm (n=1080) |
| 25-48 h | caught 19%, false 45%, 1.55 mm (n=540) | caught 56%, false 27%, 1.48 mm (n=240) | caught 91%, false 35%, 1.51 mm (n=660) | caught 52%, false 36%, 1.55 mm (n=600) |
| 49-72 h | caught 14%, false 40%, 1.62 mm (n=90) | caught 28%, false 38%, 2.35 mm (n=30) | caught 86%, false 47%, 1.30 mm (n=180) | caught 28%, false 36%, 1.30 mm (n=135) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.2, n=396) | 2.08 (-0.3, n=216) | 2.45 (-1.7, n=462) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
