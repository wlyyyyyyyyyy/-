
# 联邦学习中的激励 / 贡献度评估方法（含公式与伪码）

> 目标：给出常见方法的数学形式、近似实现与在分层（车-RSU-云）场景下的工程建议。

---

## 一、常见贡献度/激励方法（带公式）

### 1) Leave-One-Out（LOO，移除法）
**定义（客户端级）**：令 $V(S)$ 为使用客户端集合 $S$ 训练后在验证集上的效用（例如 accuracy 或负 loss）。客户端 $i$ 的 LOO 贡献为：
$$
C_i^{\text{LOO}} \;=\; V(N) - V(N\setminus\{i\})
$$
其中 $N$ 为全部客户端集合。

**复杂度**：需要执行 $O(N)$ 次全局评估（每次移除一个客户端），每次评估代价与一次聚合成本相当。

**工程建议**：
- 直接且直观，但在大规模或分层联邦学习（大量车辆）中成本高。
- 可在 **RSU 层**对本区域内客户端做 LOO 近似（区域内节点数小），云端只对 RSU 做 LOO。

---

### 2) Shapley 值（公理化贡献分配）
**定义（经典）**：对 $n$ 个参与者，
$$
\phi_i \;=\; \sum_{S\subseteq N\setminus\{i\}} \frac{|S|!(n-|S|-1)!}{n!} \big( V(S\cup\{i\}) - V(S) \big).
$$

**Monte-Carlo 近似（排列采样）**：
对随机排列 $\pi$，令 $P_i(\pi)$ 为在排列中出现在 $i$ 之前的集合，
$$
\hat\phi_i \;=\; \frac{1}{m}\sum_{t=1}^m \big( V(P_i(\pi_t)\cup\{i\}) - V(P_i(\pi_t)) \big).
$$

**复杂度**：精确计算指数级；蒙特卡洛采样需 $m$ 次评估，$m$ 决定方差。

**伪码（Monte Carlo Shapley）**：
```text
INPUT: clients N, eval_fn V(), samples m
for t in 1..m:
  pi = random_permutation(N)
  for i in N:
    S = clients before i in pi
    contrib_t[i] = V(S ∪ {i}) - V(S)
phi_hat[i] = average_t contrib_t[i]
```

 **工程建议** ：

* 在分层场景对单个 RSU 下的小集群用 Monte-Carlo Shapley。
* 云端不可频繁做全量 Shapley；可把 Shapley 用作周期性“高可信参考”来校准轻量评分。

---

### 3) Loss-Drop / Validation-Gain 方法

 **定义** ：用全局验证损失 $L_{\text{val}}$ 衡量贡献。客户端 $i$ 的贡献衡量为本次其更新带来的验证集性能提升：

$$
C_i^{\text{loss}} ;=; L_{\text{val}}(w_{\text{before}}) - L_{\text{val}}(w_{\text{after},i})
$$

其中 $w_{\text{after},i}$ 是把 $i$ 的更新单独应用到 $w_{\text{before}}$ 后得到的模型（或把其更新算入聚合的局部贡献）。

 **伪码（单轮）** ：

```text
w_before = global model
for each selected client i:
  w_after_i = apply_update(w_before, Δw_i)
  c_i = L_val(w_before) - L_val(w_after_i)
```

 **优点/缺点** ：

* 直观且与目标（模型性能）直接关联。
* 需有公共验证集或代理集；若没有，需用代理指标或差分隐私技术保护验证集隐私。

 **工程建议** ：

* 在车路云场景，RSU 可维护小型可信代理集（匿名化），云端维护更大代理集，仅用于贡献评估（不直接参与训练）。

---

### 4) 梯度 / 更新相似性（Gradient Similarity）

 **定义** ：用客户端更新向量 $\Delta w_i$ 与全局更新向量或目标方向 $g$ 的相似度作为贡献分数，例如余弦相似度：

$$
\text{sim}_i ;=; \cos(\Delta w_i, g) ;=; \frac{\langle \Delta w_i, g\rangle}{|\Delta w_i| , |g|}.
$$

可令 $g = \sum_j \Delta w_j$（本轮聚合方向）或 $g$ 为全局验证梯度。

 **优点/缺点** ：

* 计算简单，可无验证集实现。
* 仅衡量方向一致性，不直接衡量最终验证性能。

 **工程建议** ：

* 作为**轻量在线评分**与其他指标（如延迟、历史稳定性）线性组合使用。

---

### 5) 影响函数（Influence Functions）近似

 **理论式** （针对单个训练样本 $z$ 对测试损失影响）：

