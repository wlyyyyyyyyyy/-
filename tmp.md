好的，这是一个关于两个独立正态总体均值的线性组合的置信区间问题，其中方差相等但未知。下面是详细的求解步骤。

---

### 问题解析

**已知条件:**
1.  有两个独立的随机样本：
    *   样本1: $X_1, X_2, \dots, X_m \stackrel{\text{iid}}{\sim} N(\mu_1, \sigma^2)$
    *   样本2: $Y_1, Y_2, \dots, Y_n \stackrel{\text{iid}}{\sim} N(\mu_2, \sigma^2)$
2.  两个总体的方差 $\sigma^2$ 相等，但其值未知。
3.  $A$ 和 $B$ 是已知的常数。

**求解目标:**
求参数的线性组合 $A\mu_1 - B\mu_2$ 的一个置信水平为 $1 - \alpha$ 的置信区间。

---

### 求解步骤

**第一步：构造 $A\mu_1 - B\mu_2$ 的点估计量**

我们知道样本均值是总体均值的无偏估计：
*   $\bar{X} = \frac{1}{m}\sum_{i=1}^{m}X_i$ 是 $\mu_1$ 的无偏估计。
*   $\bar{Y} = \frac{1}{n}\sum_{i=1}^{n}Y_i$ 是 $\mu_2$ 的无偏估计。

因此，我们可以构造 $A\mu_1 - B\mu_2$ 的一个无偏估计量：
$$
\hat{\theta} = A\bar{X} - B\bar{Y}
$$

**第二步：求估计量 $\hat{\theta}$ 的分布**

根据正态分布的性质，独立正态变量的线性组合仍然服从正态分布。
*   由于 $\bar{X} \sim N(\mu_1, \sigma^2/m)$
*   且 $\bar{Y} \sim N(\mu_2, \sigma^2/n)$
*   并且两个样本独立，所以 $\bar{X}$ 和 $\bar{Y}$ 也相互独立。

因此，$A\bar{X} - B\bar{Y}$ 的分布为：
*   **期望** $E(A\bar{X} - B\bar{Y}) = A \cdot E(\bar{X}) - B \cdot E(\bar{Y}) = A\mu_1 - B\mu_2$
*   **方差** $Var(A\bar{X} - B\bar{Y}) = A^2 \cdot Var(\bar{X}) + B^2 \cdot Var(\bar{Y}) = A^2\frac{\sigma^2}{m} + B^2\frac{\sigma^2}{n} = \sigma^2\left(\frac{A^2}{m} + \frac{B^2}{n}\right)$

所以，我们得到：
$$
A\bar{X} - B\bar{Y} \sim N\left(A\mu_1 - B\mu_2, \sigma^2\left(\frac{A^2}{m} + \frac{B^2}{n}\right)\right)
$$

**第三步：构造枢轴量 (Pivotal Quantity)**

由于总体方差 $\sigma^2$ 未知，我们需要用样本方差来估计它，并构造一个 t 分布的枢轴量。

首先，构造 $\sigma^2$ 的合并样本方差估计量 $S_p^2$ (Pooled Sample Variance)：
*   样本1的样本方差：$S_1^2 = \frac{1}{m-1}\sum_{i=1}^{m}(X_i - \bar{X})^2$
*   样本2的样本方差：$S_2^2 = \frac{1}{n-1}\sum_{i=1}^{n}(Y_i - \bar{Y})^2$
*   合并样本方差：$$S_p^2 = \frac{(m-1)S_1^2 + (n-1)S_2^2}{m+n-2}$$

我们知道 $\frac{(m+n-2)S_p^2}{\sigma^2} \sim \chi^2(m+n-2)$，即服从自由度为 $m+n-2$ 的卡方分布。

现在，我们将第二步中的正态变量标准化，并用 $S_p$ 替换未知的 $\sigma$，构造 t 统计量：
$$
T = \frac{(A\bar{X} - B\bar{Y}) - (A\mu_1 - B\mu_2)}{S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}}}
$$
这个统计量 $T$ 服从自由度为 $m+n-2$ 的 **t 分布**。
$$
T \sim t(m+n-2)
$$

**第四步：导出置信区间**

对于置信水平 $1 - \alpha$，我们可以找到 t 分布的临界值 $t_{\alpha/2, m+n-2}$，使得：
$$
P\left(-t_{\alpha/2, m+n-2} < T < t_{\alpha/2, m+n-2}\right) = 1 - \alpha
$$
将 $T$ 的表达式代入上式，通过整理不等式，将 $A\mu_1 - B\mu_2$ 移到中间，我们得到：
$$
(A\bar{X} - B\bar{Y}) - t_{\alpha/2, m+n-2} \cdot S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}} \ < \ A\mu_1 - B\mu_2 \ < \ (A\bar{X} - B\bar{Y}) + t_{\alpha/2, m+n-2} \cdot S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}}
$$

---

### 最终答案

参数 $A\mu_1 - B\mu_2$ 的 $1 - \alpha$ 置信区间为：
$$
(A\bar{X} - B\bar{Y}) \pm t_{\alpha/2, m+n-2} \cdot S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}}
$$

或者写成区间形式：
$$
\left[ (A\bar{X} - B\bar{Y}) - t_{\alpha/2, m+n-2} \cdot S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}}, \ \ (A\bar{X} - B\bar{Y}) + t_{\alpha/2, m+n-2} \cdot S_p \sqrt{\frac{A^2}{m} + \frac{B^2}{n}} \right]
$$

其中：
*   $\bar{X}$ 是样本 $X_1, \dots, X_m$ 的均值。
*   $\bar{Y}$ 是样本 $Y_1, \dots, Y_n$ 的均值。
*   $S_p^2$ 是合并样本方差，$S_p^2 = \frac{(m-1)S_1^2 + (n-1)S_2^2}{m+n-2}$。
*   $t_{\alpha/2, m+n-2}$ 是自由度为 $m+n-2$ 的 t 分布的上 $\alpha/2$ 分位数。