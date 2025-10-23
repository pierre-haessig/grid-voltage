# Grid voltage analysis

Pierre Haessig, October 2025

This repository contains:

- a record of **actual three-phase grid voltage**
- an **analysis of the harmonics** of one phase voltage (Python+Scipy)

The code and the data is openly available under a [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

## Grid voltage records

Records of actual grid voltage at [CentraleSupélec, Rennes campus](https://www.centralesupelec.fr/campus/rennes), as seen through a 12 V tranformer.

List of records:

- 8 October 2025: three-phase record
- 20 October 2025: only one phase (to see the change in harmonic content)

Files available in [data](data) folder as CSV.

Example file content ([Grid_volt_3ph_2025-10-08.csv](data/Grid_volt_3ph_2025-10-08.csv)):

- two lines of comment 
- 1 header line
- 5000 rows of data

```
Three-phase voltage record (2025-10-08)
Decimated record (n_decim = 1000, f_decim = 100.0 kHz)
t_sec,V1,V2,V3
-0.02500,-21.02044,11.22374,9.44909
-0.02499,-21.01226,11.17632,9.52264
...
```

### Record procedure description

- voltage measured at the output of a 12V three-phase transformer (i.e. about 15.4 Vrms in open circuit condition)
- directly connected to a Siglent 200 MHz oscilloscope → acquisition at 100 Msamples/s
- recorded for 50 ms (i.e. 2.5 electric periods)

### Record preprocessing

Raw 100 Hz data is decimated (downsampled) down to 100 kHz . In particular, this removes the high frequency noise due to the antialiasing low pass filter used before decimation.

See notebook [Scope data preprocess.ipynb](Scope%20data%20preprocess.ipynb) for data preprocessing code logic. Final version of the preprocessing code is in the [scope_data_preprocess.py](scope_data_preprocess.py) script variant.

![Three-phase grid voltage record from 2025-10-08](Grid_volt_3ph_2025-10-08.png)

To avoid overload this repo with the 160 MB/channel CSV files of the raw record, only the decimated data is version controlled. Still, full resolution 100 MHz raw data is available upon request.

## Harmonics analysis

A least square fitting method (i.e. no FFT) is used to estimate the harmonic content. 

Findings:

- dominant harmonic ranks are 5 (2.7%) and 5 (1.6%)
- then comes rank 3 (0.65%)
- all others (2, 9, 11, 13...) are below 0.22%

See code and results in [Voltage harmonics estimation.ipynb](Voltage%20harmonics%20estimation.ipynb) notebook.

See table [Grid_harmonics_2025-10-08.csv](Grid_harmonics_2025-10-08.csv) for detailed harmonic analysis.

![Grid_harmonics_decomp_2025-10-08](Grid_harmonics_decomp_2025-10-08.png)