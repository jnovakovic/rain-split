# Forecast check

Updated 2027-01-02T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=13038) | 1.16 (+0.1, n=6544) | 2.32 (-1.8, n=13786) | 1.56 (-1.1, n=13393) |
| 0-24 h | 1.99 (-0.2, n=4693) | 1.12 (+0.1, n=2320) | 2.20 (-1.6, n=4749) | 1.27 (-0.9, n=4654) |
| 25-48 h | 2.09 (-0.2, n=4355) | 1.14 (+0.1, n=2198) | 2.33 (-1.8, n=4441) | 1.40 (-1.0, n=4311) |
| 49-72 h | 2.18 (-0.1, n=3990) | 1.24 (+0.2, n=2026) | 2.43 (-1.8, n=4596) | 2.02 (-1.6, n=4428) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=3641) | 0.95 (+0.7, n=1829) | 1.54 (-1.5, n=3848) | 1.41 (-1.2, n=3744) |
| Sinj | 2.30 (-0.6, n=460) | 2.11 (+0.1, n=232) | 3.28 (-2.5, n=492) | 2.19 (-0.2, n=467) |
| Makarska | 3.18 (-3.1, n=3641) | 1.35 (-0.2, n=1829) | 4.40 (-4.4, n=3848) | 2.19 (-2.1, n=3744) |
| Hvar | 1.06 (-0.1, n=3616) | 1.02 (-0.0, n=1816) | 1.18 (-0.4, n=3821) | 1.23 (-0.8, n=3718) |
| Komiža | 1.74 (+1.3, n=1680) | 1.27 (-0.2, n=838) | 1.68 (+0.7, n=1777) | 1.04 (-0.1, n=1720) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 38%, false 59%, 0.10 mm (n=7015) | caught 66%, false 58%, 0.11 mm (n=3452) | caught 92%, false 77%, 0.19 mm (n=7392) | caught 59%, false 62%, 0.10 mm (n=7345) |
| 0-24 h | caught 40%, false 54%, 0.15 mm (n=2506) | caught 66%, false 46%, 0.14 mm (n=1216) | caught 92%, false 73%, 0.23 mm (n=2538) | caught 62%, false 51%, 0.13 mm (n=2532) |
| 25-48 h | caught 30%, false 63%, 0.09 mm (n=2322) | caught 69%, false 63%, 0.13 mm (n=1152) | caught 95%, false 76%, 0.20 mm (n=2364) | caught 57%, false 57%, 0.10 mm (n=2343) |
| 49-72 h | caught 51%, false 65%, 0.05 mm (n=2187) | caught 59%, false 73%, 0.07 mm (n=1084) | caught 89%, false 86%, 0.14 mm (n=2490) | caught 51%, false 83%, 0.07 mm (n=2470) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 35%, 0.22 mm (n=17875) | caught 42%, false 38%, 0.20 mm (n=8785) | caught 77%, false 56%, 0.24 mm (n=18865) | caught 46%, false 42%, 0.21 mm (n=18720) |
| 0-24 h | caught 38%, false 29%, 0.33 mm (n=6435) | caught 45%, false 30%, 0.30 mm (n=3125) | caught 79%, false 49%, 0.32 mm (n=6520) | caught 49%, false 32%, 0.31 mm (n=6500) |
| 25-48 h | caught 27%, false 41%, 0.21 mm (n=5960) | caught 43%, false 42%, 0.18 mm (n=2950) | caught 79%, false 57%, 0.26 mm (n=6080) | caught 44%, false 42%, 0.22 mm (n=6020) |
| 49-72 h | caught 31%, false 41%, 0.10 mm (n=5480) | caught 34%, false 50%, 0.11 mm (n=2710) | caught 70%, false 67%, 0.14 mm (n=6265) | caught 42%, false 56%, 0.11 mm (n=6200) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3394) | 1.83 (-1.0, n=1829) | 1.87 (-1.3, n=3848) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
