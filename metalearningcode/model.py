# model.py

import torch
import torch.nn as nn

class SimpleModel(nn.Module):
    """
    一个简单的多层感知机（MLP），作为 MAML 的基础模型。
    这是一个“模型不可知”的例子，任何可微的模型都可替换。
    """
    def __init__(self, input_size, hidden_size, output_size):
        super(SimpleModel, self).__init__()
        self.net = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, output_size)
        )

    def forward(self, x):
        return self.net(x)

# 辅助函数：深度拷贝模型参数（用于内环更新）
def get_cloned_model(model):
    """返回一个与原模型结构相同，且参数完全复制的新模型。"""
    cloned_model = SimpleModel(
        model.net[0].in_features,
        model.net[0].out_features,
        model.net[-1].out_features
    )
    cloned_model.load_state_dict(model.state_dict())
    return cloned_model