import asyncio
import serial.tools.list_ports
from meshcore import MeshCore

DEFAULT_SERIAL = "/dev/ttyACM0"
DEFAULT_NAME = "My observer"


def list_serial_ports():
    ports = list(serial.tools.list_ports.comports())
    if ports:
        print("\nAvailable serial ports:")
        for port in ports:
            print(f"  {port.device}")
        print()
    else:
        print("No serial ports found.")
        print()


async def main():
    list_serial_ports()
    serial_port = (
        input(f"Enter serial port [{DEFAULT_SERIAL}]: ").strip() or DEFAULT_SERIAL
    )
    device_name = input(f"Enter device name [{DEFAULT_NAME}]: ").strip() or DEFAULT_NAME

    device = await MeshCore.create_serial(serial_port, default_timeout=5.0)
    if device is None:
        print("Failed to connect to device")
        return

    await device.commands.set_name(device_name)
    await asyncio.sleep(0.5)

    await device.commands.send_appstart()

    name = device.self_info.get("name", "unknown")
    print(f"Device name: {name}")

    await device.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
