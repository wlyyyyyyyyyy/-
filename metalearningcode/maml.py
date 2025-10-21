# maml.py

import torch
import torch.nn as nn
from torch import autograd
from model import get_cloned_model

class MAML:
    def __init__(self, model, meta_lr=1e-3, inner_lr=1e-1, inner_steps=1):
        """
        初始化 MAML 算法
        :param model: 基础模型（元知识的起点 theta）
        :param meta_lr: 外环学习率 (用于更新 theta)
        :param inner_lr: 内环学习率 (用于更新 phi)
        :param inner_steps: 内环梯度下降步数
        """
        self.model = model
        self.meta_lr = meta_lr
        self.inner_lr = inner_lr
        self.inner_steps = inner_steps
        self.loss_fn = nn.MSELoss() # 回归任务使用均方误差

        # 优化器只针对 self.model 的参数（即 theta）
        self.meta_optimizer = torch.optim.Adam(self.model.parameters(), lr=self.meta_lr)

    def train_on_batch(self, tasks_batch):
        """
        处理一个批次的任务（外环）
        :param tasks_batch: 一批任务（通常 16-32 个）
        """
        self.meta_optimizer.zero_grad()
        
        # 用于累加所有任务在外环的损失（Query Set Loss）
        meta_batch_loss = 0.0

        for task in tasks_batch:
            # 1. 克隆模型参数 (Inner Loop Start)
            # 克隆模型作为内环的起点，phi_i = theta
            adapted_model = get_cloned_model(self.model)

            # 2. 内环：快速适应 (Adaptation)
            # 使用 Support Set (X_S, Y_S) 进行 K 步梯度下降
            # 注意：这里需要手动管理梯度，因为外环需要求二阶导（MAML的精髓）
            
            for _ in range(self.inner_steps):
                pred_S = adapted_model(task['X_S'])
                loss_S = self.loss_fn(pred_S, task['Y_S'])
                
                # 核心步骤：手动计算梯度，并更新 adapted_model 的参数
                # 这里使用 torch.autograd.grad 来获取梯度，并手动进行梯度下降
                grads = autograd.grad(loss_S, adapted_model.parameters(), create_graph=True)
                
                # 手动更新 adapted_model 的参数 (phi_i)
                for param, grad in zip(adapted_model.parameters(), grads):
                    param.data.sub_(self.inner_lr * grad.data)


            # 3. 外环：元更新 (Meta-Update)
            # 使用 Query Set (X_Q, Y_Q) 评估适应后的模型性能
            pred_Q = adapted_model(task['X_Q'])
            loss_Q = self.loss_fn(pred_Q, task['Y_Q'])
            
            # 累加损失，这个损失将用于更新 meta_optimizer (更新 theta)
            meta_batch_loss += loss_Q

        # 4. 外环优化器步骤
        meta_batch_loss /= len(tasks_batch)
        
        # 反向传播和优化（通过二阶导更新 theta）
        # MAML的关键，损失是基于适应后的phi计算的，phi又依赖于theta
        # 这一步会自动计算出phi对theta的二阶导数。
        meta_batch_loss.backward()
        self.meta_optimizer.step()
        
        return meta_batch_loss.item()
    
    # ... 省略 evaluate 和 test 方法 ...