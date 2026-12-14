"""SEA Foundation | Detect I2C modules on GP4/GP5."""
from machine import Pin, I2C

bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
addresses = bus.scan()
print("Detected I2C devices:", [hex(x) for x in addresses])
for address in addresses:
    if address in (0x76, 0x77):
        chip_id = bus.readfrom_mem(address, 0xD0, 1)[0]
        print("Sensor at 0x%02X; chip ID 0x%02X" % (address, chip_id))
        if chip_id == 0x58:
            print("Confirmed BMP280: temperature + pressure")
        elif chip_id == 0x60:
            print("This appears to be a BME280; use a BME280 driver instead")
        else:
            print("Unknown chip or unexpected ID")
if not addresses:
    print("No I2C devices found; check power, pin labels, headers and wiring")
