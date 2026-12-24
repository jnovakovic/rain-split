# Forecast check

Updated 2026-12-24T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.3, n=3656) | 1.11 (+0.3, n=1889) | 2.04 (-1.5, n=3997) | 1.48 (-1.1, n=3600) |
| 0-24 h | 1.73 (-0.2, n=1562) | 0.99 (+0.1, n=801) | 1.84 (-1.4, n=1631) | 1.25 (-1.0, n=1518) |
| 25-48 h | 2.05 (-0.4, n=1219) | 1.04 (+0.3, n=630) | 2.06 (-1.6, n=1305) | 1.46 (-1.1, n=1175) |
| 49-72 h | 2.27 (-0.1, n=875) | 1.42 (+0.8, n=458) | 2.31 (-1.7, n=1061) | 1.91 (-1.2, n=907) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.95 (+1.9, n=1020) | 1.20 (+1.2, n=528) | 0.92 (-0.9, n=1115) | 1.22 (-0.8, n=1006) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.46 (-2.4, n=139) | 1.67 (-0.3, n=122) |
| Makarska | 2.90 (-2.9, n=1020) | 1.11 (-0.0, n=528) | 4.15 (-4.2, n=1115) | 1.94 (-1.9, n=1006) |
| Hvar | 1.02 (-0.5, n=1019) | 0.86 (-0.1, n=527) | 1.03 (-0.7, n=1113) | 1.37 (-1.1, n=1005) |
| Komiža | 2.07 (+1.4, n=471) | 1.39 (+0.4, n=240) | 1.95 (+1.1, n=515) | 1.25 (-0.1, n=461) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.26 mm (n=1761) | caught 61%, false 40%, 0.31 mm (n=850) | caught 90%, false 64%, 0.34 mm (n=1926) | caught 52%, false 55%, 0.27 mm (n=1869) |
| 0-24 h | caught 36%, false 44%, 0.39 mm (n=756) | caught 63%, false 30%, 0.35 mm (n=366) | caught 91%, false 61%, 0.44 mm (n=794) | caught 59%, false 48%, 0.36 mm (n=780) |
| 25-48 h | caught 10%, false 72%, 0.25 mm (n=570) | caught 61%, false 50%, 0.37 mm (n=276) | caught 93%, false 60%, 0.35 mm (n=612) | caught 51%, false 56%, 0.30 mm (n=591) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=435) | caught 33%, false 70%, 0.16 mm (n=208) | caught 72%, false 82%, 0.16 mm (n=520) | caught 12%, false 91%, 0.10 mm (n=498) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.60 mm (n=4740) | caught 50%, false 35%, 0.57 mm (n=2280) | caught 87%, false 52%, 0.59 mm (n=5200) | caught 51%, false 40%, 0.58 mm (n=5030) |
| 0-24 h | caught 41%, false 29%, 0.86 mm (n=2060) | caught 51%, false 25%, 0.78 mm (n=1000) | caught 85%, false 42%, 0.75 mm (n=2160) | caught 54%, false 30%, 0.79 mm (n=2120) |
| 25-48 h | caught 19%, false 57%, 0.58 mm (n=1580) | caught 54%, false 40%, 0.51 mm (n=760) | caught 90%, false 53%, 0.64 mm (n=1700) | caught 51%, false 45%, 0.62 mm (n=1640) |
| 49-72 h | caught 10%, false 80%, 0.16 mm (n=1100) | caught 25%, false 82%, 0.26 mm (n=520) | caught 82%, false 78%, 0.25 mm (n=1340) | caught 28%, false 78%, 0.18 mm (n=1270) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.4, n=986) | 1.78 (-0.4, n=528) | 1.80 (-1.1, n=1115) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
