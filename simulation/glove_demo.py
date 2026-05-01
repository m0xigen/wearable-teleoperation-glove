import pybullet as p
import time

p.connect(p.GUI)
p.setAdditionalSearchPath('/home/moksh/bullet3/data/MPL/')
p.setGravity(0, 0, 0)
bodies = p.loadMJCF('MPL.xml')
hand = bodies[0]

p.createConstraint(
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

curl_slider   = p.addUserDebugParameter("Finger Curl",   0, 1.4, 0)
thumb_slider  = p.addUserDebugParameter("Thumb",         0, 1.2, 0)
spread_slider = p.addUserDebugParameter("Finger Spread", 0, 0.4, 0)

FINGERS = {
    'index':  [17,19,21],
    'middle': [24,26,28],
    'ring':   [32,34,36],
    'pinky':  [40,42,44],
}
THUMB = [9,11,13]

def set_finger(joints, angle):
    for j in joints:
        p.setJointMotorControl2(hand, j,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=500, maxVelocity=2.0)

while True:
    curl   = p.readUserDebugParameter(curl_slider)
    thumb  = p.readUserDebugParameter(thumb_slider)
    spread = p.readUserDebugParameter(spread_slider)

    for joints in FINGERS.values():
        set_finger(joints, curl)
    set_finger(THUMB, thumb)

    p.setJointMotorControl2(hand, 15, p.POSITION_CONTROL,
        targetPosition=spread, force=200)
    p.setJointMotorControl2(hand, 38, p.POSITION_CONTROL,
        targetPosition=-spread, force=200)

    p.stepSimulation()
    time.sleep(1./60.)
