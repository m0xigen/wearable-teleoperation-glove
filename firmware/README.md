# Firmware

The Arduino sketch reads three flex sensors and the MPU6050 IMU simultaneously and sends everything over serial to the Python control script.

## What It Sends

Every loop it outputs one line over serial at 9600 baud in this format:

```
flex1,flex2,flex3,ax,ay,az
```

The first three values are averaged ADC readings from the flex sensors on A0, A1, and A2. The last three are raw accelerometer values from the MPU6050 on the X, Y, and Z axes.

## Wiring

For each flex sensor, one end goes to 5V and the other end goes to a junction point on the breadboard. From that junction, a 10k ohm resistor goes to GND and a wire goes to the Arduino analog pin (A0 for index, A1 for middle, A2 for thumb). That junction point is where the ADC reads the voltage, which changes as the sensor bends.

For the MPU6050, VCC goes to 5V, GND to GND, SCL to A5, and SDA to A4. The XDA, XCL, AD0, and INT pins are left unconnected.

## Design Notes

The flex sensors are averaged over 5 samples to reduce ADC noise without slowing the loop down too much. Using 10 samples caused timing issues when combined with the MPU6050 read. The MPU6050 is read once per loop with no averaging since it is already a stable sensor and does not need it.

The MPU6050 testConnection() function returns false on most clone modules even when the sensor is working fine. This is a known issue with cheap MPU6050 clones. The sensor still reads correctly so the failed connection message can be ignored.

Baud rate is set to 9600 because higher rates caused occasional data corruption with the Arduino Nano clone bootloader used during development.

## Library

MPU6050 by Electronic Cats. Install it through the Arduino IDE Library Manager.
