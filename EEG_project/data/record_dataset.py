
import csv
import os
from datetime import datetime

import numpy as np

from processing.fft import calculate_fft
from processing.feature_extraction import extract_features


# Configuration
SAMPLING_RATE = 512
WINDOW_SIZE = 2
SAMPLES_PER_WINDOW = SAMPLING_RATE * WINDOW_SIZE

DATASET_PATH = "data/eeg_dataset.csv"

CSV_COLUMNS = [
    "timestamp",
    "delta_power",
    "theta_power",
    "alpha_power",
    "beta_power",
    "gamma_power",
    "delta_relative",
    "theta_relative",
    "alpha_relative",
    "beta_relative",
    "gamma_relative",
    "label"
]


def prepare_dataset():
    """Create the CSV file and header if it does not exist."""

    os.makedirs("data", exist_ok=True)

    if not os.path.exists(DATASET_PATH):
        with open(DATASET_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(CSV_COLUMNS)

        print("Created dataset:", DATASET_PATH)


def save_features(features, label):
    """Save one EEG feature window to CSV."""

    if label not in (0, 1):
        raise ValueError("Label must be 0 (Resting) or 1 (Thinking)")

    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        **features,
        "label": label
    }

    with open(DATASET_PATH, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
        writer.writerow(row)

    print(f"Saved EEG window | Label: {label}")


def process_window(raw_samples, label):
    """Convert one raw EEG window into features and save it."""

    if len(raw_samples) != SAMPLES_PER_WINDOW:
        raise ValueError(
            f"Expected {SAMPLES_PER_WINDOW} samples, "
            f"got {len(raw_samples)}"
        )

    frequencies, power = calculate_fft(
        raw_samples,
        sampling_rate=SAMPLING_RATE
    )

    features = extract_features(frequencies, power)

    save_features(features, label)

    return features


def record_from_tgam(port, label):
    """Collect EEG samples from TGAM and save complete windows."""

    from tgam.serial_reader import stream_raw_eeg

    if label not in (0, 1):
        raise ValueError("Label must be 0 (Resting) or 1 (Thinking)")

    samples = []

    print(f"Starting recording: {'Resting' if label == 0 else 'Thinking'}")
    print("Press Ctrl+C to stop.")

    try:
        for result in stream_raw_eeg(port):
            raw_value = result["raw_eeg"]
            samples.append(raw_value)

            if len(samples) >= SAMPLES_PER_WINDOW:
                window = samples[:SAMPLES_PER_WINDOW]
                samples = samples[SAMPLES_PER_WINDOW:]

                features = process_window(window, label)
                print("Features:", features)

    except KeyboardInterrupt:
        print("\nRecording stopped.")
        print("Remaining incomplete samples:", len(samples))


if __name__ == "__main__":
    prepare_dataset()
    print("EEG Dataset Recorder is ready.")
    print("Sampling rate:", SAMPLING_RATE, "Hz")
    print("Window size:", WINDOW_SIZE, "seconds")
    print("Samples per window:", SAMPLES_PER_WINDOW)
    print("Labels: 0 = Resting, 1 = Thinking")
