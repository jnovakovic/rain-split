# Forecast check

Updated 2026-12-30T08:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.24 (-0.1, n=9731) | 1.21 (+0.2, n=4937) | 2.46 (-1.8, n=10333) | 1.65 (-1.2, n=9944) |
| 0-24 h | 2.14 (-0.1, n=3594) | 1.15 (+0.1, n=1817) | 2.30 (-1.7, n=3643) | 1.35 (-1.0, n=3550) |
| 25-48 h | 2.25 (-0.1, n=3251) | 1.19 (+0.2, n=1646) | 2.48 (-1.9, n=3337) | 1.49 (-1.0, n=3207) |
| 49-72 h | 2.34 (+0.1, n=2886) | 1.32 (+0.4, n=1474) | 2.63 (-2.0, n=3353) | 2.13 (-1.6, n=3187) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.35 (+2.3, n=2718) | 0.94 (+0.6, n=1380) | 1.69 (-1.6, n=2884) | 1.60 (-1.4, n=2781) |
| Sinj | 2.53 (-0.4, n=341) | 2.46 (+0.2, n=174) | 3.48 (-2.5, n=366) | 2.45 (+0.1, n=344) |
| Makarska | 3.21 (-3.2, n=2718) | 1.39 (+0.1, n=1380) | 4.52 (-4.5, n=2884) | 2.11 (-2.0, n=2781) |
| Hvar | 1.19 (-0.1, n=2717) | 1.09 (+0.1, n=1379) | 1.28 (-0.5, n=2882) | 1.35 (-0.9, n=2780) |
| Komiža | 2.05 (+1.6, n=1237) | 1.35 (+0.0, n=624) | 1.96 (+0.8, n=1317) | 1.16 (-0.1, n=1258) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5169) | caught 61%, false 42%, 0.10 mm (n=2554) | caught 90%, false 64%, 0.12 mm (n=5464) | caught 52%, false 55%, 0.09 mm (n=5419) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1892) | caught 63%, false 33%, 0.14 mm (n=934) | caught 91%, false 62%, 0.18 mm (n=1918) | caught 59%, false 48%, 0.15 mm (n=1916) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1706) | caught 61%, false 50%, 0.12 mm (n=844) | caught 93%, false 61%, 0.12 mm (n=1748) | caught 51%, false 56%, 0.10 mm (n=1727) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1571) | caught 33%, false 70%, 0.04 mm (n=776) | caught 72%, false 82%, 0.05 mm (n=1798) | caught 12%, false 92%, 0.03 mm (n=1776) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13260) | caught 44%, false 35%, 0.20 mm (n=6540) | caught 78%, false 52%, 0.22 mm (n=14045) | caught 45%, false 41%, 0.22 mm (n=13905) |
| 0-24 h | caught 38%, false 29%, 0.37 mm (n=4900) | caught 48%, false 26%, 0.33 mm (n=2420) | caught 81%, false 43%, 0.33 mm (n=4970) | caught 50%, false 31%, 0.34 mm (n=4960) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4420) | caught 45%, false 40%, 0.18 mm (n=2180) | caught 81%, false 53%, 0.25 mm (n=4540) | caught 45%, false 46%, 0.23 mm (n=4480) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3940) | caught 12%, false 82%, 0.08 mm (n=1940) | caught 52%, false 79%, 0.08 mm (n=4535) | caught 16%, false 79%, 0.06 mm (n=4465) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2548) | 1.78 (-1.0, n=1380) | 1.77 (-1.2, n=2884) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
