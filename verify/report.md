# Forecast check

Updated 2026-12-24T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.91 (-0.3, n=3404) | 1.09 (+0.4, n=1763) | 1.97 (-1.5, n=3734) | 1.44 (-1.1, n=3339) |
| 0-24 h | 1.68 (-0.2, n=1478) | 0.97 (+0.1, n=759) | 1.78 (-1.4, n=1548) | 1.22 (-1.0, n=1434) |
| 25-48 h | 2.00 (-0.4, n=1135) | 1.02 (+0.3, n=588) | 2.00 (-1.5, n=1221) | 1.44 (-1.1, n=1091) |
| 49-72 h | 2.21 (-0.1, n=791) | 1.41 (+0.9, n=416) | 2.23 (-1.6, n=965) | 1.82 (-1.2, n=814) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.96 (+1.9, n=960) | 1.24 (+1.2, n=498) | 0.89 (-0.8, n=1051) | 1.13 (-0.7, n=944) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.59 (-2.6, n=127) | 1.47 (-0.7, n=109) |
| Makarska | 2.82 (-2.8, n=960) | 1.09 (+0.0, n=498) | 4.03 (-4.0, n=1051) | 1.90 (-1.9, n=944) |
| Hvar | 0.96 (-0.4, n=959) | 0.82 (-0.0, n=497) | 0.96 (-0.6, n=1049) | 1.35 (-1.0, n=943) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.88 (+1.0, n=456) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.28 mm (n=1641) | caught 61%, false 40%, 0.33 mm (n=790) | caught 90%, false 64%, 0.36 mm (n=1798) | caught 52%, false 55%, 0.29 mm (n=1745) |
| 0-24 h | caught 36%, false 44%, 0.41 mm (n=716) | caught 63%, false 30%, 0.37 mm (n=346) | caught 91%, false 61%, 0.46 mm (n=752) | caught 59%, false 48%, 0.38 mm (n=740) |
| 25-48 h | caught 10%, false 72%, 0.26 mm (n=530) | caught 61%, false 50%, 0.40 mm (n=256) | caught 93%, false 60%, 0.37 mm (n=572) | caught 51%, false 56%, 0.33 mm (n=551) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=395) | caught 33%, false 70%, 0.17 mm (n=188) | caught 72%, false 82%, 0.18 mm (n=474) | caught 12%, false 91%, 0.11 mm (n=454) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.64 mm (n=4440) | caught 50%, false 35%, 0.61 mm (n=2130) | caught 87%, false 52%, 0.62 mm (n=4880) | caught 51%, false 40%, 0.62 mm (n=4720) |
| 0-24 h | caught 41%, false 29%, 0.90 mm (n=1960) | caught 51%, false 25%, 0.82 mm (n=950) | caught 85%, false 42%, 0.78 mm (n=2055) | caught 54%, false 30%, 0.82 mm (n=2020) |
| 25-48 h | caught 19%, false 57%, 0.62 mm (n=1480) | caught 54%, false 40%, 0.55 mm (n=710) | caught 90%, false 53%, 0.68 mm (n=1600) | caught 51%, false 45%, 0.66 mm (n=1540) |
| 49-72 h | caught 10%, false 80%, 0.18 mm (n=1000) | caught 25%, false 82%, 0.29 mm (n=470) | caught 82%, false 78%, 0.28 mm (n=1225) | caught 28%, false 78%, 0.20 mm (n=1160) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.2, n=931) | 1.69 (-0.2, n=498) | 1.75 (-1.0, n=1051) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
