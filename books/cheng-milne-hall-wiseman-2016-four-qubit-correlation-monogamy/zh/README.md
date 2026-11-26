# 四个量子比特的关联预算

## 三个伙伴能分享多少关联？

设想有四个测量站 $A,B,C,D$。每站有 $x,y,z$ 三种设置，每次测量只能得到 $+1$ 或 $-1$。在同样制备的新样本上选两站，将答案相乘。总是相同，平均乘积就是 $1$；总是相反，就是 $-1$；正负乘积各占一半，就是 $0$。这个数是**关联**，不是概率。不同设置在不同样本上测试，不必假定同一份样本同时具有三种答案。

先看 $A$ 和 $B$。两站共有九种设置组合，把九个平均乘积写成 $3\times3$ 表 $T_{AB}$。想只衡量强弱、不计正负，就把各格平方后相加，得到平方 Frobenius 范数 $\|T_{AB}\|_F^2$。再算 $AC,AD$ 两张表。虽然 27 格都在 $[-1,1]$ 内，平方之和却远达不到 27。

例如在 $|0000\rangle$ 中，每站的 $z$ 答案恒为 $+1$，而跨站的 $x,y$ 测量相互独立、均值为零。三张表各只有 $T_{zz}=1$ 一个非零格，总分为 $1+1+1=3$。纠缠态 $(|0000\rangle+|1111\rangle)/\sqrt2$ 也给出相同的三张表：$z$ 答案同步，但只测两个比特，看不出两条四位串之间的相干性。因此这个分数并非纠缠量。

