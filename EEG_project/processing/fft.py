
import numpy as np
from scipy.fft import rfft, rfftfreq


def calculate_fft(signal, sampling_rate=512):
    """
    แปลง Raw EEG จาก Time Domain เป็น Frequency Domain

    signal: ข้อมูล Raw EEG
    sampling_rate: จำนวนตัวอย่างต่อวินาที (Hz)
    """

    signal = np.asarray(signal, dtype=float)

    if signal.ndim != 1:
        raise ValueError("Signal must be one-dimensional")

    if len(signal) < 2:
        raise ValueError("Signal must contain at least 2 samples")

    # ลบค่าเฉลี่ยของสัญญาณ
    signal = signal - np.mean(signal)

    # คำนวณ FFT
    fft_values = np.abs(rfft(signal))

    # คำนวณแกนความถี่
    frequencies = rfftfreq(
        len(signal),
        d=1 / sampling_rate
    )

    # แปลงเป็น Power Spectrum
    power = fft_values ** 2

    return frequencies, power
