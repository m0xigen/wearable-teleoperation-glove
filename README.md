# Wearable Teleoperation Glove

This project is a wearable sensing system that captures human hand state in real time and uses it to drive a 3-finger robot gripper simulation. It was built as a research prototype to demonstrate the core architecture of haptic teleoperation systems.

## Demo Videos

Both demos are available in the Google Drive folder linked in the project submission. The hardware glove demo shows flex sensors and IMU working together to control the gripper. The phone demo shows wireless IMU streaming via a custom Android app built in MIT App Inventor.

## What This Is

The system has two sensing layers running simultaneously. Three flex sensors on the fingers detect bend angle continuously, and an MPU6050 IMU on the wrist tracks 3-axis orientation. An Arduino Nano reads everything and sends it over serial to a Python script that drives a PyBullet simulation at 60fps.

The pipeline goes like this: human hand moves, sensors capture the state, Arduino processes and transmits, Python maps the values to joint angles and orientation, PyBullet renders the response. That's the complete outgoing control layer of a teleoperation system. The missing piece, haptic feedback from the robot back to the human hand, is the open research question this work is designed to motivate.

## Repository Structure

The repo is organized into four folders. The firmware folder has the Arduino sketch. The simulation folder has the Python scripts and the custom URDF gripper model. The android folder has the MIT App Inventor .aia file for the phone streaming app. The hardware folder has the parts list and wiring notes.

## Hardware You Need

Arduino Nano, three 2.2 inch flex sensors, one MPU6050 IMU module, three 10k ohm resistors, a breadboard, jumper wires, a thin glove, and some tape. Total cost is around 1500 rupees. Full details are in hardware/parts_list.md.

## Software Setup

```bash
python3 -m venv glove_env
source glove_env/bin/activate
pip install pybullet numpy pyserial
```

You also need Arduino IDE with the MPU6050 library by Electronic Cats installed via the Library Manager.

## Running It

Upload firmware/flex_mpu_reader.ino to the Arduino Nano. Close the Serial Monitor. Then run:

```bash
python3 simulation/gyro_test.py
```

For the phone demo, install the Android app from android/GloveSensor.aia using MIT App Inventor, then run:

```bash
python3 simulation/glove_server.py
```

Enter your laptop IP in the app and press Start Streaming.

## Why This Matters for Teleoperation Research

This prototype demonstrates the sensing and transmission side of teleoperation. Wearable sensors capture human hand state, embedded hardware processes and transmits it with low latency, and the robot responds in real time. The architecture is directly relevant to wearable haptic device research where the same pipeline exists, just with additional actuation on the return path.

## Author

Moksh D. Jadhav
MS Electrical and Computer Engineering, Portland State University
linkedin.com/in/mokshjadhav
