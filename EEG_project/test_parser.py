
from tgam.packet_parser import packets

# ตัวอย่าง Packet จากสไลด์ 78
data = bytearray.fromhex("AA AA 04 80 02 00 32 4B")

result = list(packets(data))

print("Packet:", result)
print("Payload:", result[0].hex(" ").upper())
