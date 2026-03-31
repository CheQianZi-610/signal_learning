
import numpy as np
import matplotlib.pyplot as plt
import pywt  # 需要安装：在PyCharm终端中运行 pip install PyWavelets
# 解决中文显示
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
fs = 1000
t = np.linspace(0, 2, fs * 2)
f = 15
signal_clean = np.sin(2 * np.pi * f * t) * np.exp(-2 * t)

# 添加噪声（同前）
noise = 0.3 * np.random.randn(len(t))
noise_50hz = 0.2 * np.sin(2 * np.pi * 50 * t)
signal_noisy = signal_clean + noise + noise_50hz

# 小波阈值去噪
# 选择小波基 'db4'，分解层数4
coeffs = pywt.wavedec(signal_noisy, 'db4', level=4)
# 对细节系数进行软阈值处理
threshold = 0.5  # 阈值可以调整
coeffs_thresh = list(coeffs)
coeffs_thresh[1:] = [pywt.threshold(c, threshold, mode='soft') for c in coeffs[1:]]
# 重构信号
signal_denoised = pywt.waverec(coeffs_thresh, 'db4')

# 为了保证长度一致，截断可能多出的点
if len(signal_denoised) > len(signal_noisy):
    signal_denoised = signal_denoised[:len(signal_noisy)]

# 画图对比
plt.figure(figsize=(12, 8))
plt.subplot(3, 1, 1)
plt.plot(t, signal_clean)
plt.title('纯净信号')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, signal_noisy)
plt.title('含噪信号')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, signal_denoised)
plt.title('小波去噪后信号')
plt.xlabel('时间 (秒)')
plt.grid(True)

plt.tight_layout()
plt.show()