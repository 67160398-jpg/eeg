
import numpy as np


# กำหนดช่วงความถี่ของคลื่นสมอง
BANDS = {
    "delta": (0.5, 4),
    "theta": (4, 8),
    "alpha": (8, 13),
    "beta": (13, 30),
    "gamma": (30, 100)
}


def extract_features(frequencies, power):
    """
    แยกพลังงาน FFT ออกเป็น 5 ย่านความถี่

    frequencies: แกนความถี่จาก FFT
    power: Power Spectrum จาก FFT
    """

    frequencies = np.asarray(frequencies)
    power = np.asarray(power)

    features = {}

    total_power = np.sum(power)

    for band_name, (low, high) in BANDS.items():

        # เลือกความถี่ที่อยู่ในช่วงของแต่ละ Band
        mask = (frequencies >= low) & (frequencies < high)

        # รวมพลังงานของความถี่ในช่วงนั้น
        band_power = np.sum(power[mask])

        # คำนวณ Relative Power
        relative_power = (
            band_power / total_power
            if total_power > 0 else 0
        )

        features[f"{band_name}_power"] = float(band_power)
        features[f"{band_name}_relative"] = float(relative_power)

    return features
