
def decode_payload(payload):
    """
    แปลงข้อมูล Payload จาก TGAM
    ให้เป็นค่าที่ Python สามารถนำไปใช้งานต่อได้
    """

    result = {}
    i = 0

    while i < len(payload):
        code = payload[i]
        i += 1

        # Data Code ที่มีค่า 1 byte
        if code in (0x02, 0x04, 0x05):
            if i >= len(payload):
                break

            value = payload[i]
            i += 1

            if code == 0x02:
                result["poor_signal"] = value

            elif code == 0x04:
                result["attention"] = value

            elif code == 0x05:
                result["meditation"] = value

        # Raw EEG: ข้อมูล signed 2 bytes
        elif code == 0x80:
            if i >= len(payload):
                break

            length = payload[i]
            i += 1

            if length != 2 or i + length > len(payload):
                break

            raw_bytes = payload[i:i + length]

            raw_value = int.from_bytes(
                raw_bytes,
                byteorder="big",
                signed=True
            )

            result["raw_eeg"] = raw_value
            i += length

        # Band Power: 8 ค่า แต่ละค่ามี 3 bytes
        elif code == 0x83:
            if i >= len(payload):
                break

            length = payload[i]
            i += 1

            if length != 24 or i + length > len(payload):
                break

            bands = []

            for _ in range(8):
                value = int.from_bytes(
                    payload[i:i + 3],
                    byteorder="big"
                )

                bands.append(value)
                i += 3

            result["band_power"] = bands

        else:
            # ข้าม Data Code ที่ยังไม่ได้รองรับ
            break

    return result
