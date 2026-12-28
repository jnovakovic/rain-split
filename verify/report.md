# Forecast check

Updated 2026-12-28T20:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.03 (-0.1, n=8176) | 1.15 (+0.1, n=4151) | 2.49 (-2.0, n=8699) | 1.62 (-1.2, n=8310) |
| 0-24 h | 1.93 (-0.2, n=3066) | 1.07 (-0.1, n=1555) | 2.27 (-1.8, n=3126) | 1.33 (-1.0, n=3026) |
| 25-48 h | 2.05 (-0.2, n=2727) | 1.13 (+0.1, n=1384) | 2.52 (-2.0, n=2813) | 1.44 (-1.0, n=2683) |
| 49-72 h | 2.12 (+0.1, n=2383) | 1.27 (+0.2, n=1212) | 2.70 (-2.2, n=2760) | 2.13 (-1.6, n=2601) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.12 (+2.1, n=2279) | 0.93 (+0.6, n=1158) | 1.66 (-1.6, n=2423) | 1.66 (-1.4, n=2319) |
| Sinj | 2.15 (-1.2, n=282) | 1.83 (-0.6, n=144) | 3.55 (-3.5, n=303) | 1.97 (-0.8, n=282) |
| Makarska | 2.89 (-2.9, n=2279) | 1.29 (-0.2, n=1158) | 4.78 (-4.8, n=2423) | 2.08 (-2.0, n=2319) |
| Hvar | 1.07 (-0.1, n=2278) | 1.04 (-0.1, n=1157) | 1.19 (-0.7, n=2421) | 1.28 (-0.8, n=2318) |
| Komiža | 1.99 (+1.5, n=1058) | 1.35 (-0.0, n=534) | 1.87 (+0.8, n=1129) | 1.17 (-0.0, n=1072) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4279) | caught 61%, false 42%, 0.13 mm (n=2110) | caught 90%, false 64%, 0.14 mm (n=4542) | caught 52%, false 55%, 0.11 mm (n=4495) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1594) | caught 63%, false 33%, 0.16 mm (n=786) | caught 91%, false 62%, 0.22 mm (n=1626) | caught 59%, false 48%, 0.17 mm (n=1620) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1410) | caught 61%, false 50%, 0.15 mm (n=696) | caught 93%, false 61%, 0.15 mm (n=1452) | caught 51%, false 56%, 0.13 mm (n=1431) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1275) | caught 33%, false 70%, 0.05 mm (n=628) | caught 72%, false 82%, 0.06 mm (n=1464) | caught 12%, false 92%, 0.04 mm (n=1444) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.27 mm (n=11035) | caught 44%, false 35%, 0.25 mm (n=5430) | caught 78%, false 52%, 0.27 mm (n=11740) | caught 45%, false 41%, 0.26 mm (n=11595) |
| 0-24 h | caught 38%, false 29%, 0.43 mm (n=4155) | caught 48%, false 26%, 0.38 mm (n=2050) | caught 81%, false 43%, 0.39 mm (n=4240) | caught 50%, false 31%, 0.40 mm (n=4220) |
| 25-48 h | caught 17%, false 57%, 0.26 mm (n=3680) | caught 45%, false 40%, 0.22 mm (n=1810) | caught 81%, false 53%, 0.30 mm (n=3800) | caught 45%, false 46%, 0.28 mm (n=3740) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3200) | caught 12%, false 82%, 0.09 mm (n=1570) | caught 52%, false 79%, 0.10 mm (n=3700) | caught 16%, false 79%, 0.07 mm (n=3635) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-1.0, n=2140) | 1.89 (-1.1, n=1158) | 1.91 (-1.4, n=2423) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
