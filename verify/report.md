# Forecast check

Updated 2026-12-21T14:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.14 (-0.1, n=821) | 0.95 (-0.2, n=456) | 1.46 (-1.2, n=992) | 1.00 (-0.8, n=733) |
| 0-24 h | 1.03 (-0.0, n=577) | 0.93 (-0.2, n=311) | 1.50 (-1.3, n=633) | 0.96 (-0.8, n=538) |
| 25-48 h | 1.41 (-0.3, n=239) | 0.97 (-0.1, n=140) | 1.41 (-1.0, n=325) | 1.12 (-0.9, n=195) |
| 49-72 h | 1.98 (-1.5, n=5) | 1.34 (-0.6, n=5) | 1.27 (-0.8, n=34) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=224) | 1.26 (+1.3, n=125) | 0.66 (-0.5, n=272) | 0.72 (-0.6, n=200) |
| Sinj | 1.30 (-1.3, n=32) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=38) | 0.74 (-0.7, n=28) |
| Makarska | 1.68 (-1.7, n=224) | 1.06 (-0.9, n=125) | 3.47 (-3.5, n=272) | 1.87 (-1.9, n=200) |
| Hvar | 0.53 (-0.2, n=223) | 0.56 (-0.4, n=124) | 0.50 (-0.3, n=270) | 0.53 (-0.3, n=199) |
| Komiža | 0.67 (+0.2, n=118) | 0.94 (-0.8, n=63) | 0.69 (+0.4, n=140) | 0.83 (-0.3, n=106) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 23%, 0.73 mm (n=301) | caught 67%, false 26%, 0.75 mm (n=130) | caught 96%, false 45%, 0.90 mm (n=383) | caught 61%, false 38%, 0.73 mm (n=347) |
| 0-24 h | caught 39%, false 22%, 0.72 mm (n=243) | caught 63%, false 28%, 0.67 mm (n=110) | caught 97%, false 52%, 0.84 mm (n=282) | caught 61%, false 42%, 0.69 mm (n=268) |
| 25-48 h | caught 5%, false 33%, 0.77 mm (n=58) | caught 81%, false 19%, 1.19 mm (n=20) | caught 94%, false 28%, 1.06 mm (n=100) | caught 59%, false 26%, 0.89 mm (n=79) |
| 49-72 h | – | – | caught 100%, false 0%, 0.65 mm (n=1) | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 11%, 1.96 mm (n=875) | caught 60%, false 14%, 1.92 mm (n=380) | caught 86%, false 19%, 1.61 mm (n=1085) | caught 58%, false 16%, 1.80 mm (n=1000) |
| 0-24 h | caught 41%, false 12%, 1.85 mm (n=675) | caught 55%, false 12%, 1.90 mm (n=310) | caught 84%, false 20%, 1.47 mm (n=760) | caught 56%, false 18%, 1.67 mm (n=740) |
| 25-48 h | caught 24%, false 8%, 2.33 mm (n=200) | caught 81%, false 19%, 2.01 mm (n=70) | caught 90%, false 15%, 1.98 mm (n=320) | caught 61%, false 11%, 2.17 mm (n=260) |
| 49-72 h | – | – | caught 100%, false 50%, 0.59 mm (n=5) | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.37 (-0.1, n=224) | 2.32 (-0.4, n=125) | 3.01 (-2.1, n=272) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
