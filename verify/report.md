# Forecast check

Updated 2026-12-21T10:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.06 (+0.0, n=685) | 0.90 (-0.1, n=383) | 1.54 (-1.3, n=856) | 0.93 (-0.7, n=597) |
| 0-24 h | 0.97 (+0.1, n=514) | 0.90 (-0.2, n=277) | 1.55 (-1.4, n=587) | 0.91 (-0.7, n=470) |
| 25-48 h | 1.33 (-0.0, n=171) | 0.88 (+0.0, n=106) | 1.51 (-1.1, n=257) | 1.02 (-0.7, n=127) |
| 49-72 h | – | – | 1.27 (+0.1, n=12) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.48 (+1.5, n=192) | 1.21 (+1.2, n=108) | 0.70 (-0.6, n=240) | 0.67 (-0.5, n=168) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.62 (-2.6, n=30) | 0.70 (-0.6, n=20) |
| Makarska | 1.39 (-1.4, n=192) | 1.07 (-1.0, n=108) | 3.60 (-3.6, n=240) | 1.86 (-1.9, n=168) |
| Hvar | 0.44 (-0.0, n=191) | 0.50 (-0.4, n=107) | 0.49 (-0.3, n=238) | 0.43 (-0.2, n=167) |
| Komiža | 0.68 (+0.5, n=86) | 0.71 (-0.6, n=46) | 0.81 (+0.6, n=108) | 0.63 (+0.1, n=74) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 20%, 0.76 mm (n=273) | caught 72%, false 22%, 0.77 mm (n=117) | caught 97%, false 45%, 0.93 mm (n=355) | caught 61%, false 35%, 0.75 mm (n=315) |
| 0-24 h | caught 40%, false 19%, 0.74 mm (n=228) | caught 66%, false 25%, 0.69 mm (n=102) | caught 98%, false 51%, 0.85 mm (n=271) | caught 64%, false 39%, 0.69 mm (n=252) |
| 25-48 h | caught 3%, false 50%, 0.85 mm (n=45) | caught 100%, false 7%, 1.30 mm (n=15) | caught 95%, false 23%, 1.16 mm (n=84) | caught 56%, false 18%, 1.00 mm (n=63) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 8%, 2.20 mm (n=735) | caught 60%, false 7%, 2.16 mm (n=315) | caught 85%, false 16%, 1.75 mm (n=945) | caught 55%, false 11%, 2.01 mm (n=840) |
| 0-24 h | caught 40%, false 9%, 2.00 mm (n=600) | caught 55%, false 9%, 2.07 mm (n=270) | caught 84%, false 19%, 1.53 mm (n=705) | caught 55%, false 15%, 1.79 mm (n=660) |
| 25-48 h | caught 20%, false 0%, 3.08 mm (n=135) | caught 86%, false 3%, 2.73 mm (n=45) | caught 89%, false 7%, 2.40 mm (n=240) | caught 55%, false 0%, 2.84 mm (n=180) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.44 (-0.1, n=192) | 2.48 (-0.4, n=108) | 3.18 (-2.2, n=240) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
