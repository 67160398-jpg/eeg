
import numpy as np

from processing.fft import calculate_fft
from processing.feature_extraction import extract_features


# ตั้งค่าจำลอง
sampling_rate = 512
duration = 2

time = np.arange(
    0,
    duration,
    1 / sampling_rate
)

# สร้างคลื่นจำลอง 10 Hz (Alpha)
signal = np.sin(2 * np.pi * 10 * time)

# คำนวณ FFT
frequencies, power = calculate_fft(
    signal,
    sampling_rate
)

# สกัด Features
features = extract_features(
    frequencies,
    power
)

# แสดงผล
print("EEG Features:")

for name, value in features.items():
    print(f"{name}: {value:.4f}")
