from flask import Flask, request
import pybullet as p
import threading
import time
import math

app = Flask(__name__)

roll, pitch, az = 0.0, 0.0, 0.0
command = None

p.connect(p.GUI)
p.setAdditionalSearchPath('/home/moksh/bullet3/data/MPL/')
p.setGravity(0, 0, 0)
bodies = p.loadMJCF('MPL.xml')
hand = bodies[0]

constraint_id = p.createConstraint(
    hand, -1, -1, -1,
    p.JOINT_FIXED,
    [0,0,0], [0,0,0], [0,0,0.1]
)

p.resetDebugVisualizerCamera(
    cameraDistance=0.15,
    cameraYaw=45,
    cameraPitch=-20,
    cameraTargetPosition=[0,0,0.1]
)

FINGERS = {
    'index':  [17,19,21],
    'middle': [24,26,28],
    'ring':   [32,34,36],
    'pinky':  [40,42,44]
}
THUMB = [9,11,13]

def set_finger(joints, angle):
    for j in joints:
        p.setJointMotorControl2(
            hand, j,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=500,
            maxVelocity=2.0
        )

@app.route('/data')
def data():
    global roll, pitch, az
    roll  = float(request.args.get('roll',  0))
    pitch = float(request.args.get('pitch', 0))
    az    = float(request.args.get('az',    0))
    return 'ok'

@app.route('/cmd')
def cmd():
    global command
    command = request.args.get('action', '')
    return 'ok'

def run_flask():
    app.run(host='0.0.0.0', port=5000, threaded=True)

threading.Thread(target=run_flask, daemon=True).start()
time.sleep(1)

s_roll  = 0.0
s_pitch = 0.0
s_az    = 0.0
alpha   = 0.15
finger_angle = 0.0

print("Server running. Open phone app, enter laptop IP, press Start Streaming.")

while True:
    if command == 'CURL':
        finger_angle = 0.8
        command = None
    elif command == 'OPEN':
        finger_angle = 0.0
        command = None
    elif command == 'FIST':
        finger_angle = 1.4
        command = None

    s_roll  = alpha * math.radians(roll)  + (1-alpha) * s_roll
    s_pitch = alpha * math.radians(pitch) + (1-alpha) * s_pitch
    s_az    = alpha * math.radians(az)    + (1-alpha) * s_az

    orn = p.getQuaternionFromEuler([s_pitch, -s_roll, s_az])
    p.changeConstraint(constraint_id,
        [0, 0, 0.1],
        jointChildFrameOrientation=orn,
        maxForce=500
    )

    for joints in FINGERS.values():
        set_finger(joints, finger_angle)
    set_finger(THUMB, finger_angle * 0.7)

    p.stepSimulation()
    time.sleep(1./60.)
