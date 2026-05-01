# Parts List

Everything used to build the glove hardware. Total cost came to roughly 1500 rupees sourced from local electronics shops in Mumbai.

Arduino Nano (ATmega328P clone) x1, around 200 rupees. This is the main microcontroller that reads all the sensors and sends data to the laptop over USB serial.

Flex Sensor 2.2 inch x3, around 290 rupees each. One per finger, index, middle, and thumb. These are resistive sensors that change resistance when bent. They connect to the Arduino ADC via a voltage divider circuit using a 10k ohm resistor each.

MPU6050 IMU module x1, around 200 rupees. 6-axis accelerometer and gyroscope over I2C. Used to track wrist orientation in 3D space. Connects to Arduino Nano on pins A4 (SDA) and A5 (SCL).

10k ohm resistors x3, a few rupees each. One per flex sensor to form the voltage divider. These are what make the ADC reading change meaningfully as the sensor bends.

400-point breadboard x1, around 80 rupees. All connections are made here without soldering.

Jumper wire pack x1, around 70 rupees. A mix of male to male and female to male wires. The female to male ones connect the flex sensor pins to the breadboard. The male to male ones handle everything else.

Thin cotton glove x1, around 40 rupees. The flex sensors are taped onto the fingers of the glove with medical tape. The breadboard and Arduino sit outside the glove connected by wires.

Medical tape x1 roll, around 25 rupees. Used to mount the flex sensors along each finger.

USB cable x1, mini USB for the Arduino Nano. Already had one.

The MPU6050 was mounted separately on the breadboard near the wrist area rather than on the glove itself. It still accurately captures wrist orientation when the whole breadboard assembly is moved with the hand.
