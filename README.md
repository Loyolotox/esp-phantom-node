# ESP Phantom Node

ESP Phantom Node is a beginner-friendly MicroPython template for ESP32 boards.
It provides a clean project structure, Wi-Fi configuration, a reusable LED helper,
and a minimal blinking-LED example.

## Project Structure

```text
esp-phantom-node/
├── boot.py                 # Runs when the ESP32 starts
├── main.py                 # Main application entry point
├── config.example.py       # Template for device configuration
├── lib/
│   └── led.py              # LED helper
├── docs/
│   └── SETUP.md            # MicroPython setup instructions
├── tools/
│   └── upload.py           # Optional upload helper
├── .gitignore
└── README.md
```

## Requirements

- An ESP32 board
- A USB cable
- Python 3.10 or newer
- MicroPython firmware for ESP32

See [the setup guide](docs/SETUP.md) for installation and flashing instructions.

## Quick Start

1. Flash MicroPython to the ESP32.
2. Copy `config.example.py` to `config.py`.
3. Edit `config.py` and set `WIFI_SSID` and `WIFI_PASSWORD`.
4. Copy `boot.py`, `main.py`, `config.py`, and `lib/` to the ESP32.
5. Reset the board.

The onboard LED should blink while the ESP32 is running.
The Wi-Fi settings are optional: set `WIFI_ENABLED` to `false` to skip Wi-Fi.

## Configuration

```python
WIFI_ENABLED = False
WIFI_SSID = "Your Wi-Fi name"
WIFI_PASSWORD = "Your Wi-Fi password"
LED_PIN = 2
LED_BLINK_INTERVAL_MS = 500
```

Common onboard LED pins differ between ESP32 boards. Change `LED_PIN` if the
LED on your board does not blink.

## Development Notes

- `boot.py` should stay small and only contain board startup code.
- `main.py` is the application entry point.
- Put reusable code in `lib/`.
- Never commit `config.py`, because it contains private Wi-Fi credentials.
