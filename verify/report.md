# Forecast check

Updated 2026-12-31T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10595) | 1.19 (+0.2, n=5369) | 2.42 (-1.8, n=11254) | 1.61 (-1.2, n=10844) |
| 0-24 h | 2.11 (-0.2, n=3882) | 1.13 (+0.1, n=1961) | 2.28 (-1.7, n=3952) | 1.33 (-0.9, n=3838) |
| 25-48 h | 2.22 (-0.1, n=3539) | 1.17 (+0.2, n=1790) | 2.44 (-1.8, n=3625) | 1.45 (-1.0, n=3495) |
| 49-72 h | 2.30 (+0.0, n=3174) | 1.28 (+0.3, n=1618) | 2.56 (-1.9, n=3677) | 2.08 (-1.6, n=3511) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.32 (+2.3, n=2970) | 0.97 (+0.6, n=1506) | 1.64 (-1.6, n=3151) | 1.52 (-1.2, n=3044) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.39 (-2.4, n=393) | 2.42 (+0.1, n=368) |
| Makarska | 3.21 (-3.2, n=2970) | 1.36 (+0.0, n=1506) | 4.49 (-4.5, n=3151) | 2.12 (-2.0, n=3044) |
| Hvar | 1.14 (-0.1, n=2957) | 1.04 (+0.1, n=1499) | 1.23 (-0.5, n=3137) | 1.31 (-0.9, n=3030) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1422) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5673) | caught 61%, false 47%, 0.10 mm (n=2806) | caught 90%, false 67%, 0.11 mm (n=5998) | caught 52%, false 58%, 0.09 mm (n=5945) |
| 0-24 h | caught 36%, false 44%, 0.14 mm (n=2060) | caught 63%, false 36%, 0.13 mm (n=1018) | caught 91%, false 62%, 0.17 mm (n=2096) | caught 59%, false 48%, 0.13 mm (n=2084) |
| 25-48 h | caught 10%, false 73%, 0.07 mm (n=1874) | caught 61%, false 54%, 0.11 mm (n=928) | caught 93%, false 63%, 0.12 mm (n=1916) | caught 51%, false 57%, 0.09 mm (n=1895) |
| 49-72 h | caught 11%, false 71%, 0.01 mm (n=1739) | caught 33%, false 80%, 0.04 mm (n=860) | caught 72%, false 87%, 0.05 mm (n=1986) | caught 12%, false 94%, 0.03 mm (n=1966) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 40%, 0.20 mm (n=14520) | caught 44%, false 38%, 0.19 mm (n=7170) | caught 77%, false 55%, 0.21 mm (n=15380) | caught 46%, false 44%, 0.20 mm (n=15220) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5320) | caught 48%, false 27%, 0.30 mm (n=2630) | caught 81%, false 44%, 0.30 mm (n=5415) | caught 51%, false 32%, 0.31 mm (n=5380) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4840) | caught 46%, false 43%, 0.17 mm (n=2390) | caught 80%, false 55%, 0.23 mm (n=4960) | caught 46%, false 48%, 0.21 mm (n=4900) |
| 49-72 h | caught 6%, false 81%, 0.05 mm (n=4360) | caught 14%, false 84%, 0.07 mm (n=2150) | caught 52%, false 82%, 0.08 mm (n=5005) | caught 19%, false 82%, 0.05 mm (n=4940) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2779) | 1.77 (-0.9, n=1506) | 1.77 (-1.2, n=3151) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
