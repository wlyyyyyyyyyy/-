# main.py

from model import SimpleModel
from task_generator import SineWaveTaskGenerator
from maml import MAML
import torch

# --- 训练参数 ---
META_LR = 1e-3        # 外环学习率 (Meta-Update)
INNER_LR = 0.01       # 内环学习率 (Adaptation)
INNER_STEPS = 1       # 内环梯度下降步数 (MAML的典型设置)
META_BATCH_SIZE = 16  # 外环一次学习多少个任务
META_EPOCHS = 2000    # 总共训练多少个外环批次
NUM_SAMPLES = 10      # 每个任务有多少个样本 (Support Set + Query Set)

# --- 模型参数 ---
INPUT_SIZE = 1
HIDDEN_SIZE = 40
OUTPUT_SIZE = 1

# 1. 实例化基础模型 (元知识 theta)
meta_model = SimpleModel(INPUT_SIZE, HIDDEN_SIZE, OUTPUT_SIZE)

# 2. 实例化任务生成器
task_generator = SineWaveTaskGenerator()

# 3. 实例化 MAML 算法
maml = MAML(meta_model, META_LR, INNER_LR, INNER_STEPS)

# --- 训练循环 ---
print("--- MAML 训练开始 ---")
for epoch in range(META_EPOCHS):
    
    # 1. 准备一个批次的任务 (Tasks Batch)
    tasks_batch = [task_generator.get_task(NUM_SAMPLES) for _ in range(META_BATCH_SIZE)]
    
    # 2. 训练一个批次
    loss = maml.train_on_batch(tasks_batch)
    
    if (epoch + 1) % 200 == 0:
        print(f"Epoch {epoch+1}/{META_EPOCHS}, Meta Loss: {loss:.4f}")

print("--- MAML 训练结束 ---")

# --- 验证 (省略具体代码，只描述思路) ---
# 1. 实例化一个新的、从未见过的任务 T_new
# 2. 从 meta_model 克隆一个 adapted_model
# 3. 使用 T_new 的 Support Set 对 adapted_model 进行 INNER_STEPS 步微调
# 4. 使用 T_new 的 Query Set 评估微调后的 adapted_model
# 5. 观察到微调后的模型性能远好于直接使用初始 meta_model 的性能。