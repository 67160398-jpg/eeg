
import serial
from serial.tools import list_ports

from tgam.packet_parser import packets
from tgam.decoder import decode_payload


def show_ports():
    ports = list_ports.comports()

    print("Available Serial Ports:")
    for port in ports:
        print(f"{port.device} - {port.description}")


def stream_raw_eeg(port, baudrate=57600):
    """
    Read TGAM serial data and yield decoded EEG values.
    """

    buffer = bytearray()

    try:
        with serial.Serial(port, baudrate, timeout=0.2) as ser:
            print(f"Connected to {port}")
            print("Streaming EEG data... Press Ctrl+C to stop")

            while True:
                data = ser.read(ser.in_waiting or 1)

                if not data:
                    continue

                buffer.extend(data)

                for payload in packets(buffer):
                    result = decode_payload(payload)

                    if "raw_eeg" in result:
                        yield result

    except serial.SerialException as e:
        print("Serial Error:", e)
        return


if __name__ == "__main__":
    show_ports()
