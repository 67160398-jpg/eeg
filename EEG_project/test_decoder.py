
from tgam.decoder import decode_payload

# ตัวอย่าง Payload จากสไลด์
payload = bytearray.fromhex("80 02 00 32")

result = decode_payload(payload)

print("Decoded Data:", result)
print("Raw EEG:", result.get("raw_eeg"))
