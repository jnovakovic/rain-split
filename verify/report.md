# Forecast check

Updated 2026-12-22T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.41 (-0.3, n=1279) | 0.96 (+0.2, n=695) | 1.52 (-1.2, n=1516) | 1.09 (-0.8, n=1159) |
| 0-24 h | 1.22 (-0.1, n=766) | 0.91 (-0.0, n=403) | 1.47 (-1.2, n=842) | 1.02 (-0.8, n=722) |
| 25-48 h | 1.61 (-0.5, n=423) | 0.92 (+0.2, n=232) | 1.54 (-1.2, n=509) | 1.21 (-0.9, n=379) |
| 49-72 h | 2.07 (-0.1, n=90) | 1.44 (+1.1, n=60) | 1.74 (-1.3, n=165) | 1.17 (+0.0, n=58) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.50 (+1.5, n=363) | 1.32 (+1.3, n=198) | 0.80 (-0.7, n=429) | 0.75 (-0.3, n=330) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.54 (-2.5, n=51) | 0.79 (-0.8, n=37) |
| Makarska | 2.29 (-2.3, n=363) | 1.04 (-0.3, n=198) | 3.31 (-3.3, n=429) | 1.86 (-1.9, n=330) |
| Hvar | 0.57 (-0.2, n=362) | 0.56 (-0.2, n=197) | 0.55 (-0.4, n=427) | 0.74 (-0.6, n=329) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 1.00 (+0.8, n=180) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 27%, 0.61 mm (n=426) | caught 60%, false 28%, 0.63 mm (n=189) | caught 94%, false 47%, 0.76 mm (n=526) | caught 58%, false 42%, 0.61 mm (n=477) |
| 0-24 h | caught 38%, false 22%, 0.64 mm (n=300) | caught 61%, false 26%, 0.63 mm (n=138) | caught 94%, false 51%, 0.76 mm (n=343) | caught 59%, false 42%, 0.61 mm (n=324) |
| 25-48 h | caught 5%, false 62%, 0.54 mm (n=114) | caught 58%, false 33%, 0.64 mm (n=48) | caught 93%, false 39%, 0.85 mm (n=156) | caught 57%, false 42%, 0.68 mm (n=135) |
| 49-72 h | caught 0%, false 100%, 0.32 mm (n=12) | caught 50%, false 0%, 0.75 mm (n=3) | caught 100%, false 40%, 0.37 mm (n=27) | caught 0%, false 100%, 0.21 mm (n=18) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 25%, 1.54 mm (n=1500) | caught 52%, false 20%, 1.46 mm (n=675) | caught 87%, false 33%, 1.34 mm (n=1800) | caught 52%, false 29%, 1.44 mm (n=1650) |
| 0-24 h | caught 40%, false 19%, 1.56 mm (n=960) | caught 51%, false 17%, 1.53 mm (n=450) | caught 85%, false 30%, 1.28 mm (n=1065) | caught 53%, false 23%, 1.43 mm (n=1020) |
| 25-48 h | caught 20%, false 43%, 1.50 mm (n=480) | caught 55%, false 26%, 1.21 mm (n=210) | caught 90%, false 34%, 1.48 mm (n=600) | caught 54%, false 37%, 1.52 mm (n=540) |
| 49-72 h | caught 4%, false 80%, 1.56 mm (n=60) | caught 22%, false 33%, 2.82 mm (n=15) | caught 83%, false 50%, 1.13 mm (n=135) | caught 6%, false 71%, 1.08 mm (n=90) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.0, n=363) | 2.05 (-0.1, n=198) | 2.40 (-1.6, n=429) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
