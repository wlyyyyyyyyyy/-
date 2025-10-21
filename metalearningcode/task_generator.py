# task_generator.py

import torch
import numpy as np

class SineWaveTaskGenerator:
    """
    生成一系列回归任务，每个任务对应一条参数不同的正弦曲线。
    任务的参数包括：振幅 A 和 相位 B。
    """
    def __init__(self, amp_range=(0.1, 5.0), phase_range=(0.0, np.pi), x_range=(-5.0, 5.0)):
        self.amp_range = amp_range
        self.phase_range = phase_range
        self.x_range = x_range

    def get_task(self, num_samples=10, is_meta_test=False):
        """生成一个新任务（一条随机的正弦曲线）。"""
        
        # 1. 随机生成任务参数 A（振幅）和 B（相位）
        A = np.random.uniform(*self.amp_range)
        B = np.random.uniform(*self.phase_range)

        # 2. 生成输入 X 和输出 Y
        X = np.random.uniform(*self.x_range, size=(num_samples, 1))
        # Y = A * sin(X + B)
        Y = A * np.sin(X + B)
        
        # 3. 分割为 Support Set (S) 和 Query Set (Q)
        # S 用于内环的快速适应，Q 用于外环的元更新
        split_idx = num_samples // 2
        
        X_S = torch.tensor(X[:split_idx], dtype=torch.float32)
        Y_S = torch.tensor(Y[:split_idx], dtype=torch.float32)
        
        X_Q = torch.tensor(X[split_idx:], dtype=torch.float32)
        Y_Q = torch.tensor(Y[split_idx:], dtype=torch.float32)
        
        # 返回一个字典作为单个任务
        return {'X_S': X_S, 'Y_S': Y_S, 'X_Q': X_Q, 'Y_Q': Y_Q, 'A': A, 'B': B}