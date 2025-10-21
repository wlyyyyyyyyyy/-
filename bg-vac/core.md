把“可信的全局统计量”写到链上，客户端根据这些统计自适应选择压缩策略，从而在保证隐私（secure-agg）情况下，减少通信同时尽量不损伤收敛。链上只存小量统计（范数、估计噪声、参与率等）和签名证明，不上传原始梯度。

## 为什么要做

* 联邦学习里聚合是瓶颈：通信多、聚合噪声影响收敛。
* 压缩能省通信但会引入噪声；不同轮次、不同数据分布下，压缩容忍度不一样。
* 如果客户端能看到可信的“全局尺度/方差”信号，就能更合理地决定压缩强度（更激进或更保守）。
* 区块链的作用是：把这些统计量以不可篡改、所有方可读的方式发布，提供一致性与可审计性。

## 一个直观的例子（数值）

* K = 100，d = 1000。
* 两种压缩选项：heavy（Top-10，约 20 KB），light（Top-200，约 80 KB）。
* 轮次 A：链上 `agg_norm = 200`，某客户端 `||u|| = 4`，比率 0.02 → 选 heavy → 全体上传约 2 MB。
* 轮次 B：链上 `agg_norm = 10`，同样 `||u|| = 4`，比率 0.4 → 选 light → 全体上传约 8 MB。

  结论：用链上统计 + 自适应策略，在不重要的轮次大量节省通信，在重要轮次保留精度。

## 有价值的全局统计（优先级）

* aggregate L2 norm
* 客户端范数的分位数（median / 90%）
* 估计的压缩噪声（quantization variance proxy）
* per-class / per-cluster norms（如果做样本级/类级个性化）
* 方向一致性（平均余弦相似度）
* 参与率（active ratio）
* 历史滑动平均（用于平滑决策）

## 伪码

```
# client k, round t
u = local_update() + e_k   # error-feedback
S = read_chain(round-1)    # 获取 agg_norm, median_norm, est_var 等
ratio = norm(u) / max(S.median_norm, eps)

if ratio < 0.05:
    c = heavy_compress  # aggressive
elif ratio < 0.2:
    c = moderate
else:
    c = light_compress  # conservative

上传 compressed(u, c)（走 secure-agg）
本地更新 e_k = u - decompress(received)  # 保留残差
```

服务器/验证器：

* 收到 masked uploads 后做 chain-off secure aggregate -> G_tilde
* 计算 S_t = {||G_tilde||, median_norm, est_quant_var, participation}
* 验证者签名后把 S_t（和一个 agg_commitment）写入链上

## EstimatedCost（用于客户端选择压缩）

可以用一个简单的启发式：

```
EstimatedCost = comm_bytes(c)
                + lambda * (est_var(c) / max(S.agg_norm, 1e-6))
```

* `comm_bytes(c)`：压缩后的字节数（可查表）
* `est_var(c)`：压缩器的量化方差估计（每种压缩器有经验公式或查表）
* `lambda`：通信 vs 误差的权衡参数（可调）

## 理论目标

* 在光滑目标下，若客户端按链上统计自适应选择压缩并用 error-feedback 补偿，收敛上界中的“量化噪声项”可以被控制在与 `S_t` 成比例的范围内，从而在相同通信预算下比固定压缩策略有更小的误差累积（需要给出 lemma/theorem）。

## 实验计划（可直接跑）

* 数据集：FEMNIST、CIFAR-10（non-iid partition），FashionMNIST（小规模测试）
* 模型：小型 CNN / ResNet-8
* 客户端数：100–300，参与率 10–20%/轮
* Baselines：
  * FedAvg（no compression）
  * FedAvg + fixed QSGD / Top-k（不同参数）
  * FedAvg + adaptive (centralized oracle statistics)
  * BG-VAC（链上统计）
* 指标：到达目标精度的总上行 bytes、轮数-精度曲线、对 5% 恶意/噪声客户端的鲁棒性、链上写入开销
* 步骤：
  1. 实现 secure-agg 模拟（本地 masking）
  2. 实现压缩器与 error-feedback
  3. 实现 verifier 模块：计算 S_t 并签名写入“模拟链”（或本地文件代替）
  4. 比较 baselines，做参数扫面（lambda、阈值、R）

## 风险

* 链上延迟和写费：现实链写入可能慢且贵，先用本地模拟或联盟链、Layer-2。
* 统计偏差：用压缩后 aggregate 估计统计会有偏，估计里要带不确定性 margin（更保守）。
* 隐私：链上不要放高维信息，只写数字和 commitment/Merkle root。
* 验证者串通：可用多签/随机选举/质押机制降低风险，初期可以简化。