::: {.theorem #correlation-budget title="尖锐的关联预算" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s1" status="written-proof" proof="pf-budget" doi="10.5281/zenodo.24405779" source="Theorem 1" request="https://github.com/the-omega-institute/trureturing-requests/issues/575"}
对任意四量子比特密度矩阵 $\rho$（迹为一的 $16\times16$ 半正定矩阵），令 $(T_{AX})_{ij}=\operatorname{Tr}(\rho\,\sigma_i^A\sigma_j^X)$，其中 $i,j\in\{x,y,z\}$，未涉及的位置取单位算符。那么
$$\|T_{AB}\|_F^2+\|T_{AC}\|_F^2+\|T_{AD}\|_F^2\le 3.$$
前面两例都取等号。这个界也适用于混态，例如以一定概率选取不同制备方式所得的状态。
:::

## 把 27 项分成三组

三种设置由泡利矩阵 $\sigma_x,\sigma_y,\sigma_z$ 表示。每个矩阵等于其共轭转置，平方为单位矩阵；不同的两个相乘，交换次序会多出负号。这叫**反对易**：$PQ=-QP$。不同站的操作可以交换，因此比较两个测量乘积时，只有重合的位置可能贡献负号。

::: {.remark #complementarity title="每组的预算最多为一" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s2"}
设有限族厄米算符 $Q_1,\ldots,Q_r$ 满足 $Q_\ell^2=I$，且当 $\ell\ne m$ 时有 $Q_\ell Q_m=-Q_mQ_\ell$。在任意密度态中，实数期望 $a_\ell=\operatorname{Tr}(\rho Q_\ell)$ 满足 $\sum_\ell a_\ell^2\le1$。这是原文引理 2。令 $s=\sum_\ell a_\ell^2$，$H=\sum_\ell a_\ell Q_\ell$。展开 $H^2$，交叉项成对抵消，只剩 $sI$。$H$ 的均值是 $s$，方差非负，故 $s-s^2\ge0$，即 $s\in[0,1]$，也包括 $s=0$。
:::

::: {.proof #pf-budget}
把 $B,C,D$ 编为 $t=0,1,2$，把 $x,y,z$ 编为 $0,1,2$。第 $k$ 组在 $A$ 处取轴 $i=k+t\pmod3$，在接收站 $t$ 处则取**全部三轴**。下表只列 $A$ 处的轴，每格代表三个乘积。

| 组 | 配对 $B$ | 配对 $C$ | 配对 $D$ |
| --- | --- | --- | --- |
| 0 | $x$ | $y$ | $z$ |
| 1 | $y$ | $z$ | $x$ |
| 2 | $z$ | $x$ | $y$ |

同格的两个不同乘积在接收站的轴不同，因而在那一站反对易。同一行不同格的两个乘积在 $A$ 的轴不同，而两个接收操作分属不同站，故只有 $A$ 给出负号。每个乘积都是厄米算符，平方均为 $I$。因此每行九项的平方和至多为一。由 $k=i-t\pmod3$ 可知每个乘积恰好入一组。把三行的界相加，再代入前面两例的三个 $zz$ 格，便得到界与取等情形。这是 Haobo Ma 和 Wenlin Zhang 原文定理 1 的论证。
:::

::: {.film src="001-three-families"}
跟着分组表看交叉项如何抵消。
:::

## 从数表到空间中的区域

单量子比特的状态可以画成单位球内的一点，三坐标是 $x,y,z$ 答案的平均值。这就是 **Bloch 球**。在 $A$ 测量后，只保留某个有正概率的结果，$X$ 的条件状态可能改变。所有可达到的点组成一个椭球，也可能退化为低维形状。相对体积 $v_{X|A}$ 是此区域的体积除以整个球的体积。它衡量 $A$ 通过条件化能为 $X$ 制备的状态范围，不衡量某个结果出现的频率。

::: {.corollary #steering-volume title="共享的导引体积预算" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s3" status="written-proof" proof="pf-volume" doi="10.5281/zenodo.24405779" source="Corollary 3" request="https://github.com/the-omega-institute/trureturing-requests/issues/576"}
任意四量子比特纯态或混态均满足 $v_{B|A}^{2/3}+v_{C|A}^{2/3}+v_{D|A}^{2/3}\le1$。$AB$ 上的 Bell 态与任意 $CD$ 状态的张量积取等号。
:::

::: {.proof #pf-volume}
若 $A$ 为纯态，正性迫使整体在 $A$ 与其余比特之间分解成乘积态。条件化不改变接收态，所有体积均为零。否则 $\rho_A$ 可逆。对三个接收站统一使用滤波 $F=(2\rho_A)^{-1/2}$：在状态两侧作用于 $A$，得到迹为一、边缘态为 $\widehat\rho_A=I/2$ 的正状态。滤波后的效果算符 $E$ 与滤波前的 $FEF$ 给出相同的归一化接收态；反向用 $F^{-1}$，必要时把效果算符按正比例缩放到测量允许的范围，条件态不变。因此各椭球不变。

滤波后，条件点写成 $\widehat b_X+\widehat T_{AX}^{\mathsf T}e$，其中 $|e|\le1$。线性映射把球变成椭球，三个轴的伸缩率 $s_1,s_2,s_3$ 是奇异值。相对体积等于它们的乘积；有一个为零时体积即为零。算术平均不小于几何平均，故 $(s_1s_2s_3)^{2/3}\le(s_1^2+s_2^2+s_3^2)/3=\|\widehat T_{AX}\|_F^2/3$。对接收站求和并应用关联预算。若 $AB$ 为 Bell 对，$B$ 的区域是整个球，独立的 $C,D$ 各只有一点，体积为 $(1,0,0)$；前面的乘积态则三个体积都为零。见原文推论 3。
:::

## 三个推论及其边界

::: {.corollary #complementary-correlation title="去掉中心之后" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s4" status="written-proof" proof="pf-complement" doi="10.5281/zenodo.24405779" source="Corollary 4" request="https://github.com/the-omega-institute/trureturing-requests/issues/577"}
对于四量子比特纯态，设 $a$ 为 $A$ 的 Bloch 向量长度，$L_{BCD}$ 为 $\sigma_i^B\sigma_j^C\sigma_k^D$ 的 27 个期望值的平方和，其中 $i,j,k\in\{x,y,z\}$。无论省去哪个比特作为 $A$，都有 $L_{BCD}\ge a^2$。每个归一化的 $\alpha|0000\rangle+\beta|1111\rangle$ 都取等号。
:::

::: {.proof #pf-complement}
Cheng 等人的式 (34) 说明，纯态中关联到 $A$ 的二体总和为 $3+a^2-L_{BCD}$。该恒等式来自纯态切分两侧的纯度相等，再用泡利矩阵展开。二体总和不超过三，所以 $L_{BCD}\ge a^2$。交换站名不影响推导。所述状态族的每张配对表只有 $zz$ 格为一，总和恰为三，因此取等。纯态假设用在这个恒等式，不是核心关联界的限制。见原文推论 4。
:::

::: {.corollary #many-receivers title="接收站超过三个" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s5" status="written-proof" proof="pf-many" doi="10.5281/zenodo.24405779" source="Corollary 5" request="https://github.com/the-omega-institute/trureturing-requests/issues/578"}
设 $m\ge3$。任意 $A,X_1,\ldots,X_m$ 上的 $(m+1)$ 量子比特状态满足
$$\sum_t\|T_{AX_t}\|_F^2\le m,\qquad \sum_t v_{X_t|A}^{2/3}\le m/3,\qquad \frac1m\sum_t v_{X_t|A}\le1/3.$$
第一个界对每个这样的 $m$ 都可达到。
:::

::: {.proof #pf-many}
每次选三个接收站，与 $A$ 一起应用四比特界。固定一个接收站，另两站有 $\binom{m-1}{2}$ 种选择，因此每个接收站计数这么多次。右侧总和是 $3\binom m3=m\binom{m-1}{2}$。除以这个正的重数，$m=3$ 也适用。全零乘积态达到第一个界。在同一个联合滤波态上重复论证并应用体积估计，得到第二个界；$A$ 为纯态时体积为零。因 $v\in[0,1]$ 时 $v\le v^{2/3}$，得到最后一式。这里不主张 $m>3$ 时体积常数最优。见原文推论 5。
:::

::: {.corollary #local-noise title="局部噪声不会扩大区域" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s6" status="written-proof" proof="pf-noise" doi="10.5281/zenodo.24405779" source="Corollary 6" request="https://github.com/the-omega-institute/trureturing-requests/issues/579"}
各站分别施加局部保迹量子信道后，每个接收站都满足 $v'_{X|A}\le v_{X|A}$。因此原来的体积不等式仍然成立。
:::

::: {.proof #pf-noise}
$A$ 上信道的正对偶把信道后的测量效果拉回信道之前，所以这个操作不会产生原先达不到的条件点。$X$ 上的信道在 Bloch 球上是仿射映射，欧氏收缩因子至多为一（量子比特的迹距离与 Bloch 欧氏距离成正比）。其线性部分的行列式绝对值至多为一，故旧椭球的像不会有更大体积，而新椭球包含在这个像中。其他站上的信道不改变 $AX$ 边缘态。由于 $v^{2/3}$ 单调递增，体积界得以保留。该论证源自 Cheng 等人的第 IV A 节式 (40)–(41)，原文推论 6 重述了它。
:::

### 文献与形式化证据

- Haobo Ma、Wenlin Zhang，[原论文](https://doi.org/10.5281/zenodo.24405779)，第 2 版（2026），CC BY 4.0。
- Shuming Cheng、Antony Milne、Michael J. W. Hall、Howard M. Wiseman，[2016 年论文](https://doi.org/10.1103/PhysRevA.94.042105)的式 (36) 提出关联问题，式 (28) 已有纯态体积界。[Cui、Huang、Zhang](https://doi.org/10.1007/s10773-019-04211-7) 验证了完全可分纯态和广义 GHZ 态；[Yu、Jing、Li-Jost](https://doi.org/10.1007/s11128-019-2458-4) 讨论了相关纯度约束和数值支持。
- 交叉项抵消用到 [Kurzyński 等人](https://doi.org/10.1103/PhysRevLett.106.180402) 的关联互补性；[Wehner 和 Winter](https://doi.org/10.1063/1.2943685) 也给出了反对易可观测量的界。

冻结 Lean 文件的公开定理针对归一化纯态向量给出关联界；内部引理已证明混态数值界和一般的反对易族界。但公开陈述不含混态量词与两个取等例。几何及其他推论在原文中有书面证明，并非该公开 Lean 定理的结论。本论文讨论的是量子比特的这些特定预算，不提出纠缠度量，也未确定完整权衡区域或更高维的对应结果。

::: {.slides src="overview"}
英文报告幻灯片与讲稿备注，从轮换中心轴讲到各个结论的适用范围。
:::
