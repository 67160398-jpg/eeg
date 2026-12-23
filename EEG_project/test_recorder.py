
from data.record_dataset import (
    prepare_dataset,
    process_window,
    record_from_tgam
)

print("1. Dataset Recorder imported successfully")

prepare_dataset()
print("2. Dataset preparation successful")

print("3. Process window function is available:",
      callable(process_window))

print("4. TGAM recording function is available:",
      callable(record_from_tgam))

print("\nAll recorder modules are ready.")
