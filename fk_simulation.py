import numpy as np
import matplotlib.pyplot as plt
import time

# link lenghts
l1 = 2
l2 = 1.5

# setup plot
plt.ion()
fig, ax = plt.subplots()

for angle in np.linspace(0, 2*np.pi, 100):

    theta1 = angle
    theta2 = angle

    # joint positions
    x1 = l1 * np.cos(theta1)
    y1 = l1 * np.sin(theta1)

    x2 = x1 + l2 * np.cos(theta1 + theta2)
    y2 = y1 + l2 * np.sin(theta1 + theta2)

    ax.clear()
    ax.plot([0, x1, x2], [0, y1, y2], marker='o')

    ax.set_xlim(-4,4)
    ax.set_ylim(-4,4)
    ax.set_aspect('equal')
    ax.grid()

    plt.pause(0.05)

plt.ioff()
plt.show()

