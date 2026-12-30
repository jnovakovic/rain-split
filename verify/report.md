# Forecast check

Updated 2026-12-30T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.15 (-0.0, n=9362) | 1.20 (+0.2, n=4751) | 2.47 (-1.8, n=9962) | 1.60 (-1.2, n=9558) |
| 0-24 h | 2.06 (-0.1, n=3470) | 1.13 (+0.1, n=1755) | 2.29 (-1.7, n=3537) | 1.32 (-0.9, n=3426) |
| 25-48 h | 2.17 (-0.1, n=3127) | 1.19 (+0.2, n=1584) | 2.49 (-1.9, n=3213) | 1.44 (-1.0, n=3083) |
| 49-72 h | 2.25 (+0.1, n=2765) | 1.32 (+0.3, n=1412) | 2.66 (-2.0, n=3212) | 2.09 (-1.6, n=3049) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.28 (+2.3, n=2611) | 0.93 (+0.6, n=1326) | 1.69 (-1.6, n=2776) | 1.61 (-1.4, n=2669) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=354) | 2.25 (-0.2, n=331) |
| Makarska | 3.06 (-3.0, n=2611) | 1.34 (-0.0, n=1326) | 4.57 (-4.6, n=2776) | 2.08 (-2.0, n=2669) |
| Hvar | 1.12 (+0.0, n=2610) | 1.12 (+0.1, n=1325) | 1.27 (-0.4, n=2774) | 1.24 (-0.7, n=2668) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1282) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4953) | caught 61%, false 42%, 0.11 mm (n=2446) | caught 90%, false 64%, 0.12 mm (n=5248) | caught 52%, false 55%, 0.10 mm (n=5195) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1820) | caught 63%, false 33%, 0.14 mm (n=898) | caught 91%, false 62%, 0.19 mm (n=1856) | caught 59%, false 48%, 0.15 mm (n=1844) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1634) | caught 61%, false 50%, 0.13 mm (n=808) | caught 93%, false 61%, 0.13 mm (n=1676) | caught 51%, false 56%, 0.11 mm (n=1655) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1499) | caught 33%, false 70%, 0.04 mm (n=740) | caught 72%, false 82%, 0.05 mm (n=1716) | caught 12%, false 92%, 0.03 mm (n=1696) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12720) | caught 44%, false 35%, 0.21 mm (n=6270) | caught 78%, false 52%, 0.23 mm (n=13505) | caught 45%, false 41%, 0.22 mm (n=13345) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4720) | caught 48%, false 26%, 0.34 mm (n=2330) | caught 81%, false 43%, 0.34 mm (n=4815) | caught 50%, false 31%, 0.35 mm (n=4780) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4240) | caught 45%, false 40%, 0.19 mm (n=2090) | caught 81%, false 53%, 0.26 mm (n=4360) | caught 45%, false 46%, 0.24 mm (n=4300) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3760) | caught 12%, false 82%, 0.08 mm (n=1850) | caught 52%, false 79%, 0.09 mm (n=4330) | caught 16%, false 79%, 0.06 mm (n=4265) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2449) | 1.79 (-1.0, n=1326) | 1.79 (-1.2, n=2776) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
