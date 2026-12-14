"""SEA Foundation | Raspberry Pi Pico + BMP280 Temperature & Pressure Monitor.

I2C wiring: Pico GP4 (pin 6) -> SDA/SDI; GP5 (pin 7) -> SCL/SCK;
3V3(OUT) (pin 36) -> VCC; GND (pin 38) -> GND.
On a six-pin BMP280 module, CSB must be HIGH for I2C and SDO must be
set HIGH (0x77) or LOW (0x76). Many breakouts already pull these pins.
Use only 3.3 V; the BMP280 cannot measure humidity or deep vacuum.
"""
from machine import Pin, I2C
import struct
import time

class BMP280:
    """Small, dependency-free BMP280 I2C driver using Bosch compensation."""

    def __init__(self, i2c):
        self.i2c = i2c
        found = i2c.scan()
        print("I2C devices:", [hex(x) for x in found])
        self.address = next((x for x in (0x76, 0x77) if x in found), None)
        if self.address is None:
            raise OSError("BMP280 not found: check 3.3 V, SDA, SCL, CSB and SDO")
        chip_id = i2c.readfrom_mem(self.address, 0xD0, 1)[0]
        if chip_id != 0x58:
            raise ValueError("Expected BMP280 ID 0x58; got 0x%02X" % chip_id)
        cal = i2c.readfrom_mem(self.address, 0x88, 24)
        self.cal = struct.unpack("<HhhHhhhhhhhh", cal)
        # Temperature x1; pressure x1; normal/continuous measurement mode.
        i2c.writeto_mem(self.address, 0xF4, b"\x27")
        time.sleep_ms(100)

    def read(self):
        data = self.i2c.readfrom_mem(self.address, 0xF7, 6)
        adc_p = (data[0] << 12) | (data[1] << 4) | (data[2] >> 4)
        adc_t = (data[3] << 12) | (data[4] << 4) | (data[5] >> 4)
        t1, t2, t3, p1, p2, p3, p4, p5, p6, p7, p8, p9 = self.cal
        v1 = (adc_t / 16384.0 - t1 / 1024.0) * t2
        v2 = (adc_t / 131072.0 - t1 / 8192.0) ** 2 * t3
        fine = v1 + v2
        temp_c = fine / 5120.0
        v1 = fine / 2.0 - 64000.0
        v2 = v1 * v1 * p6 / 32768.0 + v1 * p5 * 2.0
        v2 = v2 / 4.0 + p4 * 65536.0
        v1 = (p3 * v1 * v1 / 524288.0 + p2 * v1) / 524288.0
        v1 = (1.0 + v1 / 32768.0) * p1
        if v1 == 0:
            raise ValueError("Invalid pressure calibration")
        pressure_pa = 1048576.0 - adc_p
        pressure_pa = (pressure_pa - v2 / 4096.0) * 6250.0 / v1
        v1 = p9 * pressure_pa * pressure_pa / 2147483648.0
        v2 = pressure_pa * p8 / 32768.0
        pressure_pa += (v1 + v2 + p7) / 16.0
        return temp_c, pressure_pa / 100.0  # hPa


def main():
    i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
    sensor = BMP280(i2c)
    print("BMP280 detected at", hex(sensor.address))
    print("elapsed_s,temperature_C,pressure_hPa")
    start = time.ticks_ms()
    try:
        for _ in range(60):  # 60 readings, 2 seconds apart
            temp_c, pressure_hpa = sensor.read()
            seconds = time.ticks_diff(time.ticks_ms(), start) / 1000.0
            print("{:.1f},{:.2f},{:.2f}".format(seconds, temp_c, pressure_hpa))
            time.sleep(2)
    except KeyboardInterrupt:
        print("Stopped by user.")
    print("Finished. Copy the CSV rows from the Thonny Shell to a file.")


if __name__ == "__main__":
    main()
