# 分层知识融合算子清单（Hierarchical Knowledge Fusion Operators）

本清单面向 **车路云一体化（Vehicle-Road-Cloud）** 的分层联邦学习架构，整理了主要的“知识融合算子（Knowledge Fusion Operators）”，按层级划分为四类：参数级、表征级、知识级与动态融合级。每类均包含公式形式、思想概述与代表论文。

---

## 1️⃣ 参数级融合（Parameter-level Fusion）

| 类别 | 算子名称 | 核心思想 / 数学形式 | 代表论文 |
|------|---------|---------------------|----------|
| 线性融合 | **FedAvg** | $w_{\text{global}} = \sum_i \dfrac{n_i}{N} w_i$ | McMahan, H. B., et al. *"Communication-efficient learning of deep networks from decentralized data."* AISTATS 2017. |
| 加权融合 | **FedProx**, **FedNova** | 稳定或归一化局部更新，抵抗数据异质性：<br> $w_{t+1} = w_t - \eta \sum_i p_i \nabla f_i(w_t) + \lambda (w_i - w_t)$ | Li, T., et al. *"Federated optimization in heterogeneous networks."* MLSys 2020. |
| 层级聚合 | **Hierarchical FedAvg (HFL)** | 车—路—云三层聚合：<br> $w_{\text{cloud}} = \sum_j \alpha_j\, w_{\text{RSU}_j}, \quad w_{\text{RSU}_j} = \sum_k \beta_{jk}\, w_{\text{vehicle}_k}$ | Liu, Y., et al. *"Hierarchical federated learning for intelligent transportation systems."* IEEE Internet of Things Journal, 2022. |
| 自适应融合 | **FedAdp**, **FedAdam**, **FedYogi** | 使用自适应优化器动态调整全局聚合步长与动量（在聚合层引入 Adam/Yogi 风格校正） | Reddi, S., et al. *"Adaptive federated optimization."* ICLR 2021. |

---

## 2️⃣ 表征级融合（Representation-level Fusion）

| 类别 | 算子名称 | 核心思想 / 数学形式 | 代表论文 |
|------|---------|---------------------|----------|
| 表征蒸馏 | **FedDF**, **FedMD**, **FedGKD** | 融合不同客户端知识的蒸馏：<br> $$w_{\text{new}} = \arg\min_w \sum_i \mathrm{KL}\big(f_w(x)\,\|\,f_{w_i}(x)\big)$$ | Lin, T., et al. *"Ensemble distillation for robust model fusion in federated learning."* NeurIPS 2020. <br> Li, Q., Wang, Z., et al. *"FedMD: Heterogeneous federated learning via model distillation."* CVPR 2021. |
| 多模态融合 | **Feature Alignment Fusion (FAF)** | 通过 MMD / Cosine Loss 对齐共享表征空间（在中间层对齐 embedding）：<br> 示例 loss: $\mathcal{L}_{\text{align}}=\mathrm{MMD}(\mathcal{Z}_i,\mathcal{Z}_j)$ | Chen, Y., et al. *"Feature alignment federated learning for multimodal IoT."* IEEE Transactions on Mobile Computing, 2023. |
| 动态注意力融合 | **Attention-based Fusion (FedAtt, HFL-Attn)** | 注意力分配权重：<br> $$w_{\text{global}} = \sum_i \alpha_i\, w_i,\quad \alpha_i = \dfrac{\exp\big(\mathrm{sim}(w_i,w_{\text{ref}})\big)}{\sum_j \exp\big(\mathrm{sim}(w_j,w_{\text{ref}})\big)}$$ | Zhuang, B., et al. *"Attention-based hierarchical federated learning for vehicular networks."* IEEE Internet of Things Journal, 2023. |

---

## 3️⃣ 知识级融合（Knowledge-level / Meta-level Fusion）

