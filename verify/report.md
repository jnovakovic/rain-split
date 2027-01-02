# Forecast check

Updated 2027-01-02T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.2, n=12935) | 1.17 (+0.1, n=6499) | 2.33 (-1.8, n=13687) | 1.56 (-1.2, n=13281) |
| 0-24 h | 2.00 (-0.2, n=4662) | 1.12 (+0.1, n=2311) | 2.20 (-1.6, n=4727) | 1.28 (-0.9, n=4618) |
| 25-48 h | 2.10 (-0.2, n=4319) | 1.14 (+0.1, n=2180) | 2.34 (-1.8, n=4405) | 1.40 (-1.0, n=4275) |
| 49-72 h | 2.19 (-0.1, n=3954) | 1.24 (+0.2, n=2008) | 2.44 (-1.9, n=4555) | 2.02 (-1.6, n=4388) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=3618) | 0.94 (+0.6, n=1819) | 1.55 (-1.5, n=3826) | 1.42 (-1.2, n=3719) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=481) | 2.23 (-0.2, n=455) |
| Makarska | 3.18 (-3.1, n=3618) | 1.36 (-0.2, n=1819) | 4.41 (-4.4, n=3826) | 2.19 (-2.1, n=3719) |
| Hvar | 1.06 (-0.1, n=3593) | 1.02 (-0.0, n=1806) | 1.19 (-0.4, n=3799) | 1.24 (-0.8, n=3693) |
| Komiža | 1.76 (+1.3, n=1657) | 1.28 (-0.2, n=828) | 1.70 (+0.7, n=1755) | 1.05 (-0.1, n=1695) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 61%, 0.09 mm (n=6969) | caught 66%, false 59%, 0.11 mm (n=3432) | caught 92%, false 79%, 0.19 mm (n=7348) | caught 57%, false 65%, 0.10 mm (n=7295) |
| 0-24 h | caught 41%, false 54%, 0.15 mm (n=2492) | caught 65%, false 47%, 0.14 mm (n=1212) | caught 92%, false 74%, 0.23 mm (n=2528) | caught 60%, false 53%, 0.13 mm (n=2516) |
| 25-48 h | caught 25%, false 69%, 0.08 mm (n=2306) | caught 67%, false 65%, 0.12 mm (n=1144) | caught 94%, false 77%, 0.20 mm (n=2348) | caught 55%, false 60%, 0.09 mm (n=2327) |
| 49-72 h | caught 53%, false 69%, 0.04 mm (n=2171) | caught 67%, false 75%, 0.06 mm (n=1076) | caught 86%, false 89%, 0.13 mm (n=2472) | caught 48%, false 86%, 0.06 mm (n=2452) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 36%, 0.20 mm (n=17760) | caught 41%, false 40%, 0.19 mm (n=8735) | caught 76%, false 58%, 0.23 mm (n=18755) | caught 45%, false 44%, 0.20 mm (n=18595) |
| 0-24 h | caught 39%, false 29%, 0.31 mm (n=6400) | caught 45%, false 30%, 0.30 mm (n=3115) | caught 79%, false 50%, 0.31 mm (n=6495) | caught 48%, false 34%, 0.30 mm (n=6460) |
| 25-48 h | caught 25%, false 44%, 0.20 mm (n=5920) | caught 41%, false 44%, 0.17 mm (n=2930) | caught 78%, false 58%, 0.26 mm (n=6040) | caught 43%, false 45%, 0.21 mm (n=5980) |
| 49-72 h | caught 30%, false 44%, 0.08 mm (n=5440) | caught 33%, false 53%, 0.09 mm (n=2690) | caught 68%, false 69%, 0.13 mm (n=6220) | caught 41%, false 60%, 0.09 mm (n=6155) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.5, n=3373) | 1.82 (-0.9, n=1819) | 1.86 (-1.3, n=3826) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
