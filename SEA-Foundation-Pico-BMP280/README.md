# SEA Foundation | Build Your Own Scientific Monitoring Station

**Christmas 2026 engineering gift kit — Grades 9–12**

Turn your **Raspberry Pi Pico (RP2040)** and **BMP280** sensor into a real temperature and atmospheric-pressure monitor using **MicroPython**.

## Download the files

- **[Download the ready-to-run sensor program (main.py)](main.py)** — click **Raw** or **Download raw file** to save it.
- **[Download the wiring-check program (i2c_scan.py)](i2c_scan.py)** — use this first.
- This README is the **student instruction manual**. On a phone, you can read it directly, or use your browser's Print / Save as PDF option.

**These files are MicroPython programs for the Pico — they are not intended to run in ordinary desktop Python.**

## 1. Check your kit

- Raspberry Pi Pico RP2040 or Pico H (headers soldered)
- **BMP280** breakout (check that it really says BMP280, not BME280; headers soldered)
- Breadboard and 4–6 male-to-male jumper wires
- **Micro-USB DATA** cable; computer with Windows, Mac, or Linux

The BMP280 measures **temperature and absolute atmospheric pressure**; it does **not** measure humidity or low vacuum.

## 2. Wire the sensor — unplug USB first

| Raspberry Pi Pico | BMP280 module |
| --- | --- |
| **3V3 OUT** — physical pin **36** | VCC / 3V3 |
| **GND** — physical pin **38** | GND |
| **GP4** — physical pin **6** | SDA / SDI |
| **GP5** — physical pin **7** | SCL / SCK |

**Only use 3.3 V.** Do not connect the BMP280 directly to 5 V unless you have verified a specific module has its own regulator and level shifting.

**If your BMP280 breakout has 6 pins:** I²C requires **CSB HIGH** and **SDO set HIGH or LOW**, selecting address 0x77 or 0x76. Some breakouts already have pull-up/pull-down resistors. Check *your actual module's pinout* before adding wires. Never leave mode/address pins floating if the board lacks onboard resistors.

## 3. Install MicroPython and Thonny

1. Install **[Thonny](https://thonny.org/)** on your computer.
2. Connect Pico with a **data-capable** Micro-USB cable.
3. In Thonny choose **Run > Configure interpreter**, then **MicroPython (Raspberry Pi Pico)**. Select the detected port.
4. If MicroPython is not installed: unplug the Pico. Hold **BOOTSEL** while reconnecting USB, release once the **RPI-RP2** drive appears, and use Thonny's **Install or update MicroPython**. Choose firmware for the **original Pico / RP2040** if that's the board you own.
5. A MicroPython prompt `>>>` should appear in Thonny's Shell.

## 4. Check the wiring

1. Open [i2c_scan.py](i2c_scan.py) in Thonny; use **Raw** to download if needed.
2. Press **F5** or the green **Run** button.
3. Expected output is a device at **0x76 or 0x77**, with **chip ID 0x58**.
4. No devices found? Disconnect power and recheck power, ground, SDA, SCL, header soldering, CSB and SDO. A chip ID **0x60** indicates a BME280 instead, which requires different code.

## 5. Measure temperature and pressure

1. Open [main.py](main.py) in Thonny.
2. Click **Run** (F5).
3. The program prints 60 measurements at roughly 2-second intervals (approximately 2 minutes), e.g.:

```csv
elapsed_s,temperature_C,pressure_hPa
0.0,24.50,1005.80
2.0,24.51,1005.80
4.0,24.52,1005.79
```

4. Copy the CSV-style rows from the Shell into a spreadsheet. These are example numbers, not guaranteed readings.

The temperature is the **sensor chip's temperature** and may differ somewhat from actual room-air temperature due to self-heating.

## 6. Your three scientific missions

### Mission A — Temperature versus location

**Question:** Does air temperature differ near a window, in room shade, and outdoors in shade?

Allow the sensor to stabilize for 2–3 minutes at each location, record five measurements, then calculate average temperature.

### Mission B — Pressure versus elevation

**Question:** Does atmospheric pressure decrease as you climb to a higher floor?

Measure on a lower and higher floor, five readings at each location. Calculate the mean difference (high minus low). The change over one floor may be close to sensor noise.

### Mission C — Pressure over time

**Question:** Does pressure stay constant over ten minutes?

Leave the sensor in one location. Run the measurement program five times; graph pressure versus elapsed time.

**For every experiment:** State a hypothesis, identify the changed variable, hold other conditions constant, collect data, graph it, and write a conclusion.

## 7. Troubleshooting

| Symptom | Action |
| --- | --- |
| Pico not detected | Try another data-capable Micro-USB cable and the MicroPython interpreter. |
| I²C scan displays `[]` | Power off and recheck all four connections, CSB/SDO configuration, and soldered headers. |
| Device ID is `0x60` | This is probably a **BME280**, not a BMP280. Use a BME280-specific driver. |
| Strange readings | Check sensor type, power, contacts, and module configuration. |
| Temperature is higher than room temperature | Let electronics cool and avoid handling the sensor during measurement. |
| Pressure differs from a weather app | Weather apps often show pressure **corrected to sea level**; this sensor gives **local absolute** pressure. |

## 8. Safety and next steps

- Always disconnect USB power before changing wires.
- Use only 3.3 V on Pico GPIO and the BMP280 sensor itself.
- Do not place the electronics in water, flames, or a vacuum chamber. The BMP280 pressure range is approximately **300–1100 hPa**.
- The MicroPython code is provided as a working starting point. Once it works, **modify the measurement interval**, compute averages, or build a small real-time graph.

**SEA Foundation — Keep Exploring. Keep Experimenting. Keep Building.**

*References:* [Raspberry Pi Pico Getting Started](https://projects.raspberrypi.org/en/projects/getting-started-with-the-pico) · [Thonny](https://thonny.org/) · [Bosch BMP280 datasheet](https://www.bosch-sensortec.com/products/environmental-sensors/pressure-sensors/bmp280/)
