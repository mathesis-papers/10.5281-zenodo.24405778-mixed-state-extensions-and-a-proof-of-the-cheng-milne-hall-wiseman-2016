# A correlation budget for four qubits

## What can three partners share?

Imagine four stations, $A,B,C,D$. Each station can choose one of three measurement settings, called $x,y,z$, and gets either $+1$ or $-1$. On a fresh copy of the same state, pick two stations and multiply their answers. The average product is $1$ if they always agree, $-1$ if they always disagree, and $0$ if the two products occur equally often. These are **correlations**, not probabilities. Different settings are tested on fresh copies; the story does not assume all three answers exist on one copy.

Take $A$ and $B$. There are nine setting pairs, so write the nine averages in a $3\times3$ table $T_{AB}$. Square and add its entries to measure strength without caring about sign. The result is the squared Frobenius norm $\|T_{AB}\|_F^2$. Make two more tables for $AC$ and $AD$. Although every one of the 27 entries lies between $-1$ and $1$, their squares cannot add to anything near 27.

For example, in $|0000\rangle$ each qubit answers $+1$ in the $z$ setting; the $x$ and $y$ results have zero mean and are independent across stations. Thus each pair table has just one nonzero entry, $T_{zz}=1$, and the total is $1+1+1=3$. The same three tables arise from the entangled state $(|0000\rangle+|1111\rangle)/\sqrt2$: the $z$ answers agree, while measurements on just two qubits do not see the coherence between the two four-bit strings. The score therefore is not a measure of entanglement.

