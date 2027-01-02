# Forecast check

Updated 2027-01-02T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.2, n=12695) | 1.17 (+0.1, n=6399) | 2.34 (-1.8, n=13435) | 1.57 (-1.2, n=13033) |
| 0-24 h | 2.02 (-0.2, n=4582) | 1.12 (+0.1, n=2291) | 2.21 (-1.6, n=4647) | 1.29 (-0.9, n=4538) |
| 25-48 h | 2.12 (-0.2, n=4239) | 1.15 (+0.1, n=2140) | 2.36 (-1.8, n=4325) | 1.41 (-1.0, n=4195) |
| 49-72 h | 2.21 (-0.1, n=3874) | 1.24 (+0.2, n=1968) | 2.46 (-1.9, n=4463) | 2.03 (-1.6, n=4300) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.16 (+2.1, n=3558) | 0.95 (+0.6, n=1794) | 1.55 (-1.5, n=3762) | 1.42 (-1.2, n=3657) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=480) | 2.23 (-0.2, n=455) |
| Makarska | 3.19 (-3.2, n=3558) | 1.35 (-0.2, n=1794) | 4.41 (-4.4, n=3762) | 2.19 (-2.1, n=3657) |
| Hvar | 1.07 (-0.1, n=3533) | 1.02 (-0.0, n=1781) | 1.19 (-0.4, n=3735) | 1.25 (-0.8, n=3631) |
| Komiža | 1.81 (+1.4, n=1597) | 1.28 (-0.2, n=803) | 1.75 (+0.7, n=1696) | 1.07 (-0.1, n=1633) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6849) | caught 66%, false 56%, 0.11 mm (n=3382) | caught 92%, false 77%, 0.18 mm (n=7220) | caught 57%, false 63%, 0.10 mm (n=7171) |
| 0-24 h | caught 41%, false 51%, 0.14 mm (n=2452) | caught 65%, false 44%, 0.14 mm (n=1202) | caught 92%, false 73%, 0.23 mm (n=2486) | caught 60%, false 51%, 0.13 mm (n=2476) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2266) | caught 67%, false 61%, 0.12 mm (n=1124) | caught 94%, false 76%, 0.19 mm (n=2308) | caught 55%, false 59%, 0.09 mm (n=2287) |
| 49-72 h | caught 53%, false 68%, 0.04 mm (n=2131) | caught 67%, false 73%, 0.06 mm (n=1056) | caught 86%, false 87%, 0.13 mm (n=2426) | caught 48%, false 85%, 0.06 mm (n=2408) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.20 mm (n=17460) | caught 41%, false 40%, 0.19 mm (n=8610) | caught 76%, false 58%, 0.23 mm (n=18435) | caught 46%, false 44%, 0.20 mm (n=18285) |
| 0-24 h | caught 38%, false 30%, 0.31 mm (n=6300) | caught 44%, false 30%, 0.30 mm (n=3090) | caught 79%, false 50%, 0.31 mm (n=6390) | caught 49%, false 34%, 0.29 mm (n=6360) |
| 25-48 h | caught 26%, false 45%, 0.19 mm (n=5820) | caught 41%, false 45%, 0.17 mm (n=2880) | caught 79%, false 59%, 0.25 mm (n=5940) | caught 46%, false 45%, 0.21 mm (n=5880) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5340) | caught 31%, false 57%, 0.09 mm (n=2640) | caught 68%, false 70%, 0.13 mm (n=6105) | caught 42%, false 61%, 0.09 mm (n=6045) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3318) | 1.79 (-0.9, n=1794) | 1.83 (-1.3, n=3762) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
