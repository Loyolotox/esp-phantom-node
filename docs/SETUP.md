# Setup Guide

## 1. Install Tools

Install Python 3.10 or newer, then install `mpremote`:

```bash
python -m pip install --upgrade mpremote
```

The upload helper uses the `mpremote` command. On Windows, restart the terminal
after installation if the command is not found.

## 2. Download MicroPython

1. Open the MicroPython ESP32 download page:
   <https://micropython.org/download/esp32/>
2. Select the firmware that matches the ESP32 board you own.
3. Download the `.bin` firmware file.

## 3. Flash the Board

Connect the board using USB and find it using `mpremote`:

```bash
mpremote connect list
```

Erase and flash the board. Replace `PORT` with the detected serial port.

Linux/macOS example:

```bash
mpremote connect PORT fs ls
esptool.py erase_flash
esptool.py --chip esp32 --port PORT write_flash -z 0x1000 firmware.bin
```

Windows users may need to use `COM3`, `COM4`, or another `COM` port.

> Firmware addresses and board-specific flashing steps can differ. Follow the
> MicroPython download page for the exact model.

## 4. Upload the Project

Create a local configuration file:

```bash
cp config.example.py config.py
```

Upload the project from the repository directory:

```bash
python tools/upload.py PORT
```

Reset the ESP32 after the upload.

## 5. Open the Serial Console

```bash
mpremote connect PORT
```

Press `Ctrl+]` to leave the console.
