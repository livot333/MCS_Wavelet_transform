import pywt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class WaveletTransform:
    def __init__(self, dataset, rows_to_process):
        self.data = dataset
        self.rows_to_process = rows_to_process

    def process_signal(self, sampling_freq, scales, wavelet_type='morl'):
        results = {}

        for col in self.rows_to_process:
            signal = self.data[col].values
            dt = 1.0 / sampling_freq

            coeffs, freqs = pywt.cwt(signal, scales, wavelet_type, sampling_period=dt)

            results[col] = {
                'coeffs': coeffs,
                'freqs': freqs
            }

        return results

    def plot_wavelet(self, coeffs, freqs, sampling_freq, title):
        plt.figure(figsize=(12, 6))
        time = np.arange(coeffs.shape[1]) / sampling_freq

        plt.imshow(np.abs(coeffs), extent=[time.min(), time.max(), freqs.max(), freqs.min()], aspect='auto', cmap='jet')
        plt.colorbar(label='Amplitude')
        plt.xlabel('Time [s]')
        plt.ylabel('Frequency [Hz]')
        plt.title(title)
        plt.show()
