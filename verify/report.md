# Forecast check

Updated 2027-01-01T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11819) | 1.17 (+0.2, n=5981) | 2.36 (-1.8, n=12536) | 1.57 (-1.1, n=12115) |
| 0-24 h | 2.02 (-0.2, n=4290) | 1.12 (+0.1, n=2165) | 2.23 (-1.7, n=4363) | 1.30 (-0.9, n=4246) |
| 25-48 h | 2.11 (-0.2, n=3947) | 1.15 (+0.2, n=1994) | 2.38 (-1.8, n=4033) | 1.41 (-1.0, n=3903) |
| 49-72 h | 2.19 (+0.0, n=3582) | 1.24 (+0.3, n=1822) | 2.48 (-1.9, n=4140) | 2.02 (-1.5, n=3966) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.21 (+2.2, n=3306) | 0.97 (+0.7, n=1674) | 1.59 (-1.5, n=3504) | 1.45 (-1.2, n=3393) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=443) | 2.25 (-0.1, n=418) |
| Makarska | 3.10 (-3.1, n=3306) | 1.36 (-0.1, n=1674) | 4.43 (-4.4, n=3504) | 2.15 (-2.1, n=3393) |
| Hvar | 1.07 (-0.1, n=3281) | 1.00 (+0.0, n=1661) | 1.20 (-0.5, n=3477) | 1.25 (-0.8, n=3367) |
| Komiža | 1.84 (+1.4, n=1513) | 1.27 (-0.1, n=762) | 1.76 (+0.8, n=1608) | 1.08 (-0.0, n=1544) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6345) | caught 66%, false 54%, 0.11 mm (n=3142) | caught 92%, false 76%, 0.19 mm (n=6704) | caught 57%, false 62%, 0.10 mm (n=6643) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2284) | caught 65%, false 42%, 0.14 mm (n=1130) | caught 92%, false 70%, 0.24 mm (n=2324) | caught 60%, false 51%, 0.14 mm (n=2308) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2098) | caught 67%, false 58%, 0.13 mm (n=1040) | caught 94%, false 73%, 0.20 mm (n=2140) | caught 55%, false 59%, 0.10 mm (n=2119) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1963) | caught 67%, false 73%, 0.06 mm (n=972) | caught 86%, false 87%, 0.14 mm (n=2240) | caught 48%, false 84%, 0.07 mm (n=2216) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16200) | caught 41%, false 39%, 0.21 mm (n=8010) | caught 77%, false 55%, 0.24 mm (n=17145) | caught 46%, false 43%, 0.21 mm (n=16965) |
| 0-24 h | caught 38%, false 28%, 0.34 mm (n=5880) | caught 44%, false 29%, 0.31 mm (n=2910) | caught 79%, false 46%, 0.33 mm (n=5985) | caught 49%, false 33%, 0.31 mm (n=5940) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5400) | caught 41%, false 42%, 0.18 mm (n=2670) | caught 79%, false 54%, 0.27 mm (n=5520) | caught 46%, false 45%, 0.23 mm (n=5460) |
| 49-72 h | caught 33%, false 45%, 0.09 mm (n=4920) | caught 31%, false 57%, 0.10 mm (n=2430) | caught 68%, false 69%, 0.13 mm (n=5640) | caught 42%, false 58%, 0.09 mm (n=5565) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.6, n=3087) | 1.82 (-0.9, n=1674) | 1.85 (-1.3, n=3504) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
