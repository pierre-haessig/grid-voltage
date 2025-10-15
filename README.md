# Grid voltage analysis

Pierre Haessig, October 2025

This repository contains:

- a record of **actual three-phase grid voltage**
- an **analysis of the harmonics** of one phase voltage (Python+Scipy)

The code and the data is openly available under a [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

## Grid voltage record

Actual grid voltage at [CentraleSupélec, Rennes campus](https://www.centralesupelec.fr/campus/rennes) was recorded in October 2025. Hardware description:

- voltage measured at the output of a 12V three-phase transformer (i.e. about 15.4 Vrms when)
- directly connected to a Siglent 200 MHz → acquisition at 100 Msamples/s
- decimated to 100 kHz . In particuliar, this removes the high frequency noise due to the antialiasing low pass filter used before decimation. See notebook [Scope data preprocess.ipynb](Scope%20data%20preprocess.ipynb) for actual data preprocessing code.

![Three-phase_volt_100kHz](Three-phase_volt_100kHz.png)

To avoid overload this repo with the 3×160 MB CSV files of the raw record, only the decimated data is avaible: [Three-phase_volt_100kHz.csv](Three-phase_volt_100kHz.csv) (180 kB). Content:

```
t_sec,V1,V2,V3
-0.02500,-21.02044,11.22374,9.44909
-0.02499,-21.01226,11.17632,9.52264
... 5000 rows + header
```

## Harmonics analysis

A least square fitting method (i.e. no FFT) is used to estimate the harmonic content. 

Findings:

- dominant harmonic ranks are 5 (2.7%) and 5 (1.6%)
- then comes rank 3 (0.65%)
- all others (2, 9, 11, 13...) are below 0.22%

See code and results in [Voltage harmonics estimation.ipynb](Voltage%20harmonics%20estimation.ipynb) notebook.

![Grid_harmonics_analysis](Grid_harmonics_analysis.png)
