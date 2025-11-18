import pywt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter


class WaveletTransform:
    def __init__(self, dataset, rows_to_process):
        self.data = dataset
        self.rows_to_process = rows_to_process

    def process_signal(self, sampling_freq, scales, wavelet_type='morl'):
        results = {}

        for col in self.rows_to_process:
            signal = self.data[col].values
            dt = 1.0 / sampling_freq
            print("NaN ve vstupním signálu:", np.isnan(signal).any())
            print("Počet NaN:", np.isnan(signal).sum())
            print("Indexy NaN:", np.where(np.isnan(signal))[0][:20])

            coeffs, freqs = pywt.cwt(signal, scales, wavelet_type, sampling_period=dt)

            results[col] = {
                'coeffs': coeffs,
                'freqs': freqs
            }

        self.last_coeffs = coeffs 
        self.last_freqs = freqs

        return results

    def plot_wavelet(self, coeffs=None, freqs=None, sampling_freq=None):
        """
        Vykreslí skalogram (výsledek CWT).
        """
        # 1. Načtení hodnot (buď z parametrů, nebo z paměti self)
        coeffs = coeffs if coeffs is not None else getattr(self, 'last_coeffs', None)
        freqs = freqs if freqs is not None else getattr(self, 'last_freqs', None)
        sampling_freq = sampling_freq if sampling_freq is not None else getattr(self, 'last_sampling_freq', None)

        # 2. Kontrola, zda máme co vykreslovat
        if coeffs is None or freqs is None or sampling_freq is None:
            raise ValueError("Chybí data pro graf! Nejdříve spusť 'process_signal()' nebo předej parametry.")

        # 3. Příprava časové osy
        # Počet sloupců v matici coeffs odpovídá délce signálu v čase
        time = np.arange(coeffs.shape[1]) / sampling_freq

        # 4. Vykreslení
        plt.figure(figsize=(12, 6))
        periods_hours =  (freqs * 3600)
        N = coeffs.shape[1]
        time_seconds = np.arange(N) / sampling_freq
        time_days = time_seconds / 86400
        
        # Extent nastavuje hranice os: [left, right, bottom, top]
        # CWT vrací pole, kde index 0 (řádek nahoře) je obvykle nejvyšší frekvence (nejmenší měřítko).
        # Proto 'top' dáváme freqs[0] a 'bottom' freqs[-1].
        extent = [time_days[0], time_days[-1], periods_hours[-1], periods_hours[0]]

        

        # Používáme np.abs(), protože coeffs jsou komplexní čísla
        # aspect='auto' zajistí, že se graf nedeformuje do čtverce
        plt.imshow(np.abs(coeffs), extent=extent, aspect='auto', cmap='jet', interpolation='bilinear')
        plt.yscale('log')
        
        # Formátování čísel osy Y (aby to nepsalo 10^1, ale 10)
        plt.gca().yaxis.set_major_formatter(ScalarFormatter())
        
        plt.colorbar(label='Amplituda (Magnitude)')
        plt.xlabel('Čas [dny]')
        plt.ylabel('Perioda [h]')
        plt.title('Skalogram vlnkové transformace')
        plt.show()