::: {.theorem #correlation-budget title="The sharp correlation budget" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s1" status="written-proof" proof="pf-budget" doi="10.5281/zenodo.24405779" source="Theorem 1" request="https://github.com/the-omega-institute/trureturing-requests/issues/575"}
For every four-qubit density matrix $\rho$ (a positive semidefinite $16\times16$ matrix of trace one), put $(T_{AX})_{ij}=\operatorname{Tr}(\rho\,\sigma_i^A\sigma_j^X)$ for $i,j\in\{x,y,z\}$, using identity operators on the other sites. Then
$$\|T_{AB}\|_F^2+\|T_{AC}\|_F^2+\|T_{AD}\|_F^2\le 3.$$
Both examples above attain equality. The bound includes mixed states, such as a probabilistic mixture of different preparations.
:::

## Sort the 27 terms into three groups

The three Pauli matrices $\sigma_x,\sigma_y,\sigma_z$ represent the three settings. Each equals its conjugate transpose, squares to the identity, and reverses sign when exchanged with a different Pauli matrix in a product. The last property is called **anticommutation**: $PQ=-QP$. Operations at different stations commute, so when comparing two products only common stations can supply a minus sign.

::: {.remark #complementarity title="One group can spend at most one" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s2"}
For a finite family of Hermitian operators $Q_1,\ldots,Q_r$ with $Q_\ell^2=I$ and $Q_\ell Q_m=-Q_mQ_\ell$ for $\ell\ne m$, the real expectations $a_\ell=\operatorname{Tr}(\rho Q_\ell)$ obey $\sum_\ell a_\ell^2\le1$ in every density state. This is Lemma 2 of the paper. To see why, put $s=\sum_\ell a_\ell^2$ and $H=\sum_\ell a_\ell Q_\ell$. In $H^2$, the off-diagonal products come in pairs and cancel, leaving $sI$. The mean of $H$ is $s$. The variance is nonnegative, hence $s-s^2\ge0$, which puts $s$ in $[0,1]$, including $s=0$.
:::

::: {.proof #pf-budget}
Number the receiving stations $B,C,D$ by $t=0,1,2$, and the axes $x,y,z$ by $0,1,2$. In group $k$ use the axis $i=k+t\pmod 3$ at $A$ and **all three** axes at station $t$. The table lists only the axis at $A$; each cell stands for three products.

| Group | With $B$ | With $C$ | With $D$ |
| --- | --- | --- | --- |
| 0 | $x$ | $y$ | $z$ |
| 1 | $y$ | $z$ | $x$ |
| 2 | $z$ | $x$ | $y$ |

Within a cell, distinct products anticommute at the receiving station, where their axes differ. Between cells of one row, they anticommute at $A$, where their axes differ; the receiving operators act on separate qubits. In each case there is precisely one minus sign. Every product is Hermitian and squares to $I$. So each row's nine squares add to at most one by the complementarity bound. The rule $k=i-t\pmod 3$ assigns each product to exactly one row. Add the three row bounds, and evaluate the three $zz$ entries in the two examples for sharpness. This is the argument of Ma and Zhang, Theorem 1.
:::

::: {.film src="001-three-families"}
Follow the station table and watch the cross terms cancel.
:::

## From a table of numbers to a region in space

A single qubit state can be drawn as a point in a unit ball, with coordinates given by its average $x,y,z$ answers. This is the **Bloch ball**. A measurement on $A$, followed by keeping one outcome that can occur, can change the conditional point for $X$. The set of attainable points is an ellipsoid, possibly flattened to lower dimension. The relative volume $v_{X|A}$ compares it with the whole ball. It measures the range of states $A$ can prepare on $X$ by conditioning, not the frequency of any particular outcome.

::: {.corollary #steering-volume title="A shared steering-volume budget" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s3" status="written-proof" proof="pf-volume" doi="10.5281/zenodo.24405779" source="Corollary 3" request="https://github.com/the-omega-institute/trureturing-requests/issues/576"}
For every pure or mixed four-qubit state, $v_{B|A}^{2/3}+v_{C|A}^{2/3}+v_{D|A}^{2/3}\le1$. A Bell state on $AB$ tensored with any state on $CD$ attains equality.
:::

::: {.proof #pf-volume}
If $A$ is pure, positivity forces the full state to factor across $A$ and the other qubits; conditioning leaves the receiver fixed and all volumes vanish. Otherwise $\rho_A$ is invertible. Use the same filter $F=(2\rho_A)^{-1/2}$ for all three receivers. Multiplying the state on both sides by $F$ at $A$ gives a positive trace-one state with $\widehat\rho_A=I/2$. In that state an effect $E$ gives the same normalized receiver state as $FEF$ did before filtering. The inverse map uses $F^{-1}$, and rescaling a nonzero effect to fit the measurement range preserves the conditional state. Thus the ellipsoids are unchanged.

After filtering, the conditional points have the form $\widehat b_X+\widehat T_{AX}^{\mathsf T}e$ for $|e|\le1$. A linear map sends the ball to an ellipsoid whose three axis scale factors are its singular values $s_1,s_2,s_3$. The relative volume is their product, zero if a scale factor is zero. By arithmetic–geometric mean, $(s_1s_2s_3)^{2/3}\le(s_1^2+s_2^2+s_3^2)/3=\|\widehat T_{AX}\|_F^2/3$. Sum over the receivers and use the sharp correlation budget. For a Bell pair on $AB$, $B$ gets the whole ball; the independent $C,D$ get single points. This gives $(1,0,0)$ for the volumes, unlike the product-state example, where all three are zero. See Ma and Zhang, Corollary 3.
:::

## Three consequences and their limits

::: {.corollary #complementary-correlation title="Look away from the center" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s4" status="written-proof" proof="pf-complement" doi="10.5281/zenodo.24405779" source="Corollary 4" request="https://github.com/the-omega-institute/trureturing-requests/issues/577"}
For a pure four-qubit state, let $a$ be the length of $A$'s Bloch vector and $L_{BCD}$ the sum of squares of the 27 expectations of $\sigma_i^B\sigma_j^C\sigma_k^D$ for $i,j,k\in\{x,y,z\}$. Then $L_{BCD}\ge a^2$ for every choice of omitted site $A$. Equality holds for every normalized $\alpha|0000\rangle+\beta|1111\rangle$.
:::

::: {.proof #pf-complement}
The pure-state identity in Cheng et al., Eq. (34), says the incident two-body total is $3+a^2-L_{BCD}$. It comes from equating the purities on opposite sides of a pure-state cut and expanding in Pauli matrices. Since the total is at most three, $L_{BCD}\ge a^2$. Relabeling the qubits changes nothing. The stated family has each incident $zz$ entry equal to one and all other entries zero, so the total is three and the inequality is an equality. The purity assumption belongs to this step, not to the main correlation bound. See Ma and Zhang, Corollary 4.
:::

::: {.corollary #many-receivers title="More than three receiving qubits" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s5" status="written-proof" proof="pf-many" doi="10.5281/zenodo.24405779" source="Corollary 5" request="https://github.com/the-omega-institute/trureturing-requests/issues/578"}
For every $(m+1)$-qubit state on $A,X_1,\ldots,X_m$ with $m\ge3$,
$$\sum_t\|T_{AX_t}\|_F^2\le m,\qquad \sum_t v_{X_t|A}^{2/3}\le m/3,\qquad \frac1m\sum_t v_{X_t|A}\le1/3.$$
The first bound is sharp for every such $m$.
:::

::: {.proof #pf-many}
Apply the four-qubit bound to $A$ and each triple of receivers. Each receiver is counted $\binom{m-1}{2}$ times, since its two companions can be chosen freely. The combined right side is $3\binom m3=m\binom{m-1}{2}$. Divide by the positive multiplicity, including for $m=3$. The all-zero product state attains the first bound. Apply the same argument to one jointly filtered state to get the second bound, or use zero volumes when $A$ is pure. The last bound uses $v\le v^{2/3}$ on $[0,1]$. No sharpness for the volume constant when $m>3$ is asserted. See Ma and Zhang, Corollary 5.
:::

::: {.corollary #local-noise title="Local noise cannot enlarge the region" mathesis="collected:cheng-milne-hall-wiseman-2016-four-qubit-correlation-monogamy:2:s6" status="written-proof" proof="pf-noise" doi="10.5281/zenodo.24405779" source="Corollary 6" request="https://github.com/the-omega-institute/trureturing-requests/issues/579"}
Independent local trace-preserving quantum channels satisfy $v'_{X|A}\le v_{X|A}$ for each receiver. Consequently the volume inequalities remain valid after the channels.
:::

::: {.proof #pf-noise}
An outcome effect measured after a channel on $A$ pulls back through the channel's positive dual to an effect before that channel. This yields no new conditional points on its own. A channel on $X$ is affine on the Bloch ball, with Euclidean contraction factors at most one (qubit trace distance is proportional to Euclidean Bloch distance). Its linear part has absolute determinant at most one, so it maps the old ellipsoid to a region of at most the original volume. The new ellipsoid lies in that region. Channels on other stations leave the $AX$ reduced state unchanged. The power $v^{2/3}$ is increasing, so the bounds are preserved. This argument is credited to Cheng et al., Sec. IV A, Eqs. (40)–(41), and reproduced in Ma and Zhang, Corollary 6.
:::

### Sources and formal evidence

- Haobo Ma and Wenlin Zhang, [*Mixed-state extensions and a proof of the Cheng–Milne–Hall–Wiseman (2016) conjecture in Sec. III C, Eq. (36)*](https://doi.org/10.5281/zenodo.24405779), version 2 (2026), CC BY 4.0.
- Shuming Cheng, Antony Milne, Michael J. W. Hall and Howard M. Wiseman, [*Volume monogamy of quantum steering ellipsoids for multiqubit systems*](https://doi.org/10.1103/PhysRevA.94.042105) (2016). Eq. (36) poses the correlation problem; Eq. (28) already gives the pure-state volume bound. [Cui, Huang and Zhang](https://doi.org/10.1007/s10773-019-04211-7) verified separable pure and generalized GHZ cases; [Yu, Jing and Li-Jost](https://doi.org/10.1007/s11128-019-2458-4) studied related purity constraints and numerical support.
- The sign-cancellation argument uses the correlation complementarity of [Kurzyński et al.](https://doi.org/10.1103/PhysRevLett.106.180402); an anticommuting-observable bound also appears in [Wehner and Winter](https://doi.org/10.1063/1.2943685).

The frozen Lean file states the incident bound publicly for normalized pure vectors. Its internal lemmas prove the mixed-state numerical inequality and the general anticommuting-family bound. That is useful formal evidence, but the public pure-state statement does not include the mixed-state quantifier and the two sharpness examples. The geometric and other consequences above are written proofs, not conclusions of that public Lean theorem. The paper concerns qubits and these particular budgets; it does not establish an entanglement measure, a complete trade-off region, or a higher-dimensional analogue.

::: {.slides src="overview"}
English seminar slides and speaker notes, from the rotating-axis argument to this comparison of scope.
:::
