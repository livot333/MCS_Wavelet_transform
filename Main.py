import numpy as np
from Open_fiel import Open_file
from wavelet_transform import WaveletTransform
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

# -----------------------------
# PARAMETRY
# -----------------------------
file_path = r"D:\SKOLA\Vysoka skola\Inženýr\3.semestr\MIT\projekt_01\data\Station LONF1 - Long Key\2023.txt"
column_pass = [0, 1]
row_pass = [8, 9, 10, 11, 16, 17]


sampling_freq = 1/600 # 1 vzorek každých 600 sekund
scales = np.geomspace(15,500,num=350)       # wavelet scales


# -----------------------------
# NAČTENÍ DAT
# -----------------------------
open_data = Open_file(file_path=file_path, column_pass=column_pass, row_pass=row_pass)
processed = open_data.open_and_trim()


if processed is None:
    raise ValueError("Data nebyla načtena. Zkontrolujte file_path a formát souboru.")


print("Sloupce v datasetu:", processed.columns)

print(processed)
# -----------------------------
# VÝBĚR SLOUPCŮ PRO WAVELET
# -----------------------------
rows_to_process = processed.columns[[5]] # výběr podle indexu
print("Zpracovávané sloupce:", rows_to_process)


# -----------------------------
# WAVELET TRANSFORMACE
# -----------------------------
wavelet_tr = WaveletTransform(dataset=processed, rows_to_process=rows_to_process)
processed_wt = wavelet_tr.process_signal(scales=scales, sampling_freq=sampling_freq)
# print(processed_wt)

selected_col = rows_to_process[0]
data_to_plot = processed_wt[selected_col]


# VYKRESLENÍ VSTUPNÍHO SIGNÁLU (S DATUMY)
# -----------------------------
print("Vykresluji vstupní data...")

selected_col = rows_to_process[0]
signal_data = processed[selected_col].values
N = len(signal_data)
dt = 1.0 / sampling_freq 

# --- NOVINKA: Vytvoření reálných datumů ---
# Předpokládáme start 1.1.2023. 
# 'unit="s"' říká, že dt přičítáme v sekundách.
start_date = pd.Timestamp("2023-01-01")
time_dates = start_date + pd.to_timedelta(np.arange(N) * dt, unit='s')

# Vykreslení
plt.figure(figsize=(12, 4), num="Vstupní signál")
plt.plot(time_dates, signal_data, color='navy', linewidth=1, label=f'Sloupec {selected_col}')

# --- FORMÁTOVÁNÍ OSY X ---
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%d. %m.')) # Formát: 15. 02.
plt.gca().xaxis.set_major_locator(mdates.MonthLocator()) # Hlavní dílky po měsících
plt.gcf().autofmt_xdate() # Otočí popisky, aby se nepřekrývaly

plt.title(f'Vstupní signál: Sloupec {selected_col}')
plt.ylabel('Hodnota')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim([time_dates[0], time_dates[-1]]) # Oříznutí přesně na začátek a konec roku

# plt.show() # NECHAT ZAKOMENTOVANÉ, ABY SE OTEVŘELO AŽ S WAVELETEM

# A pošleme je přímo do funkce plot
wavelet_tr.plot_wavelet(
    coeffs=data_to_plot['coeffs'], 
    freqs=data_to_plot['freqs'], 
    sampling_freq=sampling_freq
)