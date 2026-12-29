# Forecast check

Updated 2026-12-29T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=9008) | 1.17 (+0.1, n=4565) | 2.48 (-1.9, n=9585) | 1.61 (-1.2, n=9170) |
| 0-24 h | 2.01 (-0.1, n=3346) | 1.09 (-0.0, n=1693) | 2.28 (-1.7, n=3423) | 1.32 (-1.0, n=3302) |
| 25-48 h | 2.12 (-0.1, n=3003) | 1.15 (+0.1, n=1522) | 2.50 (-1.9, n=3089) | 1.45 (-1.0, n=2959) |
| 49-72 h | 2.22 (+0.1, n=2659) | 1.29 (+0.3, n=1350) | 2.68 (-2.1, n=3073) | 2.11 (-1.6, n=2909) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=2508) | 0.94 (+0.6, n=1272) | 1.71 (-1.7, n=2667) | 1.62 (-1.4, n=2556) |
| Sinj | 2.33 (-0.8, n=318) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=341) | 2.18 (-0.4, n=319) |
| Makarska | 3.02 (-3.0, n=2508) | 1.30 (-0.1, n=1272) | 4.64 (-4.6, n=2667) | 2.09 (-2.0, n=2556) |
| Hvar | 1.08 (-0.0, n=2507) | 1.06 (-0.0, n=1271) | 1.22 (-0.6, n=2665) | 1.27 (-0.8, n=2555) |
| Komiža | 2.05 (+1.5, n=1167) | 1.38 (-0.0, n=588) | 1.95 (+0.8, n=1245) | 1.16 (-0.0, n=1184) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4737) | caught 61%, false 42%, 0.11 mm (n=2338) | caught 90%, false 64%, 0.13 mm (n=5030) | caught 52%, false 55%, 0.10 mm (n=4969) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1748) | caught 63%, false 33%, 0.15 mm (n=862) | caught 91%, false 62%, 0.20 mm (n=1790) | caught 59%, false 48%, 0.16 mm (n=1772) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1562) | caught 61%, false 50%, 0.13 mm (n=772) | caught 93%, false 61%, 0.14 mm (n=1604) | caught 51%, false 56%, 0.11 mm (n=1583) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1427) | caught 33%, false 70%, 0.05 mm (n=704) | caught 72%, false 82%, 0.05 mm (n=1636) | caught 12%, false 92%, 0.03 mm (n=1614) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12180) | caught 44%, false 35%, 0.22 mm (n=6000) | caught 78%, false 52%, 0.24 mm (n=12960) | caught 45%, false 41%, 0.23 mm (n=12780) |
| 0-24 h | caught 38%, false 29%, 0.39 mm (n=4540) | caught 48%, false 26%, 0.35 mm (n=2240) | caught 81%, false 43%, 0.35 mm (n=4650) | caught 50%, false 31%, 0.37 mm (n=4600) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4060) | caught 45%, false 40%, 0.20 mm (n=2000) | caught 81%, false 53%, 0.27 mm (n=4180) | caught 45%, false 46%, 0.25 mm (n=4120) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3580) | caught 12%, false 82%, 0.08 mm (n=1760) | caught 52%, false 79%, 0.09 mm (n=4130) | caught 16%, false 79%, 0.06 mm (n=4060) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.9, n=2350) | 1.83 (-1.1, n=1272) | 1.82 (-1.3, n=2667) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
