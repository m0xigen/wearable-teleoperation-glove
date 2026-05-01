import serial
import pybullet as p
import time
import math
from collections import deque

ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)
print("Connected")

p.connect(p.GUI)
p.setGravity(0, 0, 0)

orn_start = p.getQuaternionFromEuler([1.5708, 0, 0])
robot = p.loadURDF('/home/moksh/three_finger_gripper.urdf',
    basePosition=[0,0,0.15],
    baseOrientation=orn_start,
    useFixedBase=True)

p.resetDebugVisualizerCamera(
    cameraDistance=0.25,
    cameraYaw=45,
    cameraPitch=-20,
    cameraTargetPosition=[0,0,0.15])

AX_OFFSET = 80
AY_OFFSET = 2720
AZ_OFFSET = 17520

ADC_OPEN   = 63
ADC_CLOSED = 10

FINGER1 = [0, 1]
FINGER2 = [2, 3]
FINGER3 = [4, 5]

def set_finger(joints, angle):
    for j in joints:
        p.setJointMotorControl2(
            robot, j,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=10,
            maxVelocity=8.0)

def map_value(val, in_min, in_max, out_min, out_max):
    val = max(min(in_min, in_max), min(max(in_min, in_max), val))
    return (val - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

WINDOW = 15
ax_buf = deque([0.0]*WINDOW, maxlen=WINDOW)
ay_buf = deque([0.0]*WINDOW, maxlen=WINDOW)
az_buf = deque([0.0]*WINDOW, maxlen=WINDOW)

smoothed    = [float(ADC_OPEN)] * 3
current     = [-0.3, -0.3, -0.3]
alpha_adc   = 0.3
alpha_angle = 0.2
scale       = 16384.0

print("Ready — tilt for rotation, bend sensors for fingers")

while True:
    try:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        vals = line.split(',')
        if len(vals) == 6:
            for i in range(3):
                if vals[i].strip().lstrip('-').isdigit():
                    raw = int(vals[i].strip())
                    smoothed[i] += alpha_adc * (raw - smoothed[i])
                    target = map_value(smoothed[i], ADC_OPEN, ADC_CLOSED, -0.3, 1.4)
                    current[i] += alpha_angle * (target - current[i])

            ax_buf.append(int(vals[3]) - AX_OFFSET)
            ay_buf.append(int(vals[4]) - AY_OFFSET)
            az_buf.append(int(vals[5]) - AZ_OFFSET)

            ax = sum(ax_buf) / WINDOW
            ay = sum(ay_buf) / WINDOW
            az = sum(az_buf) / WINDOW

            nx =  ay / scale
            ny = -ax / scale
            nz = (az + scale) / scale

            pitch = -math.atan2(nx, nz)
            roll  =  math.atan2(ny, nz)

            base_orn = p.getQuaternionFromEuler([
                1.5708 + pitch,
                roll,
                0
            ])
            p.resetBasePositionAndOrientation(
                robot,
                [0, 0, 0.15],
                base_orn
            )

    except Exception as e:
        pass

    set_finger(FINGER1, current[0])
    set_finger(FINGER2, current[1])
    set_finger(FINGER3, current[2])

    p.stepSimulation()
    time.sleep(1./60.)
