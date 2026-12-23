# Forecast check

Updated 2026-12-23T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.82 (-0.3, n=2816) | 1.13 (+0.3, n=1469) | 1.83 (-1.4, n=3129) | 1.37 (-0.9, n=2726) |
| 0-24 h | 1.58 (-0.3, n=1282) | 0.99 (+0.1, n=661) | 1.68 (-1.3, n=1359) | 1.20 (-0.9, n=1238) |
| 25-48 h | 1.93 (-0.5, n=939) | 1.04 (+0.3, n=490) | 1.87 (-1.5, n=1025) | 1.41 (-1.0, n=895) |
| 49-72 h | 2.17 (-0.1, n=595) | 1.56 (+1.0, n=318) | 2.04 (-1.5, n=745) | 1.69 (-0.9, n=593) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.80 (+1.8, n=780) | 1.32 (+1.3, n=408) | 0.88 (-0.8, n=867) | 0.89 (-0.3, n=756) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.75 (-2.7, n=780) | 1.16 (-0.1, n=408) | 3.69 (-3.7, n=867) | 1.98 (-2.0, n=756) |
| Hvar | 1.00 (-0.5, n=779) | 0.83 (-0.0, n=407) | 0.91 (-0.6, n=865) | 1.31 (-0.9, n=755) |
| Komiža | 1.70 (+0.9, n=375) | 1.30 (+0.1, n=192) | 1.65 (+0.7, n=417) | 1.27 (-0.2, n=362) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.36 mm (n=1281) | caught 61%, false 40%, 0.43 mm (n=610) | caught 90%, false 64%, 0.45 mm (n=1430) | caught 52%, false 55%, 0.37 mm (n=1369) |
| 0-24 h | caught 36%, false 44%, 0.50 mm (n=596) | caught 63%, false 30%, 0.44 mm (n=286) | caught 91%, false 61%, 0.55 mm (n=638) | caught 59%, false 48%, 0.45 mm (n=620) |
| 25-48 h | caught 10%, false 72%, 0.34 mm (n=410) | caught 61%, false 50%, 0.53 mm (n=196) | caught 93%, false 60%, 0.47 mm (n=452) | caught 51%, false 56%, 0.42 mm (n=431) |
| 49-72 h | caught 11%, false 60%, 0.09 mm (n=275) | caught 33%, false 70%, 0.25 mm (n=128) | caught 72%, false 82%, 0.25 mm (n=340) | caught 12%, false 91%, 0.16 mm (n=318) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.81 mm (n=3540) | caught 50%, false 35%, 0.77 mm (n=1680) | caught 87%, false 52%, 0.77 mm (n=3960) | caught 51%, false 40%, 0.77 mm (n=3780) |
| 0-24 h | caught 41%, false 29%, 1.06 mm (n=1660) | caught 51%, false 25%, 0.97 mm (n=800) | caught 85%, false 42%, 0.91 mm (n=1770) | caught 54%, false 30%, 0.97 mm (n=1720) |
| 25-48 h | caught 19%, false 57%, 0.78 mm (n=1180) | caught 54%, false 40%, 0.70 mm (n=560) | caught 90%, false 53%, 0.84 mm (n=1300) | caught 51%, false 45%, 0.83 mm (n=1240) |
| 49-72 h | caught 10%, false 80%, 0.26 mm (n=700) | caught 25%, false 82%, 0.42 mm (n=320) | caught 82%, false 78%, 0.38 mm (n=890) | caught 28%, false 78%, 0.28 mm (n=820) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.81 (-0.1, n=766) | 1.67 (-0.2, n=408) | 1.76 (-1.1, n=867) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