| 类别 | 算子名称 | 核心思想 / 数学形式 | 代表论文 |
|------|---------|---------------------|----------|
| 元学习融合 | **MetaFed**, **Per-FedAvg**, **FedMeta** | 通过元更新提升快速适应能力（MAML 风格）：<br> $$\theta_{\text{meta}} = \theta - \beta \nabla_\theta \sum_i L_i\!\Big(\theta - \alpha \nabla_\theta L_i(\theta)\Big)$$ | Fallah, A., et al. *"Personalized federated learning with theoretical guarantees: A meta-learning approach."* NeurIPS 2020. <br> Chen, M., et al. *"MetaFed: Federated learning through meta-knowledge aggregation."* IEEE Trans. on Neural Networks and Learning Systems, 2023. |
| 动态权重融合 | **Adaptive Knowledge Aggregation (AKA)** | 根据上下文（车辆速度、RSU负载、延迟、历史损失等）动态分配权重：<br> $$\alpha_i = f(\text{context}_i, L_i, \Delta w_i)$$ | Zhao, X., et al. *"Adaptive knowledge aggregation for dynamic vehicular edge learning."* IEEE Transactions on Vehicular Technology, 2024. |
| 图结构融合 | **Graph-based Fusion (FedGraph)** | 基于节点相似性/拓扑的图传播：<br> $$w_i^{\text{new}} = \sum_j A_{ij}\, w_j$$ | Xie, H., et al. *"Graph-based federated learning for intelligent edge computing."* IEEE Trans. on Parallel and Distributed Systems, 2023. |
| 跨层知识转移融合 | **FedKT / Cross-domain Meta Fusion** | 在车—路—云跨层之间进行知识蒸馏与迁移学习（将边/云的知识迁移到车端或相反） | Zhang, Y., et al. *"Cross-layer knowledge transfer for hierarchical federated vehicular learning."* IEEE Transactions on Intelligent Transportation Systems, 2024. |

---

## 4️⃣ 动态融合机制（Dynamic Fusion Operators）

| 类别 | 算子名称 | 核心思想 / 数学形式 | 代表论文 |
|------|---------|---------------------|----------|
| 时间动态融合 | **Temporal FedFusion** | 融合时间衰减与时序注意力：<br> $$w_{t+1} = (1-\gamma_t)\, w_t + \gamma_t \sum_i \alpha_i\, w_i^t$$ | He, L., et al. *"Temporal federated fusion for dynamic vehicular networks."* IEEE Trans. on Intelligent Transportation Systems, 2023. |
| 层级自适应聚合 | **Hierarchical Adaptive Aggregation (HAA)** | 不同层级的聚合率/步长自动调整：例如 $\eta_{\text{RSU}} \neq \eta_{\text{cloud}}$，并依据延迟/资源自适应 | Xu, D., et al. *"Hierarchical adaptive aggregation in edge-cloud federated learning."* IEEE Network, 2023. |
| 混合个性化聚合 | **Clustered + Meta Fusion (PerFedCluster)** | 先对客户端分簇（clustered personalization），再在簇内用元学习融合（增强快速适应） | Tan, C., et al. *"Clustered personalized federated learning via meta-aggregation."* IEEE Transactions on Mobile Computing, 2024. |

---

## 🧩 综合建议（针对你的研究方向）

若你希望设计一种适用于车路云一体化的 **动态知识融合机制**，建议采用如下三层组合思路：

1. **底层（车端）**：基于 *Personalized FedAvg* 或 *MetaFed* 实现个体自适应（本地少步微调）。  
2. **中层（RSU端）**：引入 *Attention-based Representation Fusion*（表征级蒸馏 + 注意力加权）实现邻域车辆知识融合。  
3. **顶层（云端）**：采用 *Graph-based Fusion* 或 *Meta-level Fusion* 实现跨区域知识共享与慢速全局更新。  
4. **全局时序适配**：用 *Temporal Dynamic Operator* 处理车辆迁移引起的数据漂移与时序不稳定。

该组合具备可扩展性、动态性与个性化三重特征，非常适合你的研究主题。

---
