import numpy as np
import pandas as pd
import os


def generate_sample(fs=1000, duration=2, f0=15, snr_db=10, add_50hz=True, add_spike=True):
    """
    生成一个带标签的样本
    返回: (clean_signal, noisy_signal, label)
    label: 1 表示有信号（正样本），0 表示纯噪声（负样本）
    """
    t = np.linspace(0, duration, int(fs * duration))

    # 随机决定是否生成正样本（有信号）还是负样本（纯噪声）
    is_positive = np.random.rand() > 0.3  # 70%正样本，30%负样本

    if is_positive:
        # 随机主频 5~30 Hz
        f0 = np.random.uniform(5, 30)
        # 随机衰减系数
        decay = np.random.uniform(1, 4)
        # 纯净信号：衰减正弦波（有时加二次谐波）
        clean = np.sin(2 * np.pi * f0 * t) * np.exp(-decay * t)
        # 有时加二次谐波
        if np.random.rand() > 0.7:
            clean += 0.3 * np.sin(2 * np.pi * 2 * f0 * t) * np.exp(-decay * t)
        label = 1
    else:
        clean = np.zeros_like(t)
        label = 0

    # 计算信号功率
    signal_power = np.mean(clean ** 2) if is_positive else 0
    # 生成噪声
    noise = np.random.randn(len(t))
    # 按信噪比缩放
    if is_positive and signal_power > 0:
        noise_power = signal_power / (10 ** (snr_db / 10))
        noise = noise * np.sqrt(noise_power / np.mean(noise ** 2))
    else:
        # 负样本：纯噪声，功率设为1
        noise = noise / np.sqrt(np.mean(noise ** 2)) * 0.5  # 均方根0.5

    noisy = clean + noise

    if add_50hz:
        noisy += 0.2 * np.sin(2 * np.pi * 50 * t)
    if add_spike:
        spike_idx = np.random.choice(len(t), size=int(len(t) / 500), replace=False)
        noisy[spike_idx] += np.random.randn(len(spike_idx)) * 1.5

    return clean, noisy, label


# 生成数据集
num_samples = 100
fs = 1000
duration = 2

# 创建保存文件夹
os.makedirs('dataset', exist_ok=True)

for i in range(num_samples):
    clean, noisy, label = generate_sample(fs=fs, duration=duration, snr_db=10)
    # 保存为CSV文件（两列：纯净信号，带噪信号）
    df = pd.DataFrame({'clean': clean, 'noisy': noisy})
    df.to_csv(f'dataset/sample_{i:03d}_label_{label}.csv', index=False)

    if (i + 1) % 10 == 0:
        print(f'已生成 {i + 1} 个样本')

print('数据集生成完成！')