$$
\text{Infl}(z, z_{\text{test}}) \approx -\nabla_\theta L(z_{\text{test}}, \hat\theta)^\top H_{\hat\theta}^{-1} \nabla_\theta L(z, \hat\theta),
$$

其中 $H_{\hat\theta}$ 为训练集损失的 Hessian。

 **客户端级扩展** ：对客户端 $i$ 的所有本地样本求和近似其对验证损失的影响。

 **优点/缺点** ：

* 理论上可估计“哪个数据点对结果影响最大”。
* 需要 Hessian 逆的近似计算（可用 CG 等），在资源受限环境成本高。

 **工程建议** ：

* 作为**精细诊断工具**或离线校准手段，不适合每轮在线计算。

---

### 6) 成本效益 / 综合指标（Reward per Cost）

在工程中常用的实际指标是“每单位成本带来的性能提升”：

$$
C_i^{\text{eff}} ;=; \frac{\Delta\text{Perf}_i}{\text{Cost}_i}
$$

其中 $\Delta\text{Perf}_i$ 可以用 $C_i^{\text{loss}}$ 或基于代理集的性能提升，$\text{Cost}_i$ 为通信 + 计算开销（字节或 Joules）。

 **工程建议** ：

* 在移动车辆/RSU 场景非常实用，可把节能或延迟纳入激励函数。

---

### 7) 时间衰减 / 历史信誉（Reputation）

 **更新公式（指数衰减）** ：

$$
\text{rep}_i^{(t+1)} ;=; \gamma, \text{rep}_i^{(t)} + (1-\gamma), \tilde C_i^{(t)}
$$

其中 $\tilde C_i^{(t)}$ 为当前归一化的贡献分数，$\gamma\in[0,1)$ 为历史权重。

 **工程建议** ：

* 结合链上记录，信誉值上链或其哈希上链以保证可审计性；信誉作为优先参与/奖励加成的因子。

---

## 二、奖励分配函数（把贡献映射成奖励）

设总奖励池为 $R$，各客户端的非负原始贡献分数为 $c_i$，常见分配方案：

### 1) 比例分配（Proportional）

$$
r_i ;=; R \cdot \frac{c_i}{\sum_j c_j}.
$$

### 2) Softmax / 温度分配

$$
r_i ;=; R \cdot \frac{\exp(\beta c_i)}{\sum_j \exp(\beta c_j)},\quad \beta>0.
$$

* $\beta$ 大时更倾向“赢家通吃”，$\beta$ 小趋向均匀。

### 3) $\alpha$-公平分配（避免过度集中）

$$
r_i ;=; R\cdot \frac{c_i^\alpha}{\sum_j c_j^\alpha},\qquad \alpha\in(0,1]
$$

* $\alpha\in(0,1)$ 时可以降低高贡献者垄断性（更公平）。

---

## 三、联邦聚合权重化（把贡献用于聚合）

把贡献映射到聚合权重 $\omega_i$：

$$
\omega_i ;=; \frac{f(c_i)}{\sum_j f(c_j)},\qquad w_{\text{global}}=\sum_i \omega_i, w_i,
$$

常见 $f(\cdot)$：直接 $f(c)=c$，或 $f(c)=\exp(\beta c)$，或 $f(c)=c^\alpha$。

 **工程建议** ：

* 用贡献来调整 **FedAvg** 的权重，尤其在 RSU 层可做局部加权聚合。

---

## 四、拍卖 / 拟博弈机制的数学要点（简要）

* 参与者提交“成本/报价” $b_i$（表明参与一轮训练的期望代价），服务器选择一组 $S$ 满足预算 $B$ 或最大化效用：

  $$
  \max_{S} ; U(S) - \sum_{i\in S} p_i,\quad \text{s.t.}\ \sum_{i\in S} p_i \le B,
  $$

  其中 $U(S)$ 可为预估的性能提升函数，$p_i$ 为支付给 $i$ 的报酬（依机制而定，若采用二价拍卖，支付为第二高报价等）。

 **工程建议** ：

* 拍卖机制适合场景化任务（任务方预算有限），但需防作弊/出价策略设计与博弈均衡分析。

---

## 五、贡献度近似与混合策略（实用案例）

在工程系统中常见的复合评分（混合多因子）：

$$
c_i ;=; \lambda_1 , \hat C_i^{\text{loss}} + \lambda_2 , \text{sim}_i + \lambda_3 , \frac{\Delta\text{Perf}_i}{\text{Cost}_i} + \lambda_4, \text{rep}_i,
$$

