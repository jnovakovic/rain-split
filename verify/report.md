# Forecast check

Updated 2026-12-23T20:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.86 (-0.3, n=3016) | 1.12 (+0.4, n=1571) | 1.84 (-1.4, n=3319) | 1.38 (-1.0, n=2940) |
| 0-24 h | 1.62 (-0.2, n=1346) | 0.98 (+0.1, n=695) | 1.69 (-1.3, n=1406) | 1.19 (-0.9, n=1306) |
| 25-48 h | 1.96 (-0.5, n=1007) | 1.04 (+0.3, n=524) | 1.89 (-1.4, n=1093) | 1.43 (-1.0, n=963) |
| 49-72 h | 2.19 (-0.0, n=663) | 1.52 (+1.0, n=352) | 2.05 (-1.4, n=820) | 1.70 (-0.9, n=671) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=839) | 1.31 (+1.3, n=438) | 0.86 (-0.8, n=923) | 0.96 (-0.5, n=819) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.79 (-2.8, n=839) | 1.14 (-0.0, n=438) | 3.72 (-3.7, n=923) | 1.96 (-1.9, n=819) |
| Hvar | 0.98 (-0.4, n=838) | 0.84 (+0.0, n=437) | 0.91 (-0.5, n=921) | 1.29 (-1.0, n=818) |
| Komiža | 1.84 (+1.1, n=398) | 1.33 (+0.2, n=204) | 1.78 (+0.9, n=439) | 1.28 (-0.1, n=387) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.33 mm (n=1399) | caught 61%, false 40%, 0.39 mm (n=670) | caught 90%, false 64%, 0.42 mm (n=1542) | caught 52%, false 55%, 0.34 mm (n=1495) |
| 0-24 h | caught 36%, false 44%, 0.47 mm (n=634) | caught 63%, false 30%, 0.41 mm (n=306) | caught 91%, false 61%, 0.53 mm (n=666) | caught 59%, false 48%, 0.43 mm (n=660) |
| 25-48 h | caught 10%, false 72%, 0.31 mm (n=450) | caught 61%, false 50%, 0.48 mm (n=216) | caught 93%, false 60%, 0.43 mm (n=492) | caught 51%, false 56%, 0.38 mm (n=471) |
| 49-72 h | caught 11%, false 60%, 0.08 mm (n=315) | caught 33%, false 70%, 0.22 mm (n=148) | caught 72%, false 82%, 0.22 mm (n=384) | caught 12%, false 91%, 0.14 mm (n=364) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.75 mm (n=3835) | caught 50%, false 35%, 0.71 mm (n=1830) | caught 87%, false 52%, 0.72 mm (n=4240) | caught 51%, false 40%, 0.71 mm (n=4095) |
| 0-24 h | caught 41%, false 29%, 1.01 mm (n=1755) | caught 51%, false 25%, 0.91 mm (n=850) | caught 85%, false 42%, 0.87 mm (n=1840) | caught 54%, false 30%, 0.92 mm (n=1820) |
| 25-48 h | caught 19%, false 57%, 0.72 mm (n=1280) | caught 54%, false 40%, 0.64 mm (n=610) | caught 90%, false 53%, 0.78 mm (n=1400) | caught 51%, false 45%, 0.76 mm (n=1340) |
| 49-72 h | caught 10%, false 80%, 0.22 mm (n=800) | caught 25%, false 82%, 0.36 mm (n=370) | caught 82%, false 78%, 0.34 mm (n=1000) | caught 28%, false 78%, 0.25 mm (n=935) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.82 (-0.1, n=820) | 1.66 (-0.2, n=438) | 1.75 (-1.0, n=923) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
