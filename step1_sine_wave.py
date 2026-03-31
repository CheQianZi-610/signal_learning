import numpy as np
import matplotlib.pyplot as plt

# 生成时间轴：0到2秒，采样率1000Hz
fs = 1000
t = np.linspace(0, 2, fs * 2)

# 生成一个10Hz的正弦波
f = 10
signal = np.sin(2 * np.pi * f * t)

# 画图
plt.figure(figsize=(10, 4))
plt.plot(t, signal)
plt.title('10Hz正弦波')
plt.xlabel('时间 (秒)')
plt.ylabel('幅值')
plt.grid(True)
plt.show()