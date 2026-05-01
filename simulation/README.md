# Gripper URDF Design

## What Is a URDF

A URDF (Unified Robot Description Format) is an XML file that describes a robot's physical structure. It defines the links (rigid body segments), the joints connecting them, the visual geometry, and the physical properties like mass and inertia. PyBullet reads this file and builds the simulation from it.

## Why a Custom URDF

I looked at several existing 3-finger gripper URDFs but none of them worked cleanly in PyBullet without requiring ROS packages, external mesh files, or significant modification. The Robotiq 3-finger gripper URDF for example depends on a whole folder of STL mesh files and ROS package paths that break outside of a ROS environment.

I decided to design one from scratch using only primitive geometry, boxes and cylinders, so it would load instantly in any PyBullet installation with zero dependencies. The tradeoff is visual simplicity, but for a teleoperation prototype the joint behavior matters far more than photorealistic rendering.

## Design Considerations

The most important design requirement was that the three fingers close inward toward the center of the palm when actuated, and that they are evenly distributed around the palm circumference. Getting this right took careful thinking about joint axis directions.

I used prompt engineering to work through the exact mathematical relationship between finger placement and joint axis orientation. The key insight is that for a finger placed at angle theta around the palm, the joint axis that makes it curl inward is the tangent to the circle at that point, which is perpendicular to the radial direction. In 2D this means the axis vector is (-sin(theta), cos(theta)) for the finger base position (r*cos(theta), r*sin(theta)).

The three fingers are placed at 0, 120, and 240 degrees, giving exactly symmetric 120 degree spacing. The joint axes are computed from these angles so each finger curls toward the palm center regardless of its position around the ring.

## Joint Limits

The joints allow a small negative angle, down to -0.4 radians, so the fingers can splay slightly open at rest. Without this, the gripper starts in a closed position which looks wrong and makes the opening motion harder to see on video. The upper limit of 1.5 radians gives a full strong closing curl.

## Two Segments Per Finger

Each finger has two revolute joints, a proximal joint at the base and a distal joint for the fingertip. Both share the same rotation axis. When driven together they produce a natural curl that looks like a real finger closing. The proximal segment is longer and darker, the distal segment is shorter and lighter colored to visually distinguish the fingertip.

## Visual Design

The palm is a dark cylinder. The finger segments use a dark grey for the structural links and a near-white for the fingertips. This color scheme is intentional and references the look of real dexterous robot hands where fingertips are often a contrasting material.

## Joint Index Reference

Joint 0 is the base of finger 1 (index). Joint 1 is the tip of finger 1. Joint 2 is the base of finger 2 (middle). Joint 3 is the tip of finger 2. Joint 4 is the base of finger 3 (thumb). Joint 5 is the tip of finger 3. In the Python script, each flex sensor drives one finger by controlling both its base and tip joints together.

## Loading in PyBullet

```python
orn = p.getQuaternionFromEuler([1.5708, 0, 0])
robot = p.loadURDF('three_finger_gripper.urdf',
    basePosition=[0, 0, 0.15],
    baseOrientation=orn,
    useFixedBase=True)
```

The 1.5708 radian rotation around X orients the gripper so fingers point upward in the simulation view.
