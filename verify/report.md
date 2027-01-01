# Forecast check

Updated 2027-01-01T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=12131) | 1.17 (+0.1, n=6137) | 2.35 (-1.8, n=12857) | 1.57 (-1.1, n=12442) |
| 0-24 h | 2.01 (-0.2, n=4394) | 1.13 (+0.1, n=2217) | 2.22 (-1.7, n=4465) | 1.29 (-0.9, n=4350) |
| 25-48 h | 2.10 (-0.2, n=4051) | 1.15 (+0.1, n=2046) | 2.36 (-1.8, n=4137) | 1.41 (-1.0, n=4007) |
| 49-72 h | 2.18 (-0.0, n=3686) | 1.24 (+0.2, n=1874) | 2.46 (-1.9, n=4255) | 2.01 (-1.5, n=4085) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=3390) | 0.97 (+0.7, n=1716) | 1.57 (-1.5, n=3590) | 1.45 (-1.2, n=3481) |
| Sinj | 2.38 (-0.6, n=425) | 2.13 (+0.1, n=216) | 3.37 (-2.5, n=455) | 2.25 (-0.1, n=430) |
| Makarska | 3.12 (-3.1, n=3390) | 1.37 (-0.1, n=1716) | 4.41 (-4.4, n=3590) | 2.16 (-2.1, n=3481) |
| Hvar | 1.07 (-0.1, n=3365) | 1.01 (+0.0, n=1703) | 1.19 (-0.5, n=3563) | 1.24 (-0.8, n=3455) |
| Komiža | 1.81 (+1.4, n=1561) | 1.29 (-0.2, n=786) | 1.74 (+0.7, n=1659) | 1.07 (-0.1, n=1595) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6513) | caught 66%, false 54%, 0.11 mm (n=3226) | caught 92%, false 76%, 0.19 mm (n=6876) | caught 57%, false 62%, 0.10 mm (n=6819) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2340) | caught 65%, false 42%, 0.14 mm (n=1158) | caught 92%, false 70%, 0.23 mm (n=2378) | caught 60%, false 51%, 0.14 mm (n=2364) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2154) | caught 67%, false 58%, 0.13 mm (n=1068) | caught 94%, false 73%, 0.19 mm (n=2196) | caught 55%, false 59%, 0.10 mm (n=2175) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2019) | caught 67%, false 73%, 0.06 mm (n=1000) | caught 86%, false 87%, 0.13 mm (n=2302) | caught 48%, false 84%, 0.07 mm (n=2280) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=16620) | caught 41%, false 39%, 0.20 mm (n=8220) | caught 76%, false 55%, 0.24 mm (n=17575) | caught 46%, false 43%, 0.21 mm (n=17405) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=6020) | caught 44%, false 29%, 0.31 mm (n=2980) | caught 79%, false 46%, 0.32 mm (n=6120) | caught 49%, false 33%, 0.31 mm (n=6080) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5540) | caught 41%, false 42%, 0.18 mm (n=2740) | caught 79%, false 55%, 0.26 mm (n=5660) | caught 46%, false 45%, 0.22 mm (n=5600) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=5060) | caught 31%, false 57%, 0.10 mm (n=2500) | caught 68%, false 69%, 0.13 mm (n=5795) | caught 42%, false 59%, 0.09 mm (n=5725) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3164) | 1.80 (-0.9, n=1716) | 1.84 (-1.3, n=3590) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
