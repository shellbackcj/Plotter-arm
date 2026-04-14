import numpy as np
import matplotlib.pyplot as plt
import time

# link lengths
l1 = 2
l2 = 1.5

# setup plot
plt.ion()
fig, ax = plt.subplots()

# store end effector path
path_x = []
path_y = []

print("Starting in 10 seconds...")
time.sleep(10)

for t in np.linspace(0, 2*np.pi, 200):

    # desired circle path
    x_target = 2 + 0.5 * np.cos(t)
    y_target = 0.5 * np.sin(t)

    # inverse kinematics
    D = (x_target**2 + y_target**2 - l1**2 - l2**2) / (2*l1*l2)
    theta2 = np.arccos(D)
    theta1 = np.arctan2(y_target, x_target) - np.arctan2(l2*np.sin(theta2), l1 + l2*np.cos(theta2))

    # forward kinematics
    x1 = l1 * np.cos(theta1)
    y1 = l1 * np.sin(theta1)

    x2 = x1 + l2 * np.cos(theta1 + theta2)
    y2 = y1 + l2 * np.sin(theta1 + theta2)

    # save path
    path_x.append(x2)
    path_y.append(y2)

    # plot
    ax.clear()
    ax.plot([0, x1, x2], [0, y1, y2], marker='o')
    ax.plot(x_target, y_target, 'bo')
    ax.plot(path_x,path_y, 'g--')

    ax.set_xlim(-4,4)
    ax.set_ylim(-4,4)
    ax.set_aspect('equal')
    ax.grid()
    ax.set_title("Inverse Kinematics: End Effector Following Circular Path")
    ax.set_xlabel("X Position")
    ax.set_ylabel("Y Position")

    if abs(t - np.pi) < 0.02:
        plt.savefig("robot_arm_diagram.png", dpi=300, bbox_inches="tight")

    plt.pause(0.02)


plt.ioff()

