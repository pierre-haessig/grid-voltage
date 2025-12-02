# Siglent Oscilloscope data preprocessing: script version
# see notebook for the documentation of the processing stages
# Pierre Haessig, October 2025

from scipy.signal import decimate
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Record description
channels = [1,2,3]
title = 'Three-phase voltage record (2025-10-08)'
fname_template = 'raw data/SDS1204X_HD_CSV_C/SDS1204X_HD_CSV_C{:d}_2025-10-08.csv'

channels = [1]
title = 'Grid voltage record (2025-12-02)'
fname_template = 'raw data/SDS1204X_HD_CSV_C{:d}_2025-12-02.csv'

# Where to save plot and decimated CSV file
out_fname = 'Grid_volt_3ph_2025-10-08'
out_fname = 'Grid_volt_2025-12-02'

ch_label_template = 'V{:d}'
unit = 'V'

# Decimation factor
f_in = 100e6 # 100 Mhz
n_decim = 1000 # 100 MHz → 100 kHz
f_decim = f_in/n_decim



# Read each channel file, and decimate
ch_values = []
for i in channels:
    fname = fname_template.format(i)
    print(f'Reading {fname}...')
    df = pd.read_csv(fname, skiprows=11)
    ch_decim = decimate(df.Value, n_decim, n=2)
    ch_values.append(ch_decim)

# Decimated time vector:
# Note: 3 options to define time offset: 0 offset, -25 ms offset (i.e. centered at 0) or reuse the original data record offset
t_decim = np.arange(len(ch_decim))/f_decim -25e-3 #+ df.Second[0]

# Plot decimated record
print('Plot of decimated record')
fig, ax = plt.subplots(figsize=(6,2.5))
for i, ch in enumerate(ch_values):
    label = ch_label_template.format(i+1)
    ax.plot(t_decim*1000, ch, label=label)
ax.set(
    title=title,
    xlabel='time (ms)',
    ylabel=unit
)
ax.legend(loc='upper right')
ax.grid(True)
fig.tight_layout()
fig.savefig(out_fname+'.png', dpi=300)

# Assemble in one Dataframe
ch_dict = {} # {label: channel}
for i, ch in enumerate(ch_values):
    label = ch_label_template.format(i+1)
    ch_dict[label] = ch
df_all = pd.DataFrame(ch_dict, index=t_decim)
df_all.index.name = 't_sec'

# To CSV (float format: 5 digits, that is 10µs rounding of time, which is exactly the time step! → 176 kB
print(f'Saving decimated data to {out_fname}.csv...')
with open(out_fname  + '.csv', 'w') as out:
    out.write(f'{title}\n')
    out.write(f'Decimated record (n_decim = {n_decim}, f_decim = {f_decim/1000:.1f} kHz)\n')
    df_all.to_csv(out, float_format='%.5f')
