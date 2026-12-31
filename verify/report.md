# Forecast check

Updated 2026-12-31T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.13 (-0.1, n=11239) | 1.18 (+0.2, n=5693) | 2.37 (-1.8, n=11915) | 1.58 (-1.1, n=11519) |
| 0-24 h | 2.05 (-0.1, n=4094) | 1.12 (+0.1, n=2069) | 2.25 (-1.7, n=4154) | 1.30 (-0.9, n=4054) |
| 25-48 h | 2.14 (-0.1, n=3755) | 1.16 (+0.2, n=1898) | 2.39 (-1.8, n=3841) | 1.42 (-1.0, n=3711) |
| 49-72 h | 2.22 (+0.0, n=3390) | 1.26 (+0.3, n=1726) | 2.50 (-1.9, n=3920) | 2.03 (-1.5, n=3754) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.27 (+2.3, n=3137) | 0.98 (+0.7, n=1590) | 1.60 (-1.5, n=3323) | 1.48 (-1.2, n=3219) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.11 (-3.1, n=3137) | 1.36 (-0.0, n=1590) | 4.47 (-4.5, n=3323) | 2.12 (-2.0, n=3219) |
| Hvar | 1.09 (-0.1, n=3124) | 1.01 (+0.0, n=1583) | 1.20 (-0.5, n=3309) | 1.27 (-0.8, n=3205) |
| Komiža | 1.87 (+1.4, n=1452) | 1.29 (-0.1, n=732) | 1.78 (+0.7, n=1543) | 1.09 (-0.0, n=1483) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 63%, 0.08 mm (n=6007) | caught 61%, false 49%, 0.09 mm (n=2974) | caught 90%, false 75%, 0.13 mm (n=6342) | caught 51%, false 63%, 0.09 mm (n=6295) |
| 0-24 h | caught 37%, false 49%, 0.14 mm (n=2170) | caught 63%, false 36%, 0.12 mm (n=1074) | caught 91%, false 69%, 0.18 mm (n=2202) | caught 57%, false 50%, 0.13 mm (n=2196) |
| 25-48 h | caught 11%, false 80%, 0.07 mm (n=1986) | caught 63%, false 56%, 0.11 mm (n=984) | caught 93%, false 72%, 0.13 mm (n=2028) | caught 49%, false 61%, 0.09 mm (n=2007) |
| 49-72 h | caught 17%, false 89%, 0.02 mm (n=1851) | caught 36%, false 83%, 0.04 mm (n=916) | caught 76%, false 91%, 0.07 mm (n=2112) | caught 14%, false 95%, 0.03 mm (n=2092) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 44%, 0.20 mm (n=15355) | caught 36%, false 41%, 0.18 mm (n=7590) | caught 74%, false 59%, 0.21 mm (n=16240) | caught 42%, false 49%, 0.20 mm (n=16095) |
| 0-24 h | caught 36%, false 32%, 0.33 mm (n=5595) | caught 43%, false 28%, 0.29 mm (n=2770) | caught 79%, false 48%, 0.30 mm (n=5680) | caught 48%, false 36%, 0.31 mm (n=5660) |
| 25-48 h | caught 19%, false 59%, 0.19 mm (n=5120) | caught 37%, false 45%, 0.16 mm (n=2530) | caught 77%, false 58%, 0.23 mm (n=5240) | caught 42%, false 51%, 0.21 mm (n=5180) |
| 49-72 h | caught 17%, false 66%, 0.05 mm (n=4640) | caught 9%, false 85%, 0.07 mm (n=2290) | caught 55%, false 80%, 0.09 mm (n=5320) | caught 25%, false 76%, 0.06 mm (n=5255) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2932) | 1.81 (-0.9, n=1590) | 1.84 (-1.3, n=3323) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
