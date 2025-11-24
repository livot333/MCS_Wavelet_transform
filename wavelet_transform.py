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

    def plot_wavelet(self, coeffs=None, freqs=None, sampling_freq=None, log_scale=False):
        """
        Vykreslí skalogram (výsledek CWT) pomocí pcolormesh pro přesné osy.
        """
        # 1. Načtení hodnot
        coeffs = coeffs if coeffs is not None else getattr(self, 'last_coeffs', None)
        freqs = freqs if freqs is not None else getattr(self, 'last_freqs', None)
        sampling_freq = sampling_freq if sampling_freq is not None else getattr(self, 'last_sampling_freq', None)

        # 2. Kontrola dat
        if coeffs is None or freqs is None or sampling_freq is None:
            raise ValueError("Chybí data pro graf! Nejdříve spusť 'process_signal()' nebo předej parametry.")

        # 3. Příprava os
        N = coeffs.shape[1]
        time_seconds = np.arange(N) / sampling_freq
        time_days = time_seconds / 86400  # Osa X: Dny

        with np.errstate(divide='ignore'):
            periods_seconds = 1 / freqs
            periods_hours = periods_seconds / 3600
        
        # 4. Vykreslení pomocí pcolormesh
        plt.figure(figsize=(12, 6))

        plt.pcolormesh(time_days, periods_hours, np.abs(coeffs), shading='gouraud', cmap='jet')


        if log_scale:
            plt.yscale('log')
        else:
            plt.yscale('linear') 


        # Formátování čísel osy Y
        plt.gca().yaxis.set_major_formatter(ScalarFormatter())
        plt.ylim(50, 150)
        plt.colorbar(label='Amplituda (Magnitude)')
        plt.xlabel('Čas [dny]')
        plt.ylabel('Perioda [h]')
        plt.title('Skalogram vlnkové transformace')
        
        # Omezíme rozsah osy Y přesně na naše data, aby tam nebylo bílé místo
        plt.ylim(periods_hours.min(), periods_hours.max())
        plt.tight_layout()
        plt.show()