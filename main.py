import time

try:
    import config
except ImportError:
    config = None

from lib.led import LED


def connect_wifi():
    if config is None or not getattr(config, "WIFI_ENABLED", False):
        print("Wi-Fi is disabled")
        return

    import network

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)

    for _ in range(20):
        if wlan.isconnected():
            print("Wi-Fi connected:", wlan.ifconfig())
            return
        time.sleep(0.5)

    print("Wi-Fi connection timed out")


def main():
    connect_wifi()

    pin = getattr(config, "LED_PIN", 2) if config else 2
    interval = getattr(config, "LED_BLINK_INTERVAL_MS", 500) if config else 500
    led = LED(pin)

    print("ESP Phantom Node started")
    while True:
        led.toggle()
        time.sleep_ms(interval)


main()
