import numpy as np
import matplotlib.pyplot as plt

# ========== 新增这2行，解决中文显示问题 ==========
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 用Windows自带的微软雅黑显示中文
plt.rcParams['axes.unicode_minus'] = False  # 解决负号「-」显示成方块的问题
# ==================================================

# 生成时间轴
fs = 1000
t = np.linspace(0, 2, fs * 2)

# 生成纯净衰减正弦波
signal_clean = np.sin(2 * np.pi * 10 * t) * np.exp(-t * 0.8)

# 添加高斯白噪声（标准差0.3）
noise = 0.3 * np.random.randn(len(t))
# 添加50Hz工频干扰
noise_50hz = 0.2 * np.sin(2 * np.pi * 50 * t)

# 合成带噪信号
signal_noisy = signal_clean + noise + noise_50hz

# 画图对比
plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(t, signal_clean)
plt.title('纯净信号（衰减正弦波）')
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(t, signal_noisy)
plt.title('含噪信号（高斯噪声 + 50Hz干扰）')
plt.xlabel('时间 (秒)')
plt.grid(True)

plt.tight_layout()
plt.show()