# Forecast check

Updated 2027-01-02T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=13079) | 1.16 (+0.1, n=6559) | 2.31 (-1.8, n=13851) | 1.56 (-1.1, n=13429) |
| 0-24 h | 1.99 (-0.2, n=4710) | 1.12 (+0.1, n=2323) | 2.19 (-1.6, n=4787) | 1.27 (-0.9, n=4666) |
| 25-48 h | 2.09 (-0.2, n=4367) | 1.14 (+0.1, n=2204) | 2.33 (-1.8, n=4453) | 1.39 (-1.0, n=4323) |
| 49-72 h | 2.18 (-0.1, n=4002) | 1.24 (+0.2, n=2032) | 2.43 (-1.8, n=4611) | 2.02 (-1.6, n=4440) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=3654) | 0.95 (+0.7, n=1834) | 1.54 (-1.5, n=3867) | 1.41 (-1.2, n=3756) |
| Sinj | 2.29 (-0.6, n=461) | 2.11 (+0.1, n=232) | 3.28 (-2.5, n=493) | 2.19 (-0.2, n=467) |
| Makarska | 3.17 (-3.1, n=3654) | 1.35 (-0.2, n=1834) | 4.39 (-4.4, n=3867) | 2.18 (-2.1, n=3756) |
| Hvar | 1.06 (-0.1, n=3629) | 1.02 (-0.0, n=1821) | 1.18 (-0.4, n=3840) | 1.23 (-0.8, n=3730) |
| Komiža | 1.74 (+1.3, n=1681) | 1.27 (-0.2, n=838) | 1.68 (+0.7, n=1784) | 1.04 (-0.1, n=1720) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 41%, false 55%, 0.10 mm (n=7041) | caught 66%, false 56%, 0.12 mm (n=3462) | caught 93%, false 76%, 0.20 mm (n=7430) | caught 61%, false 60%, 0.11 mm (n=7369) |
| 0-24 h | caught 42%, false 51%, 0.15 mm (n=2516) | caught 67%, false 45%, 0.14 mm (n=1218) | caught 93%, false 73%, 0.24 mm (n=2558) | caught 62%, false 50%, 0.14 mm (n=2540) |
| 25-48 h | caught 34%, false 58%, 0.10 mm (n=2330) | caught 71%, false 60%, 0.13 mm (n=1156) | caught 95%, false 75%, 0.21 mm (n=2372) | caught 60%, false 55%, 0.10 mm (n=2351) |
| 49-72 h | caught 56%, false 60%, 0.05 mm (n=2195) | caught 58%, false 70%, 0.07 mm (n=1088) | caught 90%, false 84%, 0.14 mm (n=2500) | caught 56%, false 79%, 0.07 mm (n=2478) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 35%, false 33%, 0.23 mm (n=17940) | caught 43%, false 37%, 0.22 mm (n=8810) | caught 78%, false 55%, 0.25 mm (n=18960) | caught 47%, false 41%, 0.23 mm (n=18780) |
| 0-24 h | caught 39%, false 28%, 0.34 mm (n=6460) | caught 46%, false 29%, 0.31 mm (n=3130) | caught 80%, false 49%, 0.33 mm (n=6570) | caught 49%, false 32%, 0.32 mm (n=6520) |
| 25-48 h | caught 29%, false 39%, 0.22 mm (n=5980) | caught 45%, false 40%, 0.20 mm (n=2960) | caught 80%, false 56%, 0.27 mm (n=6100) | caught 45%, false 41%, 0.23 mm (n=6040) |
| 49-72 h | caught 32%, false 39%, 0.12 mm (n=5500) | caught 35%, false 49%, 0.13 mm (n=2720) | caught 72%, false 65%, 0.16 mm (n=6290) | caught 43%, false 55%, 0.12 mm (n=6220) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.5, n=3406) | 1.83 (-0.9, n=1834) | 1.87 (-1.3, n=3867) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
