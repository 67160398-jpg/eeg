
import numpy as np
from processing.fft import calculate_fft

# จำลองสัญญาณ EEG ความถี่ 10 Hz
sampling_rate = 512
duration = 2

time = np.arange(0, duration, 1 / sampling_rate)

signal = np.sin(2 * np.pi * 10 * time)

# คำนวณ FFT
frequencies, power = calculate_fft(
    signal,
    sampling_rate
)

# หาความถี่ที่มีพลังงานสูงที่สุด
peak_index = np.argmax(power)
peak_frequency = frequencies[peak_index]

print("Peak Frequency:", peak_frequency, "Hz")
