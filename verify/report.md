# Forecast check

Updated 2027-01-01T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11675) | 1.17 (+0.2, n=5909) | 2.37 (-1.8, n=12372) | 1.57 (-1.1, n=11971) |
| 0-24 h | 2.02 (-0.1, n=4242) | 1.13 (+0.1, n=2141) | 2.24 (-1.7, n=4307) | 1.30 (-0.9, n=4198) |
| 25-48 h | 2.12 (-0.1, n=3899) | 1.15 (+0.2, n=1970) | 2.39 (-1.8, n=3985) | 1.41 (-1.0, n=3855) |
| 49-72 h | 2.19 (+0.0, n=3534) | 1.25 (+0.3, n=1798) | 2.49 (-1.9, n=4080) | 2.02 (-1.5, n=3918) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.22 (+2.2, n=3270) | 0.98 (+0.7, n=1656) | 1.59 (-1.5, n=3462) | 1.46 (-1.2, n=3357) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=442) | 2.25 (-0.1, n=418) |
| Makarska | 3.08 (-3.0, n=3270) | 1.36 (-0.1, n=1656) | 4.45 (-4.5, n=3462) | 2.14 (-2.1, n=3357) |
| Hvar | 1.07 (-0.1, n=3245) | 1.01 (+0.0, n=1643) | 1.21 (-0.5, n=3435) | 1.26 (-0.8, n=3331) |
| Komiža | 1.85 (+1.4, n=1477) | 1.28 (-0.1, n=744) | 1.76 (+0.7, n=1571) | 1.08 (-0.0, n=1508) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6273) | caught 66%, false 54%, 0.12 mm (n=3106) | caught 92%, false 76%, 0.19 mm (n=6620) | caught 57%, false 62%, 0.10 mm (n=6571) |
| 0-24 h | caught 41%, false 50%, 0.16 mm (n=2260) | caught 65%, false 42%, 0.15 mm (n=1118) | caught 92%, false 71%, 0.23 mm (n=2294) | caught 60%, false 51%, 0.14 mm (n=2284) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2074) | caught 67%, false 58%, 0.13 mm (n=1028) | caught 94%, false 73%, 0.20 mm (n=2116) | caught 55%, false 59%, 0.10 mm (n=2095) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1939) | caught 67%, false 72%, 0.07 mm (n=960) | caught 86%, false 87%, 0.14 mm (n=2210) | caught 48%, false 84%, 0.07 mm (n=2192) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16020) | caught 42%, false 38%, 0.21 mm (n=7920) | caught 78%, false 55%, 0.24 mm (n=16935) | caught 47%, false 43%, 0.21 mm (n=16785) |
| 0-24 h | caught 39%, false 28%, 0.34 mm (n=5820) | caught 45%, false 29%, 0.32 mm (n=2880) | caught 80%, false 46%, 0.32 mm (n=5910) | caught 49%, false 33%, 0.32 mm (n=5880) |
| 25-48 h | caught 27%, false 45%, 0.21 mm (n=5340) | caught 41%, false 41%, 0.18 mm (n=2640) | caught 80%, false 54%, 0.27 mm (n=5460) | caught 46%, false 45%, 0.23 mm (n=5400) |
| 49-72 h | caught 33%, false 44%, 0.09 mm (n=4860) | caught 33%, false 56%, 0.10 mm (n=2400) | caught 70%, false 69%, 0.14 mm (n=5565) | caught 42%, false 58%, 0.09 mm (n=5505) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=3054) | 1.82 (-0.9, n=1656) | 1.87 (-1.3, n=3462) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
