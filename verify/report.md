# Forecast check

Updated 2027-01-02T08:26Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.2, n=12783) | 1.17 (+0.1, n=6439) | 2.34 (-1.8, n=13523) | 1.57 (-1.2, n=13129) |
| 0-24 h | 2.01 (-0.2, n=4606) | 1.12 (+0.1, n=2299) | 2.21 (-1.6, n=4663) | 1.28 (-0.9, n=4570) |
| 25-48 h | 2.12 (-0.2, n=4271) | 1.15 (+0.1, n=2156) | 2.35 (-1.8, n=4357) | 1.41 (-1.0, n=4227) |
| 49-72 h | 2.20 (-0.1, n=3906) | 1.24 (+0.2, n=1984) | 2.45 (-1.9, n=4503) | 2.03 (-1.6, n=4332) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.15 (+2.1, n=3580) | 0.94 (+0.6, n=1804) | 1.55 (-1.5, n=3784) | 1.42 (-1.2, n=3681) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=480) | 2.23 (-0.2, n=455) |
| Makarska | 3.19 (-3.2, n=3580) | 1.36 (-0.2, n=1804) | 4.41 (-4.4, n=3784) | 2.19 (-2.1, n=3681) |
| Hvar | 1.07 (-0.1, n=3555) | 1.02 (-0.0, n=1791) | 1.19 (-0.4, n=3757) | 1.25 (-0.8, n=3655) |
| Komiža | 1.79 (+1.4, n=1619) | 1.28 (-0.2, n=813) | 1.73 (+0.7, n=1718) | 1.06 (-0.1, n=1657) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6893) | caught 66%, false 57%, 0.11 mm (n=3402) | caught 92%, false 78%, 0.18 mm (n=7264) | caught 57%, false 63%, 0.10 mm (n=7219) |
| 0-24 h | caught 41%, false 51%, 0.14 mm (n=2464) | caught 65%, false 45%, 0.14 mm (n=1206) | caught 92%, false 73%, 0.23 mm (n=2494) | caught 60%, false 51%, 0.13 mm (n=2492) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2282) | caught 67%, false 62%, 0.12 mm (n=1132) | caught 94%, false 76%, 0.19 mm (n=2324) | caught 55%, false 59%, 0.09 mm (n=2303) |
| 49-72 h | caught 53%, false 68%, 0.04 mm (n=2147) | caught 67%, false 73%, 0.06 mm (n=1064) | caught 86%, false 88%, 0.13 mm (n=2446) | caught 48%, false 85%, 0.06 mm (n=2424) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.20 mm (n=17570) | caught 41%, false 41%, 0.19 mm (n=8660) | caught 76%, false 59%, 0.23 mm (n=18545) | caught 46%, false 45%, 0.20 mm (n=18405) |
| 0-24 h | caught 38%, false 30%, 0.31 mm (n=6330) | caught 44%, false 31%, 0.30 mm (n=3100) | caught 79%, false 50%, 0.31 mm (n=6410) | caught 49%, false 34%, 0.29 mm (n=6400) |
| 25-48 h | caught 26%, false 45%, 0.19 mm (n=5860) | caught 41%, false 46%, 0.17 mm (n=2900) | caught 79%, false 59%, 0.25 mm (n=5980) | caught 46%, false 45%, 0.21 mm (n=5920) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5380) | caught 31%, false 58%, 0.09 mm (n=2660) | caught 68%, false 71%, 0.13 mm (n=6155) | caught 42%, false 62%, 0.09 mm (n=6085) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3338) | 1.81 (-0.9, n=1804) | 1.84 (-1.3, n=3784) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
