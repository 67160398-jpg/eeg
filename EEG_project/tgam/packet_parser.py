
def packets(buf):
    while len(buf) >= 4:

        # ตรวจสอบ Header
        n = buf[2]

        if buf[:2] != b'\xaa\xaa' or n > 169:
            del buf[0]
            continue

        # รอจนกว่าจะได้รับ Packet ครบ
        if len(buf) < n + 4:
            return

        # แยก Payload และ Checksum
        payload = buf[3:3+n]
        checksum = buf[3+n]

        # ตรวจสอบ Checksum
        if (sum(payload) + checksum) % 256 != 255:
            del buf[0]
            continue

        # ลบ Packet ที่อ่านแล้วออกจาก Buffer
        del buf[:n+4]

        yield payload
