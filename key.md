# 区块链支持的分层联邦学习动态知识融合机制：一种松耦合的链上-链下协同设计

## 一、研究背景与动机

在车路云一体化（Vehicle-Road-Cloud）系统中，数据与算力呈现出**高度分布式、异构与动态性**的特征：
- 车辆节点数据分布异质，频繁移动导致通信时延与参与不稳定；
- 路侧单元（RSU）和云端算力差异巨大，难以统一建模；
- 联邦学习（Federated Learning, FL）虽能实现分布式协作训练，但在**数据真实性、节点可信度、模型贡献度**等方面仍存在挑战。

为此，本研究旨在设计一种**基于区块链的松耦合分层联邦学习架构**，在保证链上数据可信与可验证的前提下，实现链下高效、智能的动态知识融合与调度机制。

---

## 二、总体思路

系统采用**链上可信管理 + 链下多层协同训练**的松耦合架构：

### **1. 链上部分（On-Chain Layer）**
- **功能定位**：提供数据与模型更新的真实性验证、贡献度评估与激励结算；
- **核心机制**：
  - 利用区块链记录每次上传的模型更新哈希；
  - 通过智能合约自动计算节点贡献度（如基于改进的 Shapley Value 或个性化损失下降），或者为了保证轻量化，只在链上保存贡献度凭证，将贡献度计算放到链下；
  - 对表现优异的节点进行链上奖励与信誉积分更新；
  - 仅存储摘要信息与关键指标，保证轻量性。

### **2. 链下部分（Off-Chain Layer）**
- **功能定位**：执行多层（车辆-路侧-云端）的个性化联邦学习与动态调度；
- **核心机制**：
  - **多层结构**：车辆端（数据采集与本地训练）、RSU层（区域聚合与知识过滤）、云端（全局知识融合与任务迁移）；
  - **智能上传机制**：仅将“模型更新量大、代表性强”的节点上传至上层，降低通信与计算开销；
  - **参与者选择机制**：基于车辆历史贡献度、可用性、延迟、带宽等多指标，多目标优化智能选取参与者；
  - **个性化与自适应**：在聚合时引入个性化算子，支持不同节点目标任务的快速适应。

---

## 三、系统架构示意（概念）

车辆层（Edge）
├── 本地数据采集与训练
├── 模型更新上报至RSU（带哈希摘要）
↓
路侧层（RSU）
├── 局部聚合与知识筛选
├── 智能判断是否上传上层
↓
云层（Cloud）
├── 全局聚合与动态知识融合
├── 个性化模型下发
↓
区块链层（Chain）
├── 存储模型更新哈希与贡献度记录
├── 执行智能合约完成验证与奖励


---

## 四、关键创新点

1. **松耦合架构设计**  
   将区块链与分层联邦学习解耦：链上仅做验证与记录，链下负责高效学习与动态优化，兼顾可信性与效率。

2. **分层动态上传与调度机制**  
   通过模型更新幅度、训练损失变化、通信延迟等多指标，智能决定上传层级与参与节点，实现计算与网络资源的最优分配。

3. **个性化贡献度评估算子**  
   结合个性化损失下降率、全局性能改进、任务相似度构建综合贡献度函数，用于链上激励与调度反馈。

4. **区块链可信激励与审计机制**  
   基于智能合约执行贡献度结算，确保激励透明可追溯；同时利用哈希验证防止伪造上传。

5. **知识融合与迁移**  
   在云端引入元学习（Meta-Learning）思想，使系统能快速适应新的RSU或区域环境。

---

## 五、与现有工作的对比分析

| 研究方向 | 代表论文 | 特点 | 局限性 | 本研究改进点 |
|-----------|-----------|-------|-----------|----------------|
| **HBDFL: Hierarchical Blockchain-enabled Distributed Federated Learning** (Wang et al., *DCN*, 2025) | 分层架构 + 奖励机制 + PoETA 共识 | 缺乏链下个性化调度与学习效率优化 | 引入链下智能调度与动态上传机制 |
| **Participant Selection for Efficient & Trusted FL in Blockchain-assisted HFL** (*Future Internet*, 2025) | 区块链 + 强化学习调度 | 关注选取策略，但无个性化评估 | 提出基于个性化损失下降的贡献度算子 |
| **Transparent Contribution Evaluation for Secure FL on Blockchain** (Ma et al., *arXiv*, 2021) | 哈希记录 + 透明评估 | 评估静态、无法适应动态场景 | 结合动态贡献与层级更新策略 |
| **Blockchain-Driven Incentive Mechanism for IoV** (*Symmetry*, 2025) | 声誉机制 + 激励模型 | 缺乏异构性处理与分层架构 | 分层个性化激励与异构任务自适应 |

---

## 六、后续研究方向

1. **贡献度函数设计**：探索融合个性化损失、模型相似度、任务难度等多因素的综合指标；
2. **多目标调度优化**：利用强化学习（RL）或多目标进化算法（MOEA）平衡通信效率与模型性能；
3. **动态激励机制**：设计与车辆行为模式相关的长期激励与信誉积分演化机制；
4. **跨层知识迁移实验**：验证系统在不同RSU区域间的快速适应与协同能力；
5. **系统实现与安全验证**：构建基于FISCO BCOS / Hyperledger Fabric 的原型系统，评估可行性。

---

## 七、参考论文建议阅读

1. Wang H. et al., *A Hierarchical Blockchain-enabled Distributed Federated Learning System with Model Contribution Based Rewarding*, **DCN**, 2025.  
2. Xu H., Liu L., *Blockchain-based Contribution Evaluation Scheme for FL*, **Application Research of Computers**, 2023.  
3. Ma C. et al., *Transparent Contribution Evaluation for Secure FL on Blockchain*, **arXiv:2101.10572**, 2021.  
4. Li S. et al., *PoFEL: Energy-efficient Consensus for Blockchain-based HFL*, **arXiv**, 2023.  
5. Future Internet, *Participant Selection for Efficient and Trusted FL in Blockchain-assisted HFL*, 2025.  
6. Wu & Seneviratne, *Blockchain-based Framework for Scalable and Incentivized FL*, **arXiv**, 2025.  
7. Kang J. et al., *Incentive Mechanism for Reliable FL*, **IEEE JSAC**, 2020.  

---

**总结**  
本研究的核心思想是通过**链上可信评估 + 链下动态融合**的松耦合机制，实现车路云场景下的高效、可信、个性化联邦智