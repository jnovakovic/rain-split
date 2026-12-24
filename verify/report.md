# Forecast check

Updated 2026-12-24T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=3752) | 1.12 (+0.3, n=1937) | 2.05 (-1.5, n=4085) | 1.47 (-1.1, n=3704) |
| 0-24 h | 1.71 (-0.2, n=1594) | 1.00 (+0.1, n=817) | 1.85 (-1.4, n=1655) | 1.23 (-1.0, n=1550) |
| 25-48 h | 2.02 (-0.4, n=1251) | 1.06 (+0.3, n=646) | 2.07 (-1.6, n=1337) | 1.44 (-1.1, n=1207) |
| 49-72 h | 2.22 (-0.1, n=907) | 1.43 (+0.7, n=474) | 2.32 (-1.7, n=1093) | 1.89 (-1.2, n=947) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.91 (+1.9, n=1044) | 1.19 (+1.2, n=540) | 0.93 (-0.9, n=1137) | 1.21 (-0.8, n=1032) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.46 (-2.4, n=139) | 1.67 (-0.3, n=122) |
| Makarska | 2.84 (-2.8, n=1044) | 1.13 (-0.1, n=540) | 4.15 (-4.2, n=1137) | 1.92 (-1.9, n=1032) |
| Hvar | 1.03 (-0.5, n=1043) | 0.88 (-0.1, n=539) | 1.06 (-0.7, n=1135) | 1.36 (-1.1, n=1031) |
| Komiža | 2.01 (+1.3, n=495) | 1.41 (+0.3, n=252) | 1.95 (+1.0, n=537) | 1.24 (-0.1, n=487) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.25 mm (n=1809) | caught 61%, false 40%, 0.30 mm (n=874) | caught 90%, false 64%, 0.33 mm (n=1970) | caught 52%, false 55%, 0.27 mm (n=1921) |
| 0-24 h | caught 36%, false 44%, 0.38 mm (n=772) | caught 63%, false 30%, 0.34 mm (n=374) | caught 91%, false 61%, 0.43 mm (n=806) | caught 59%, false 48%, 0.35 mm (n=796) |
| 25-48 h | caught 10%, false 72%, 0.24 mm (n=586) | caught 61%, false 50%, 0.36 mm (n=284) | caught 93%, false 60%, 0.34 mm (n=628) | caught 51%, false 56%, 0.30 mm (n=607) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=451) | caught 33%, false 70%, 0.15 mm (n=216) | caught 72%, false 82%, 0.16 mm (n=536) | caught 12%, false 91%, 0.10 mm (n=518) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.59 mm (n=4860) | caught 50%, false 35%, 0.56 mm (n=2340) | caught 87%, false 52%, 0.57 mm (n=5310) | caught 51%, false 40%, 0.57 mm (n=5160) |
| 0-24 h | caught 41%, false 29%, 0.84 mm (n=2100) | caught 51%, false 25%, 0.76 mm (n=1020) | caught 85%, false 42%, 0.74 mm (n=2190) | caught 54%, false 30%, 0.77 mm (n=2160) |
| 25-48 h | caught 19%, false 57%, 0.57 mm (n=1620) | caught 54%, false 40%, 0.50 mm (n=780) | caught 90%, false 53%, 0.63 mm (n=1740) | caught 51%, false 45%, 0.61 mm (n=1680) |
| 49-72 h | caught 10%, false 80%, 0.16 mm (n=1140) | caught 25%, false 82%, 0.25 mm (n=540) | caught 82%, false 78%, 0.25 mm (n=1380) | caught 28%, false 78%, 0.17 mm (n=1320) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-0.4, n=1008) | 1.75 (-0.4, n=540) | 1.78 (-1.1, n=1137) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