并对 $c_i$ 做归一化后用于奖励或权重，$\lambda$ 为调节系数。

---

## 六、伪码示例（三段：轻量评分、MC Shapley、智能合约接口示意）

### 1) 轻量贡献评分（梯度相似度 + loss-drop proxy）

```text
# 每轮（在 RSU/Cloud 处）
Input: selected clients S, global w_before, validation L_val
Compute Δw_i for i in S (clients upload updates)
g = sum_i Δw_i
for i in S:
  sim_i = dot(Δw_i, g) / (||Δw_i|| * ||g|| + eps)
  w_after_i = apply_update(w_before, Δw_i)
  loss_drop_i = L_val(w_before) - L_val(w_after_i)
  c_i = λ1 * normalize(loss_drop_i) + λ2 * normalize(sim_i)
# 用 c_i 做奖励或权重
```

### 2) Monte-Carlo Shapley（近似）

```text
INPUT: clients S (小簇), eval V(), samples m
phi = zeros(|S|)
for t in 1..m:
  pi = random_permutation(S)
  cur_set = {}
  for client in pi:
    v_before = V(cur_set)
    v_after = V(cur_set ∪ {client})
    marginal = v_after - v_before
    phi[client] += marginal
    cur_set = cur_set ∪ {client}
phi = phi / m
```

### 3) 智能合约接口（伪码 / Solidity 风格）

```solidity
contract ContributionReward {
  mapping(bytes32 => UpdateMeta) public updates; // updateHash -> metadata
  mapping(address => uint) public reputation;
  function submitHash(bytes32 updateHash, bytes meta) public {
    // store metadata hash + timestamp
  }
  function submitOffchainContribution(bytes32 updateHash, uint score, bytes proof) public {
    // called by aggregator actor who computed contribution off-chain (verify proof e.g., signature)
    // store score and emit event
  }
  function distributeRewards(uint totalReward) public {
    // sum scores, allocate r_i = totalReward * score_i / sumScores
    // transfer tokens (or record accounting)
  }
}
```

 **说明** ：复杂计算（例如 Shapley 的 Monte-Carlo） **应在链下计算** ，仅把结果（或结果的哈希/签名）上链以节省 gas，并保证可追溯性与可验证性（例如通过 MPC/TEE/签名证明）。

---

## 七、复杂度与工程折中（表格）

| 方法                |                     计算复杂度（近似） | 是否需验证集 |       适合层级       |
| ------------------- | -------------------------------------: | :----------: | :------------------: |
| LOO                 |                      $O(N)$ 全局评估 |     需要     | RSU/Cloud（小规模） |
| Shapley（精确）     |                             $O(2^N)$ |     需要     | 只做小簇或周期性校准 |
| Shapley（MC）       | $O(m\cdot k)$ （$k$ 每次评估成本） |     需要     |       RSU 小簇       |
| Loss-Drop           |   $O( |      S      |      )$ 次评估 |              |                      |
| Gradient similarity |                      $O(d)$ 向量内积 |    不需要    |   全层可用（轻量）   |
| Influence func      |                       高（Hessian 逆） |     需要     |      离线/校准      |
| Cost-efficiency     |      $O( |      S      |          )$ |              |                      |

---

## 八、分层车路云的推荐组合（实用建议）

* **实时轮（高频）** ：使用 **gradient similarity + cost-efficiency** 做在线轻量评分，并把哈希上链记录元信息。
* **周期校准（低频）** ：在云端对历史小样本进行 **Monte-Carlo Shapley** 或 **loss-drop** 离线计算，周期性上链其哈希与信誉更新。
* **奖励机制** ：使用  **比例分配或 α-公平分配** ，结合历史信誉（时间衰减）来平衡公平性与激励强度。
* **链上/链下分工** ：复杂/重算（Shapley、Hessian）链下，结果签名后上链；链上仅做不可篡改的记录与最终结算。

---

## 九、参考实现小贴士

1. **代理验证集（proxy）** ：RSU 保留小量匿名化数据用于链下/边评估，避免把大数据上链。
2. **签名与可验证性** ：所有链下计算的结果由多方（例如 RSU、云端）签名并上链哈希以保证可审计。
3. **防作弊策略** ：结合 anomaly detection（更新检测）、历史信誉与小量验证样本交叉核验，减少伪造上传获利。
4. **开源工具** ：用 Flower/FedML 做联邦训练仿真；用 Fabric/Ganache 做链上结算模拟。

---

