import numpy as np
import matplotlib.pyplot as plt

# link lenghts
l1 = 2
l2 = 1.5

# joint angles (radians)
theta1 = np.pi / 2
theta2 = -np.pi / 2

# joint positions
x1 = l1 * np.cos(theta1)
y1 = l1 * np.sin(theta1)

x2 = x1 + l2 * np.cos(theta1 + theta2)
y2 = y1 + l2 * np.sin(theta1 + theta2)

# plot robot arm
plt.plot([0, x1, x2], [0, y1, y2], marker='o')
plt.xlim(-4,4)
plt.ylim(-4,4)
plt.gca().set_aspect('equal')

plt.title("2-Link Robot Arm")
plt.grid()
plt.show()
