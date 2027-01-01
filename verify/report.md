# Forecast check

Updated 2027-01-01T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11615) | 1.18 (+0.2, n=5879) | 2.37 (-1.8, n=12317) | 1.57 (-1.1, n=11906) |
| 0-24 h | 2.02 (-0.1, n=4222) | 1.13 (+0.1, n=2131) | 2.24 (-1.7, n=4292) | 1.30 (-0.9, n=4178) |
| 25-48 h | 2.12 (-0.1, n=3879) | 1.16 (+0.2, n=1960) | 2.39 (-1.8, n=3965) | 1.41 (-1.0, n=3835) |
| 49-72 h | 2.19 (+0.0, n=3514) | 1.25 (+0.3, n=1788) | 2.49 (-1.9, n=4060) | 2.03 (-1.5, n=3893) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=3258) | 0.98 (+0.7, n=1650) | 1.59 (-1.5, n=3451) | 1.46 (-1.2, n=3344) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=431) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3258) | 1.37 (-0.1, n=1650) | 4.46 (-4.5, n=3451) | 2.14 (-2.1, n=3344) |
| Hvar | 1.08 (-0.1, n=3233) | 1.01 (+0.0, n=1637) | 1.21 (-0.5, n=3424) | 1.26 (-0.8, n=3318) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1560) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 58%, 0.10 mm (n=6249) | caught 66%, false 53%, 0.12 mm (n=3094) | caught 92%, false 75%, 0.19 mm (n=6598) | caught 57%, false 61%, 0.10 mm (n=6545) |
| 0-24 h | caught 41%, false 50%, 0.16 mm (n=2252) | caught 65%, false 41%, 0.14 mm (n=1114) | caught 92%, false 70%, 0.23 mm (n=2288) | caught 60%, false 50%, 0.14 mm (n=2276) |
| 25-48 h | caught 25%, false 66%, 0.09 mm (n=2066) | caught 67%, false 58%, 0.13 mm (n=1024) | caught 94%, false 73%, 0.20 mm (n=2108) | caught 55%, false 58%, 0.10 mm (n=2087) |
| 49-72 h | caught 53%, false 67%, 0.05 mm (n=1931) | caught 67%, false 71%, 0.07 mm (n=956) | caught 86%, false 87%, 0.14 mm (n=2202) | caught 48%, false 83%, 0.07 mm (n=2182) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 35%, false 36%, 0.22 mm (n=15960) | caught 42%, false 38%, 0.21 mm (n=7890) | caught 78%, false 55%, 0.24 mm (n=16880) | caught 47%, false 43%, 0.21 mm (n=16720) |
| 0-24 h | caught 40%, false 28%, 0.34 mm (n=5800) | caught 45%, false 29%, 0.32 mm (n=2870) | caught 80%, false 47%, 0.32 mm (n=5895) | caught 50%, false 33%, 0.32 mm (n=5860) |
| 25-48 h | caught 27%, false 45%, 0.21 mm (n=5320) | caught 43%, false 41%, 0.18 mm (n=2630) | caught 80%, false 55%, 0.27 mm (n=5440) | caught 46%, false 45%, 0.23 mm (n=5380) |
| 49-72 h | caught 34%, false 45%, 0.08 mm (n=4840) | caught 34%, false 57%, 0.10 mm (n=2390) | caught 70%, false 70%, 0.13 mm (n=5545) | caught 42%, false 59%, 0.09 mm (n=5480) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=3043) | 1.83 (-0.9, n=1650) | 1.87 (-1.3, n=3451) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
