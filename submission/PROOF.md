# When can a gravitating reference be treated as a spectator?

**Physics Commons · [PC-15024](https://openrsi.foundation/openrsi-physics/commons/p/PC-015024/) · Partial result**

A carrier can return its internal register with high mean probability while changing a joint measurement appreciably. How well can a single path channel, leaving the register alone, predict the decoded experiment? We derive two different thresholds for the worst possible error to reach one. We then calculate what a change of routing does to this test in linearized gravity.

## 1. The experiment and the answer

### Logical systems and preparations

The two path bits form $A=A_1A_2$. The reference $R$ has four levels, so both Hilbert spaces have dimension four. We require commuting, operationally identified matrix algebras, with access to coherences. This is a physical assumption in the presence of gravitational constraints. A material carrier may contribute to the field even when its logical label is protected.

Fix the preparation convention, including any required dressing, apparatus reset and incoming field data. Fix the protocol, elapsed time, reference frames and trace-preserving decoder. Remove the known free evolution of $R$. Include every trial. Require that any two preparations of the same logical density matrix give the same output probabilities and that classical randomization acts affinely. If joint tomography yields normalized positive outputs on **all** states of $AR$, these conditions give one complex-linear positive trace-preserving (TP) map $G:M_{16}\to M_{16}$. Indeed, extend by scaling to the positive cone, where affinity implies additivity, then by differences and complex linearity. A controller which retains the mixture label and rotates the register according to it can violate this premise. Section 6 treats a smaller preparation domain.

### Return, calibration and joint prediction

$$
\Phi(a)=\operatorname{Tr}_R G(a\otimes I/4),\qquad
 e=1-\mathbb E_P\operatorname{Tr}[(I\otimes P)G(I/4\otimes P)].
$$

For a path map $\Lambda$, define its error and the best channel fit by

$$
D_\Lambda(G)=\sup_{\rho\in{\cal S}(AR)}
 \tfrac12\|G(\rho)-(\Lambda\otimes{\rm id})(\rho)\|_1,\qquad
 D(G)=\min_{\Lambda\ {\rm CPTP}(A)}D_\Lambda(G).
$$

The path calibration $\Phi$ uses the apparatus **with the carrier present**. Write $\|\cdot\|_1$ for the full trace norm and $\|\cdot\|$ for the operator norm. A half trace distance is the largest change of one event probability between states. Choose one completely positive TP (CPTP) path channel before maximizing over inputs, including entangled ones. There is no additional reference in $D$. Convexity allows pure maximizing inputs. The quantity $D_\Phi$ uses the fixed calibration even when its formal extension fails positivity. In that case it need not have the same probability interpretation.

The test is exactly Qingyun Qian's [PCR-7123, sharp §§1–3](https://github.com/QingyunQian/OpenProblemHunter/blob/0a589b35147fa774e561c0b1227a1a2700e56f02/problems/PC-015024-solution/sharp.md). Take the 20 equiprobable joint eigenprojectors of the Pauli triples

$$
(XI,IX,XX),\ (YI,IY,YY),\ (ZI,IZ,ZZ),\ (XY,YZ,ZX),\ (YX,ZY,XZ).
$$

In each commuting triple the first two operators multiply to the third with sign $+$ in the first three bases and $-$ in **both** mixed bases. In particular $XY\cdot YZ=-ZX$ and $YX\cdot ZY=-XZ$ in two-site notation. The rank-one projectors have coefficients $(1,s,t,\pm st)/4$ for independent signs $s,t$. Averaging kills cross terms. Every nonidentity Pauli occurs once, so $\sum_Q Q\otimes Q=4\,\mathrm{Swap}$ gives

$$
\mathbb E P=I/4,\qquad \mathbb E P^{\otimes 2}=(I+\mathrm{Swap})/20.
$$

The mean failure $e$ thus agrees with the uniform pure-state average. Rotating a basis in a proof leaves this quadratic mean invariant.

### Results at a return budget

Let $F_+(\varepsilon)$ and $F_{\rm cp}(\varepsilon)$ maximize $D$ at $e\le\varepsilon$ over positive TP and CPTP joint rules, respectively. All extrema exist. The maps are bounded on a spanning set of density matrices, the conditions are closed and the objective is continuous in finite dimension. A unit value means that for some rule each channel can be perfectly distinguished on a suitable input. It makes no prediction of failure on every trial.

**Theorem 1 (joint channels, sharp).** For $0\le\varepsilon\le1$,

$$
F_{\rm cp}(\varepsilon)=f(\varepsilon)=
 \begin{cases}
 \sqrt{1-(4\sqrt{1-5\varepsilon}-3)^2},&0\le\varepsilon\le7/80,\\
 1,&7/80\le\varepsilon\le1 .
 \end{cases}                                                     \tag{1}
$$

The same optimum holds with the joint half diamond distance for **channels**, allowing an extra idle system. For the specific mixed-reference calibration, $D_\Phi(G)\le\min(1,\sqrt{20e}+5e/2)$ in this class.

**Theorem 2 (positive TP rules).** The following finite bound holds for every budget in $[0,1]$.

$$
f(\varepsilon)\le F_+(\varepsilon)
 \le\min\{1,\sqrt{150\varepsilon}+85\varepsilon/2\}.              \tag{2}
$$

The first unit value is earlier than in (1). More precisely,

$$
\begin{aligned}
 F_+(\varepsilon)=1 &\iff \varepsilon\ge 1/12,\\
 F_+(\varepsilon)&\le\sqrt{1-(1-12\varepsilon)^2/16}
                 &&(0\le\varepsilon\le1/12).
\end{aligned} \tag{2a}
$$

Write $a=4\sqrt{1-5\varepsilon}-3$ and $d=\sqrt{1-a^2}=f(\varepsilon)$ on the first branch of (1). Define $a_*\in(0,1)$ and $\varepsilon_*$ by

$$
a_*(3+a_*)^2=1+\sqrt{1-a_*^2},\qquad
\varepsilon_*=\frac{16-(3+a_*)^2}{80}\simeq 0.072466624298157168 .
$$

Then

$$
F_+(\varepsilon)> f(\varepsilon)
 \quad\text{for }\varepsilon_*<\varepsilon<7/80. \tag{2b}
$$

For example $F_+(61/800)>0.99>f(61/800)$, with a CPTP calibration for the separating rule. Section 3 gives both sides of (2a), proves (2b) and identifies exactly what is sharp about the lower endpoint for one witness. The general curve for $0<\varepsilon<1/12$ and the onset of a possible earlier separation remain open.

**Two further results.** Theorem 3 in §4 gives equality with (1) for decomposable rules on the initial interval (6f). Theorem 4 in §5 bounds the small-error limsup in the unrestricted positive class. Its upper constant $\sqrt{55/2}$ is an asymptotic guarantee. Equation (2) remains a separate finite estimate.

**Two routes to CP.** At zero defect a common affine law with normalized positive outputs on the preparations in §6 forces the identity extension there. The admissible normalized maximally entangled probe then certifies CP (§6). A prescribed quantum model can already give CP through a common environment, controlled evolution and fixed quantum decoding at nonzero defect (§7). Our example uses conserved sources and one incoming radiative vacuum. In synchronous echo both directed path–sign responses for each path and the two mixed vacuum covariances vanish. The long paths still interact. With unchanged labels, an idle second bit and the factorized records specified below, the residual sign dephasing gives $D=5e/4$. The field bound (16b) applies to both routes. The two lower limits (16d) survive imperfect records. Equation (17) gives the observable changes when the sign is ignored.

### Relation to the calibrated-map problem

Qian proves $\min_\Lambda\|\Phi-\Lambda\|_\diamond\le\min(5e,3)$, sharply, and $G=\Phi\otimes{\rm id}$ at zero failure. Here the diamond norm is full. We use that theorem for the last repair in (2). The reference averaging in its proof preserves $e,\Phi$ but can erase a coherent error of the actual joint rule. For example, the channel attaining (1) has a CPTP $\Phi$ at every angle. Its distance in Qian's problem is zero.
In [PCR-7123, proof §2](https://github.com/QingyunQian/OpenProblemHunter/blob/0a589b35147fa774e561c0b1227a1a2700e56f02/problems/PC-015024-solution/proof.md), a *per-test* failure bound $x$ on a different $28\times28$ list and calibration error $\eta$ give full-norm error $9(2\sqrt{x}+x)+\eta$ on each tested pair and seven times this on the normalized Choi input. Indeed even a loose uniform square-root upper bound here is implicit in prior tools. For any path state $a$, failure at $a$ averages at most $4e$ by order. Rotate the 20-point design so it contains any desired reference vector. The mean is invariant and failures are nonnegative, so each failure is at most $80e$. Use Qian's product bound in the Schmidt bases of any pure joint state with $\eta=0$. Expanding both quadratures of its coherences costs at most $1+4\sum_{i<j}s_i s_j\le7$ in absolute coefficients for Schmidt amplitudes $s_i$. One can then use the same path repair for all inputs. We make no priority claim for this order argument. Section 2 gives a sharp channel optimization and a different direct positive-map estimate.

## 2. A joint channel and a finite bound from positivity

### 2.1 Proof of Theorem 1

Use a Stinespring isometry $V:A\otimes R\to (A\otimes E)\otimes R$ and put $W=\operatorname{Tr}_R V/4:A\to A\otimes E$ (sum the matching $R$ blocks). This is a contraction. Write $V=W\otimes I+L$, so $\operatorname{Tr}_R L=0$. With $\|\cdot\|_2$ the Hilbert–Schmidt norm,

$$
1-e=\tfrac14\mathbb E_u\|\langle u|V|u\rangle_R\|_2^2
     =\frac{16+16\|W\|_2^2}{80},\quad
 \sum_{j=1}^4(1-s_j^2)=5e,\quad \|L\|_2^2=20e,                 \tag{3}
$$

where $s_j$ are the singular values of $W$. The two contractions of the second moment give $\|V\|_2^2=16$ and $\|\operatorname{Tr}_R V\|_2^2$. This uses the maximally mixed path input essentially.

Choose an isometric polar factor $U$ of $W$, extending on a kernel if needed. Use the one channel obtained by tracing $E$ after $U$. Then

$$
\|V-U\otimes I\|_2^2=8\sum_j(1-s_j).
$$

For $5e\le1$, $\sum_j(1-s_j)\le1-\sqrt{1-5e}$, since $x\mapsto 1-\sqrt{1-x}$ has increasing derivative and is zero at zero, so merging nonnegative arguments of sum at most one only increases the sum of values. On **every** unit vector the real overlap of the two dilations is at least $1-\|V-U\otimes I\|^2/2\ge4\sqrt{1-5e}-3$. Tensoring with an idle space preserves the operator norm. Up to $7/80$ the lower bound is nonnegative. Pure-state trace distance, contraction under partial trace and convexity prove the upper half of (1). Beyond it use the unit cap.

For the specified $\Phi$, the cross terms vanish on averaging the reference and tracing it. Thus $\Phi$ is the sum of the subchannel from $W$ and a CP remainder with effect $I-W^\dagger W$ of trace $5e$. On a unit input comparing $V$ with $W\otimes I$ costs at most $\|L\|\le\sqrt{20e}$ in half norm by expanding the two outer products once on each side. Adding the remainder costs at most $5e/2$. This is a separate calibration guarantee.

For clarity, the stabilized comparison here is $\min_\Lambda\|G-\Lambda\otimes{\rm id}_R\|_\diamond/2$. For a difference of channels the diamond norm maximizes the full output trace norm on states with an idle copy of the input. The overlap proof covers this case directly.

#### An attaining channel and one measurement against all competitors

Start with $V_0|a,r\rangle=|0,a,r\rangle_{AER}$. Change just the image of $|0,0\rangle$ to

$$
c|0,0,0\rangle+s|1,0,1\rangle,\qquad 0\le c\le1,\quad s=\sqrt{1-c^2}.
$$

The second term uses an unoccupied output path, so columns remain orthonormal. The singular values of $W$ are $(3+c)/4,1,1,1$. This gives $e=[1-((3+c)/4)^2]/5$. On this input the actual output is the pure vector $cu+sv$ with $u=|0,0\rangle_{AR},v=|1,1\rangle_{AR}$. Every candidate returns a state supported on $A\otimes|0\rangle_R$. For $s>0$ take the positive eigenprojector of $|cu+sv\rangle\langle cu+sv|-|u\rangle\langle u|$ on the displayed plane. Its expectation on that whole supported face is at most its expectation on $u$ since its compression is a nonnegative multiple of $|u\rangle\langle u|$. The actual excess is at least the positive eigenvalue $s$. This joint effect, unlike a simple perpendicular-return test of probability $s^2$, pays the full amplitude. The upper bound matches. At $s=0$ the ideal channel suffices. At $s=1$ the same example works for every larger error **budget**. This is a channel construction, with no claim that gravity resets paths.

### 2.2 Proof of the finite estimate (2)

Let $T=G^*$, a positive unital map. Below $Q$ is one of the 16 Hermitian two-qubit Paulis on $R$, with the path identity implicit. Write $J_Q X=(QX+XQ)/2$. The positive square defect

$$
S_Q=2I-QT(Q)-T(Q)Q
     = I-T(Q)^2+(T(Q)-Q)^2\ \ge0
$$

is measurable in aggregate. Put $t_Q=\operatorname{Tr}(QT(Q))/16$. Expanding the projectors within each triple gives

$$
1-e=\tfrac14(1+\tfrac15\sum_{Q\ne I}t_Q),\quad
 \sum_Q(1-t_Q)=20e,\qquad
 \sum_Q\operatorname{Tr} S_Q=640e.                            \tag{4}
$$

This avoids a channel assumption even on $R$.

For any self-adjoint contraction $X$,

$$
\|D_Q(X)\|\le\sqrt{\operatorname{Tr}S_Q},\qquad
 D_Q(X)=T(J_Q X)-J_Q T(X).                                       \tag{5}
$$

Indeed $T(Y^2)\ge T(Y)^2$ for self-adjoint $Y$. Diagonalize $Y$, dilate its positive normalized images of the spectral projections by the isometry stacking their positive square roots, and compress the square. For any unit vector use its expectation $\langle\cdot\rangle$ in this inequality with $Y$ a real linear combination of $Q,X$. The quadratic discriminant yields

$$
|\langle T(J_Q X)-J_{T(Q)}T(X)\rangle|
 \le\sqrt{\langle I-T(Q)^2\rangle(1-\langle T(X)^2\rangle)}.
$$

The remaining change of Jordan multiplier costs at most
$\sqrt{\langle(T(Q)-Q)^2\rangle\langle T(X)^2\rangle}$.
Two-dimensional Cauchy–Schwarz bounds the sum by $\sqrt{\langle S_Q\rangle}$. No operator Schwarz inequality on non-Hermitian inputs was used.

Since $QXQ=2J_Q^2X-X$,

$$
T(QXQ)-QT(X)Q=2D_Q(J_QX)+2J_QD_Q(X).
$$

Let $G_p$ be the equal average of input and output conjugations of $G$ by the **same Pauli**. Dualize (5), using Hermitian contractions to evaluate trace norms. On each state the half distance to $G_p$ is at most

$$
\frac{2}{16}\sum_{Q\ne I}\sqrt{\operatorname{Tr}S_Q}
 \le\frac{2}{16}\sqrt{15\cdot640 e}=\sqrt{150e}.              \tag{6}
$$

This twirl still has 15 separate diagonal blocks. Pauli sign orthogonality gives $G_p(a\otimes Q)=\Phi_Q(a)\otimes Q$, $\Phi_I=\Phi$, with $\Phi_Q(a)=\operatorname{Tr}_R[QG(a\otimes Q)]/4$. For each nontrivial $Q$ the map $B_Q=\Phi-\Phi_Q$ is positive. For $a\ge0$ use the positive input $a\otimes(I+Q)$ in $G_p$ and compress to a minus eigenvector. The effect $H_Q=B_Q^*(I)$ has trace $4(1-t_Q)$. In the expansion $\rho=\tfrac14\sum_Q a_Q\otimes Q$, $a_Q=\operatorname{Tr}_R[Q\rho]$ satisfies $-\rho_A\le a_Q\le\rho_A$. Consequently

$$
\|B_Q(a_Q)\|_1\le\operatorname{Tr}H_Q\rho_A\le\operatorname{Tr}H_Q .
$$

For the first inequality test the positive and negative spectral spaces against the two order bounds. As $\|Q\|_1=4$ on $R$, the full norm between $G_p(\rho)$ and $(\Phi\otimes{\rm id})(\rho)$ is at most $80e$. Finally take a single channel from Qian's sharp theorem, adding at most $5e/2$ in half norm. The lower side follows by inclusion of the channel class. This proves (2). The bound before that repair is $\sqrt{150e}+40e$ in half norm against the calibrated linear rule, even if its formal extension is unphysical. The twirls used for the estimates are mathematical averages. The joint error refers to the original experiment.

### 2.3 Why the repair costs only order e

Here are the ingredients from [Qian, sharp (2)–(8)](https://github.com/QingyunQian/OpenProblemHunter/blob/0a589b35147fa774e561c0b1227a1a2700e56f02/problems/PC-015024-solution/sharp.md). The full reference Clifford average permutes the fifteen nontrivial blocks of §2.2 transitively, producing

$$
G_0(a\otimes b)=\Phi(a)\otimes b-B(a)\otimes(4b-\operatorname{Tr}(b)I).
$$

Perpendicular compression on pure reference inputs gives $B\ge0$ as a map. Put $H=B^*(I)$ and $\alpha=\operatorname{Tr}H/4=e/3$. For $|\Omega\rangle=\sum_i|ii\rangle/2$ let $\Omega$ denote its projector. Write a pure test as $|\chi\rangle=(X\otimes I)|\Omega\rangle=(I\otimes X^T)|\Omega\rangle$, and let $b=\operatorname{Tr}(HXX^\dagger)/4$ in this paragraph.

For $C=uv^\dagger$ from a uniform ordered pair of distinct vectors within a random design basis, subtract the diagonal pairs using the design moment to get $4\Omega-I\otimes I/4=15\mathbb E(C\otimes\bar C)$. A positive map satisfies $\|B(uv^\dagger)\|_1\le\sqrt{h(u)h(v)}$ with $h(u)=u^\dagger H u$. Apply scalar Cauchy–Schwarz to its diagonal functionals in a unitary trace-duality basis and sum. Applying the pair identity with $X$ on the input side gives
$\|(\Phi\otimes{\rm id})(\chi)-G_0(\chi)\|_1\le15b$ by arithmetic means. With $X^T$ on the output reference side, compare instead with the filtered positive $G_0(\Omega)$ of trace $1-4b+4\alpha$. The difference costs at most $15\mathbb E[h(u)\,u^\dagger XX^\dagger u]=3(4\alpha+b)$ by the second moment. Thus the output norm is at most $\min(1+15b,1+16\alpha-b)\le1+5e$. It is also at most four by Schmidt expansion and the same positive-map inequality for $\Phi$.

For a Hermiticity-preserving TP map the full diamond norm is the maximal output norm on such tests. Its optimal signed decomposition as $(1+s)\Lambda_+-s\Lambda_-$ into channels has $1+2s=\|\Phi\|_\diamond$ by [Regula, Takagi and Gu, (14)–(15), Theorem 3](https://arxiv.org/pdf/2102.07773v3). Comparing with $\Lambda_+$ and using the reverse triangle inequality proves the calibration bound used in §2.2. Only the repair uses this averaged rule.

## 3. Unit error for a positive rule

### 3.1 A necessary return budget

For any orthonormal path basis $i$ define $N_i(b)=\operatorname{Tr}_A G(|i\rangle\langle i|\otimes b)$. These are positive TP maps. Write $E_{jk}=|j\rangle\langle k|$ and

$$
S_i=\sum_{j,k}\langle j|N_i(E_{jk})|k\rangle,\qquad
 80e=\sum_i(16-S_i).                                           \tag{6a}
$$

Indeed the two contractions of the design give $(4+S_i)/20$ for the survival on path $i$. Each $16-S_i$ is nonnegative.

**Lemma 1 (one marked reference vector).** Mark vector 0 in any basis, put $N=N_i$, $p_{j|k}=\langle j|N(E_{kk})|j\rangle$, $r_j=\sqrt{p_{j|j}}$, $r=r_0$. Then

$$
S_i\le (3+r)^2+(1-r^2)/3 \le 16-\tfrac{20}3(1-r).            \tag{6b}
$$

To see this, average $N$ over diagonal phase conjugations with inverse on output. This preserves $p$ and each summand of $S_i$. It is used only to prove a scalar inequality. By the distinct phase characters the averaged off-diagonal $E_{jk}$ maps to $z_{jk}E_{jk}$, and the diagonals map to diagonals. Positivity on the superposition with amplitudes $\sqrt{x},\sqrt y$ gives

$$
|z_{jk}|^2xy\le(p_{j|j}x+p_{j|k}y)(p_{k|j}x+p_{k|k}y).
$$

Taking the infimum over $x/y>0$ gives $|z_{jk}|\le r_j r_k+\sqrt{p_{j|k}p_{k|j}}$, also for zero entries by a limit.

This pair inequality is the diagonal-unitary-covariant case of **Satvik Singh and Ion Nechita, *Diagonal unitary and orthogonal symmetries in quantum theory*, Quantum 5, 519 (2021), [Proposition 6.7, p. 31](https://quantum-journal.org/papers/q-2021-08-09-519/pdf/#page=31)** ([DOI](https://doi.org/10.22331/q-2021-08-09-519)). In their (37)–(38) convention for the reference map use $A_{ij}=p_{i|j}$ (output row, input column), $B_{ij}=z_{ij}$ and $C_{ij}=0$ off the diagonal, with the three diagonals equal. The condition bounds $|B_{ij}|+|C_{ij}|$. The four-level summation and the joint-input comparison below require additional arguments.

Put $b=\sum_{j>0}p_{0|j}$ and $u=\sum_{j,k>0,\ j\ne k}p_{j|k}$. The reverse terms involving 0 cost at most $2\sqrt{(1-r^2)b}$ by Cauchy, the others at most $u$ by arithmetic means. Hence

$$
S_i\le (r+\sqrt{9-3b-3u})^2+u+2\sqrt{(1-r^2)b}
 \le(3+r)^2-3b+2\sqrt{(1-r^2)b}.
$$

Maximize the last two terms by completing the square and take the chord of the resulting convex quadratic in $r$. This proves (6b). Dropping the reverse terms without justification would lose the separation.

**Lemma 2 (one comparison for all inputs).** Take $\Lambda_0(a)=I\,\operatorname{Tr}a/4$. For an arbitrary pure input let $x=\sum_{i=1}^k s_i|i i\rangle$ be a Schmidt decomposition, $s_i>0$, $\sum s_i^2=1$. Denote the output by $\omega$, and let $\beta_j$ be its reference probabilities. Compress $G^*(I\otimes E_{jj})$ to the span of the $k$ diagonal input vectors, obtaining matrices $B_j$ with $\sum_{j\le k}B_j\le I$ and $s^\dagger B_j s=\beta_j$. Mark vector $i$ on path $i$ in Lemma 1. The marked amplitudes $r^{(i)}=\|B_i^{1/2}e_i\|$ satisfy

$$
\sum_{i\le k}(1-r^{(i)})\le12e .
$$

Make a $k\times k$ matrix $C$ whose row $i$ is $u_i^\dagger B_i^{1/2}$ with $u_i=B_i^{1/2}e_i/r^{(i)}$ or zero if the denominator vanishes. Indeed $\|Cz\|^2\le\sum_i z^\dagger B_i z\le\|z\|^2$, so $I-(C+C^\dagger)/2\ge0$. Since $C_{ii}=r^{(i)}$, this positive defect has trace at most $12e$, which bounds its operator norm. Thus

$$
1-12e\le\mathrm{Re}\,s^\dagger Cs\le \sum_{i\le k}s_i\sqrt{\beta_i},\qquad
 \operatorname{Tr}[\omega(I/4\otimes\rho_R)]
 =\tfrac14\sum_i s_i^2\beta_i\ge (1-12e)^2/(4k)
$$

for $e\le1/12$, where $\rho_R=\operatorname{Tr}_A|x\rangle\langle x|$. For two states their half trace distance is at most $\sqrt{1-\operatorname{Tr}\omega\tau}$ by decomposing both spectrally, using the pure-state formula and concavity. Apply this with $\tau=I/4\otimes\rho_R$. This proves (2a) uniformly in Schmidt coefficients. Only the proof basis depended on $x$.

### 3.2 A witness against every path channel

Measure the input path in a fixed basis. On paths 1 through 3 output path 0 and keep $R$. On path 0, with input reference block $b$, use

$$
K b K^\dagger+\sum_{j=1}^3 L_j b^T L_j^\dagger,\quad
 K|0\rangle=c|00\rangle+\sqrt{1-m-c^2}|11\rangle,\quad
 K|j\rangle=\sqrt{1-q}|0j\rangle,\quad
 L_j=\sqrt{m/3}|2j\rangle\langle0|+\sqrt q\,|20\rangle\langle j|.
$$

Here $0\le q,m\le1$, $0\le c\le\sqrt{1-m}$. All diagonal input blocks of every joint state are positive. Transposition preserves that positivity. The effects $K^\dagger K+\sum_j(L_j^\dagger L_j)^T$ sum to $I$. Thus this linear rule is positive TP on the full algebra. The transposed part can equivalently project the 0 path **after global transposition**.

The path measurement discards coherences. For each outcome $i$, the calibrated output is the fixed path state $\sigma_i$ obtained by feeding that branch $I_R/4$ and tracing out $R$. Hence $\Phi(a)=\sum_i a_{ii}\sigma_i$ is CPTP for this entire family. Transposition is used to test the logical consequences of positivity. We propose no gravitational dynamics that implements it.

The three idle scores are 16. In the active score the direct diagonal amplitudes add before squaring and each reverse pair gives $2\sqrt{mq/3}$. Thus

$$
S_0=(c+3\sqrt{1-q})^2+2\sqrt{3mq},\qquad e=(16-S_0)/80.          \tag{6c}
$$

For the input $|00\rangle$, set $u=|00\rangle$, $v=|11\rangle$, $w=K|0\rangle$. Against $uu^\dagger$ the plane difference $ww^\dagger-uu^\dagger$ has trace $-m$ and determinant $-(1-m-c^2)$. The disjoint transpose block adds positive mass $m$. Take the positive spectral projector of the whole difference. Its compression to $A\otimes|0\rangle$ is a nonnegative multiple of $uu^\dagger$. Every candidate $\Lambda$ returns a state on that face and hence has expectation at most the value on $u$. This proves simultaneously

$$
D\ge \frac{m+\sqrt{(2-m)^2-4c^2}}2 .                          \tag{6d}
$$

This remains true at zero determinant. With $m=1,c=0,q=1/27$ the score is $28/3$, $e=1/12$ and $D=1$. Together with §3.1 and the unit cap this proves the exact threshold. At that budget $f=\sqrt{1-(\sqrt{28/3}-3)^2}<1$.

For an example strictly below the threshold take $m=1/2$, $c=61/500$, $q=1/60$. Equation (6c) gives $0.076162673308596980<e<0.076162673308596981<61/800$. Since $c^2<(1-0.99)(1+0.99-m)$, (6d) gives $D>0.99$. At budget $61/800$, $4\sqrt{1-5\varepsilon}-3>\sqrt{1-0.99^2}$, so $f<0.99$. The [bounds program](bounds.py) certifies these comparisons using integer square roots and separately sums the 20 survival probabilities.

For the direct check, write $x_j=P_{jj}$. On the active branch the probability of return equals

$$
(c x_0+\sqrt{1-q}(1-x_0))^2+(1-m-c^2)x_0x_1+
 (\sqrt{m/3}+\sqrt q)^2 x_0(1-x_0).
$$

The two amplitudes in each transposed term have the same phase, that of the conjugate product of the two input components. Taking the design mean yields $(4+S_0)/20$. The other three branches return with certainty.

### 3.3 The strict interval

To prove (2b) fix $0<\varepsilon<7/80$ and use the $a,d$ in §1. Set

$$
c^2=(1-d)(1+d-m),\qquad q=m/[3(3+a)^2],\qquad 0\le m\le d .
$$

Then $1-m-c^2=d(d-m)$ and (6d) gives $d$. At $m=0$ the score is $(3+a)^2$. Its right derivative along these parameters is

$$
1/(3+a)-(3+a)(1-d)/a .
$$

It is positive precisely when $a(3+a)^2<1+d$, using $a^2=1-d^2$. The left side increases strictly in $a$ and the right decreases, giving the stated root. With strict inequality, a sufficiently small $0<m<d$ gives a strict score surplus. Decrease $c$ slightly at that fixed $m,q$ to retain $e<\varepsilon$ and make (6d) strictly larger than $d$. This argument is pointwise and does not take a uniform small-$m$ limit at the endpoints. The end values of $a(3+a)^2-1-\sqrt{1-a^2}$ are $-2$ and $15$. Since $a$ decreases with the budget, this proves precisely the claimed sufficient interval. At $7/80$ both envelopes equal one.

**Corollary 1 (scope of this witness).** For $0<\varepsilon<7/80$, there exist admissible $m,c,q$ with $e\le\varepsilon$ for which the **right side** of (6d) exceeds $d$ if and only if $\varepsilon>\varepsilon_*$. The converse was proposed in the second AI review by Sol and rederived for this text. It warrants independent checking along with the construction.

For necessity let that right side be $L>d$. If $m\le d$, squaring against $2d-m>0$ gives $c^2<a^2-(1-d)m$. If $m>d$, feasibility gives $c^2\le1-m$ and the difference between $a^2-(1-d)m$ and $1-m$ is $d(m-d)>0$. Thus the strict bound holds throughout. Applying $2c\sqrt{1-q}\le c^2/a+a(1-q)$, then completing a square in $\sqrt q$, gives

$$
\begin{aligned}
S_0 &< (3+a)^2-\frac{(3+a)(1-d)}{a}m-3(3+a)q+2\sqrt{3mq}\\
    &\le (3+a)^2+m\left[\frac1{3+a}-\frac{(3+a)(1-d)}a\right].
\end{aligned} \tag{6e}
$$

A nonpositive bracket in (6e) contradicts $S_0\ge16-80\varepsilon=(3+a)^2$, even at the root where the bracket is zero. A positive bracket suffices by the construction above. Zero budget gives zero error by (2). On the unit plateau a strict excess is impossible. The converse leaves other inputs, effects and rules unrestricted. In particular it does not locate the first separation of the true envelopes.

## 4. An initial interval for decomposable rules

**Theorem 3.** For positive TP rules admitting the decomposition below, $F_{\rm dec}(\varepsilon)=f(\varepsilon)$ whenever $0\le\varepsilon<7/80$ and

$$
3(1-d)\ge ad . \tag{6f}
$$

This interval includes its right endpoint, approximately $0.044670676163787418$. The transposition acts on the entire joint input in a fixed product basis. The separating rules of §3 are themselves decomposable.

Suppose $G=C+L\circ T_{AR}$ with $C,L$ completely positive. Neither summand needs to preserve trace. On the increasing branch let $d<1$ and $3(1-d)\ge ad$. Since $d=0$ is immediate by (2), one can equivalently take $0<d<1$ with $3\sqrt{1-d}\ge d\sqrt{1+d}$. This implies $d<9/10$ by monotonicity, including the equality case of (6f).

Use the Kraus stack $V$ of $C$, a contraction by TP of the sum, and $W=\operatorname{Tr}_R V/4$ as in §2.1 (matching reference blocks). The direct part contributes $16\|W\|_2^2$ to the total score $\sum_i S_i$ in (6a), using the transpose basis, where $\|\cdot\|_2$ is Hilbert–Schmidt norm. The transpose part contributes at most $h=\operatorname{Tr}(I-V^\dagger V)$ since each reference block $M$ of each Kraus operator of $L$, at fixed input and output path, contributes $\sum_{jk} M_{jk}\overline{M_{kj}}\le\|M\|_2^2$. Also $16\|W\|_2^2\le4\|V\|_2^2$. Hence

$$
3h\le80e,\qquad 16\|W\|_2^2\ge64-80\varepsilon-h.
$$

In particular $h\le7/3$, $(3+a)^2-h\ge9-7/3>1$, and the squared singular deficits of $W$ sum to at most $(80\varepsilon+h)/16<1$. Use the isometric polar factor $U$ of $W$ and the same channel from $U$ for every input. Concentrating the deficits as in §2.1 gives

$$
\mathrm{Re}\operatorname{Tr}[(U\otimes I)^\dagger V]
 =4\|W\|_1\ge12+\sqrt{(3+a)^2-h}.
$$

For unit $x$ put $m=1-\|Vx\|^2$, $z=h-m$. On the other 15 columns of an orthonormal completion the summed real overlap is at most $15-z/2$ by $\sqrt{1-t}\le1-t/2$. Consequently

$$
\mathrm{Re}\langle(U\otimes I)x,Vx\rangle
 \ge \sqrt{(3+a)^2-m-z}-3+z/2
 \ge \sqrt{(3+a)^2-m}-3.
$$

The last expression is positive for $0\le m\le1$ since $a>\sqrt{0.19}$. Its square is at least $a^2-(1-d)m$ since

$$
[\sqrt{(3+a)^2-m}-3]^2-a^2+(1-d)m
 =m\left(\frac{6}{3+a+\sqrt{(3+a)^2-m}}-d\right)\ge0
$$

by $3\ge d(3+a)$. In fact $m\le d$, since the squared overlap is at most $1-m$, yielding $d(m-d)\le0$. The half norm of the difference of the two outer products before tracing the environment is $\tfrac12\sqrt{(2-m)^2-4|\langle(U\otimes I)x,Vx\rangle|^2}$. Tracing and then adding the positive transpose output costs at most this plus $m/2$, hence at most $d$. The lower bound is the attaining CPTP channel of §2.1 (also §3.2 with $m=q=0$). This proves the restricted equality. A violation in this range requires an indecomposable positive map.

The comparison works for mixed inputs by convexity. Squaring the nonnegative sides of the equivalent condition $3\sqrt{1-d}\ge d\sqrt{1+d}$ justifies the endpoint bisection in [bounds.py](bounds.py).

## 5. The small-error limit superior

**Theorem 4.** For all positive TP rules in §1,

$$
\sqrt{20}\le\liminf_{\varepsilon\downarrow0}F_+(\varepsilon)/\sqrt\varepsilon
 \le\limsup_{\varepsilon\downarrow0}F_+(\varepsilon)/\sqrt\varepsilon
 \le\sqrt{55/2}.                                                \tag{6g}
$$

For the single repaired comparison specified below the limsup is bounded by $\sqrt{20}$ along pure test sequences converging to Schmidt rank at most three. We make no claim of optimality of the general upper constant or of existence of the limit.

Here is a separate argument for (6g). The key point is that one can probe three path columns at a time by perturbing a bra at a zero of a positive form. We never take a square root of the Choi matrix of $G$.

### 5.1 Forms and limits

For a Hermiticity-preserving map $M$ use the polarized form

$$
J_M(Z,W)=\sum_{o,i,p,j}\overline{Z_{pj}}\,W_{oi}\,[M(E_{ij})]_{op}.
$$

The indices $o,p$ are outputs, $i,j$ are inputs. This is Hermitian and conjugate-linear in its first argument. Thus at $Z=\bar y x^T$ this is $\langle y|M(xx^\dagger)|y\rangle$. Index $Z$ as a path matrix of reference blocks. Put $T Z=\operatorname{Tr}_R Z$, $\iota U=U\otimes I/4$, $Z^\circ=Z-\iota T Z$. For $M=\Lambda\otimes{\rm id}$ the form is just $J_\Lambda(T Z,T Z)$. A path Kraus stack with environment vectors $v_{ba}$ represents this as $\|\sum_{ba}v_{ba}(T Z)_{ba}\|^2$.

Take any sequence $G_n$ with $t_n=\sqrt{e_n}>0$ tending to zero. Pass to subsequences throughout. Section 2.2 (before the final repair) bounds $D_{\Phi_n}$ by $\sqrt{150}\,t_n+40t_n^2$ using Kadison's inequality on self-adjoint elements, a Pauli average and order. The state supremum controls all matrix entries by polarization. Therefore

$$
\Phi_n\longrightarrow\Lambda,\qquad
 \Delta_n=(G_n-\Phi_n\otimes{\rm id})/t_n\longrightarrow\Delta .
$$

$\Lambda$ is CPTP since $\Lambda\otimes{\rm id}_4$ is positive, by the Choi test. Section 2.3 also gives a single CPTP repair of $\Phi_n$ at cost $\le5t_n^2/2$ in our metric. It is enough to bound the limiting half norm of $\Delta$ on pure states.

**Transverse block.** For unit $r\perp s$ and arbitrary unit path vectors $a,b$ put $Z_0=\overline{b\otimes s}(a\otimes r)^T$. The nonnegative numbers $J_{G_n}(Z_0,Z_0)$ have mean $e_n/12$ for independent uniform path vectors and a uniform ordered orthogonal pair. Indeed summing over four output paths and three perpendicular directions gives failure. In finite dimension the integral of the absolute value is a norm on the space of these continuous restricted functions (full support). Hence $J_{\Delta}(Z_0,Z_0)=0$ and after passage to a subsequence

$$
J_{G_n}(Z_0,Z_0)/t_n^2 \longrightarrow \ell(a,b;r,s)
$$

uniformly. More generally the whole restriction of $J_{G_n}/t_n^2$ to the subspace $T Z=0$ converges after extraction. We give the injectivity argument because a diagonal test on a nonlinear set does not automatically imply polarization.

The reference matrices in these tests are $w r^T$, $w^T r=0$, with $w=\bar s$. Remove normalizations by homogeneity. On the chart $r_1\ne0$ take $r,w_2,w_3,w_4$ free and set $w_1=-\sum_{i>1}w_i r_i/r_1$. Multiply the path–reference tensor by $r_1$ to make it polynomial in the free complex variables and the independent path coordinates $a,\bar b$. A zero diagonal of a Hermitian form on this chart is a polynomial identity in these variables and their conjugates. They may be treated as independent indeterminates by the invertible change from real and imaginary parts. Thus the form vanishes between **any two** chart tensors. Their span is the whole kernel of $T$. Indeed the chart is dense in the incidence set for nonzero $r$ (perturb $r$ and solve for a component of $w$ with nonzero coefficient), off-diagonal units and diagonal differences lie in the span of traceless rank-one matrices, and path tensors span all path matrices. For example, $(e_i+e_j)(e_i-e_j)^T$ differs from a diagonal difference by off-diagonal units. This proves injectivity and the asserted boundedness by equivalence of norms.

Consequently $J_\Delta$ vanishes on the transverse block. It also vanishes on pairs $\iota U,\iota U'$ since $\Delta$ has zero mixed-reference calibration. In detail the calibration form is $1/4$ times the sum over an orthonormal reference matrix basis of $J_\Delta(U\otimes F,U'\otimes F)$. Only $F=I/2$ can contribute. Thus only the cross form

$$
B(U,Z)=J_\Delta(\iota U,Z^\circ)
$$

and its adjoint remain.

In particular the transverse limit $Q_\perp=\lim J_{G_n}|_{\ker T\times\ker T}/t_n^2$ is a Hermitian form. We use its nonnegativity only on the tests allowed by positivity. No positivity on general matrices in $\ker T$ is required.

### 5.2 Three path columns

Fix orthonormal input and output path coordinates. For a three-dimensional input coordinate space $H$ and $a$ one of its basis vectors, let $U$ range over path matrices supported on input columns in $H$. Write $V(U)=\sum_{i\in H}\sum_b v_{bi}U_{bi}$, where the output index $b$ runs over **all** four rows and only $i$ is restricted. These $v$ come from $\Lambda$ alone. The local form $B$ of §5 is unrelated to the map used for calibration in §2.3. For any output basis vector $b$ we claim

$$
|B(U,Z_0)|^2\le\|V(U)\|^2\,\ell(a,b;r,s).                       \tag{6h}
$$

First replace $a\otimes r$ by a vector $x$ of Schmidt rank three in $H\otimes s^\perp$, keeping $y=b\otimes s$. Write $Z_x=\bar y x^T$. For any $U$ as above choose a bra variation $y'$ with $T(\overline{y'} x^T)=U$. This is possible row by row because the three reference vectors of $x$ are independent. Put $Z'=\overline{y'}x^T$. Positivity for $Z_x+t_n z Z'$ for all complex $z$ is legitimate because the input factor is unchanged. Divide by $t_n^2$ and **first** let $n\to\infty$ at fixed $x,y',z$, obtaining for every complex $z$

$$
Q_\perp(Z_x,Z_x)+2\operatorname{Re}(\bar z B(U,Z_x))+|z|^2\|V(U)\|^2\ge0.
$$

Here $J_{\Phi_n\otimes{\rm id}}$ vanishes if one argument lies in $\ker T$, and the pure transverse block of $J_\Delta$ vanishes. If $V(U)=0$, varying $z$ forces $B(U,Z_x)=0$. Otherwise minimize the quadratic. **Only then** let the rank-three $x$ tend to $a\otimes r$ within $H\otimes s^\perp$, approximating with two additional directions of arbitrarily small nonzero amplitude. Continuity of the limiting forms gives (6h). No uniform bound on $y'$ during the second limit is needed.

For each traceless reference matrix $F$ let $K^H_{ba}(F)$ in the range of $V$ represent $U\mapsto B(U,E_{ba}\otimes F)$ by

$$
B(U,E_{ba}\otimes F)=\langle V(U),K^H_{ba}(F)\rangle .
$$

Indeed (6h) gives existence for $F=\bar s r^T$ even if $V$ has a kernel, and these $F$ span. Extend linearly by zero on $I$. On those pairs the squared norm is at most $\ell$. Write $K^H_{ba;ij}=K^H_{ba}(E_{ij})$ with $i,j$ now reference indices. The orthogonal-pair moment gives

$$
\sum_{b,i,j}\|K^H_{ba;ij}\|^2
 \le L_a:=15\sum_b\mathbb E_{r\perp s}\ell(a,b;r,s),\qquad \sum_a L_a=20.        \tag{6i}
$$

Indeed for traceless scalar coefficients $M$, $\mathbb E|s^\dagger M r|^2=(\mathbb E\|Mr\|^2-\mathbb E|r^\dagger M r|^2)/3=\|M\|_2^2/15$. Apply componentwise. In detail the two averages are $\|M\|_2^2/4$ and $\|M\|_2^2/20$ by the second moment. Each coefficient matrix is traceless because $K^H_{ba}(I)=0$. Summing $\mathbb E\ell$ over fixed input and output basis vectors gives $4/3$ from the mixed input and the three perpendicular directions, hence $15\cdot4/3=20$. The budgets are independent of $H$.

### 5.3 Synthesis for a single joint test

Choose Schmidt bases for an arbitrary unit input $x=\sum_a s_a|a a\rangle$ (complete by zeros). Let $X$ be the Hermitian unitary sign of $\Delta(xx^\dagger)$, with signs chosen also on its kernel. Write $Y_b=(X\otimes I_E)(V_{\rm iso}\otimes I_R)|b b\rangle$ in consistent output order, with $V_{\rm iso}|b\rangle=\sum_c |c\rangle v_{cb}$ the isometry of $\Lambda$. These four vectors are orthonormal. Define

$$
k^H_a=\sum_{c,i}|c i\rangle K^H_{ca;i a},\qquad
 z_{ab}=\langle Y_b,k^H_a\rangle\quad(a,b\in H).
$$

For every triple containing $a,b$ the overlaps with the needed environment vectors are fixed by

$$

\langle v_{cb},K^H_{da}(E_{ia})\rangle
=B(E_{cb},E_{da}\otimes(E_{ia}-\delta_{ia}I/4)).

$$

The right side is independent of $H$, so $z_{ab}$ is well defined, including when $a=b$. This does not identify the three representing vectors in different ranges or give a common dilation of $G_n$. Expanding $X$ in its signed eigenprojectors gives

$$
\tfrac12\|\Delta(xx^\dagger)\|_1
 =\mathrm{Re}\sum_{a,b}s_a s_b z_{ab}.                          \tag{6j}
$$

Explicitly, for a test vector $y$, $T(\bar y x^T)_{cb}=s_b\bar y_{cb}$, and the term with input index $a$ on the transverse side contributes $s_a\sum_{ci}\bar y_{ci}K^H_{ca;ia}$. Pairing these two expressions gives the cross term for each ordered pair. Summing with the signs gives (6j), with the adjoint accounting for the factor two.

For any $j\ne a$, omit path $j$ in $H$. Bessel and (6i) give $\sum_{b\ne j}|z_{ab}|^2\le L_a$. Averaging these three bounds yields $|z_{aa}|^2+\tfrac23\sum_{b\ne a}|z_{ab}|^2\le L_a$. Two Cauchy inequalities give

$$
\left|\sum_{ab}s_a s_b z_{ab}\right|
 \le\sum_a s_a\sqrt{L_a}\sqrt{3/2-s_a^2/2}
 \le\sqrt{20(3/2-\tfrac12\sum_a s_a^4)}\le\sqrt{55/2}.
$$

At rank at most three take one triple containing the support. Bessel then gives $\sum_{b\in H}|z_{ab}|^2\le L_a$ on the contributing rows. Cauchy twice gives $\sum_{a\in H}s_a\sqrt{L_a}\le\sqrt{20}$.

### 5.4 Returning to budgets

Take $\varepsilon_n\downarrow0$, $e_n\le\varepsilon_n$ and, for each $n$, any one channel $\Lambda_n$ from §2.3 with full repair cost at most $5e_n$. The half errors against $\Lambda_n$ and $\Phi_n$, divided by $t_n$, differ uniformly by at most $5t_n/2$. Zero-defect terms have zero error. For any convergent sequence of pure input states the scaled calibrated error has, along the extracted map subsequence, limit $\|\Delta(xx^\dagger)\|_1/2$ at the limiting vector $x$. This follows from entrywise convergence in a fixed finite dimension. Thus if the **limit** has rank at most three, the limsup of the half error against $\Lambda_n$ divided by $\sqrt{\varepsilon_n}$ is at most $\sqrt{20}$, even if the approaching vectors have rank four. Here $t_n/\sqrt{\varepsilon_n}\le1$.

For the unrestricted limsup choose rules approaching that limsup and pure maximizers against their respective repaired channels, passing to a convergent subsequence. Their errors bound $D(G_n)$ from above, giving the last inequality in (6g). A low-rank maximizing limit for this comparison, or for the calibrated comparison, suffices for the improved subsequence bound. There is no assumption that the unrestricted maximizers have this property. Finally (1) has $f(\varepsilon)^2=20\varepsilon+O(\varepsilon^2)$, proving the liminf bound.

## 6. What preparations suffice for the CP inference?

A classical flag selecting different rotations for two mixtures of the same state illustrates why the preparation-independence condition in §1 matters. We now specify the role of the entangled input and how much can be tested on a finite domain.

**Exact inference.** At $e=0$ the product outputs are $\Phi(a)\otimes P$ by the pure marginal and ensemble argument of [Qian, proof §1](https://github.com/QingyunQian/OpenProblemHunter/blob/0a589b35147fa774e561c0b1227a1a2700e56f02/problems/PC-015024-solution/proof.md), or by §2.2 before repair. The allowed vector $|\Omega\rangle=\sum_i|ii\rangle/2$ then gives a positive normalized Choi matrix $J_\Phi$. Writing its positive decomposition in vectors $(K_j\otimes I)|\Omega\rangle$ yields $\Phi(a)=\sum K_j a K_j^\dagger$, with $\sum K_j^\dagger K_j=I$ by TP. This operational derivation does not assume microscopic CP. At positive $e$ even exact positivity of all joint outputs does not force $\Phi$ CP. Qian's mixture of the identity and $T_A\otimes D_{1/5}$, where $T_A$ denotes transpose and $D_q(b)=qb+(1-q)I\operatorname{Tr}b/4$, is positive by global transposition followed by a channel. Indeed $D_{1/5}T_R$ has unnormalized Choi matrix $(I+\mathrm{Swap})/5\ge0$. At weight $p$ of this term the defect is $3p/5$. Any nonzero mixing weight introduces a negative antisymmetric Choi eigenvalue for $\Phi$.
The output on $\Omega$ must belong to the same affine rule as the product preparations, with the same code, controller and decoder. A separately implemented entangling test with a different environment need not test this Choi matrix.

**A finite-domain variant with the same return data.** Suppose only the convex hull of all $20\times20$ design products and $\Omega=|\Omega\rangle\langle\Omega|$ is specified, with affine consistency and physical outputs there. The spanning products determine a unique linear TP, Hermiticity-preserving extension $\widehat G$ by signed combinations. Split any affine dependence into equal normalized positive mixtures to justify it. Use its mixed-reference calibration $\Phi$. On this hull there exists a single path channel with half error at most

$$
\min\{1,\,5\delta/2\},\qquad \delta=15\sqrt{376e}.             \tag{7}
$$

This loose estimate trades precision for a finite input domain. The $5\delta/2$ comparison also holds algebraically outside the hull, with no unit cap or assertion of physical outputs there.

To prove it, let $\omega_{ij}$ be a product-test output, $\sigma_{ij}$ its path marginal, $f_{ij}$ the failure probability. Their mean failure is $e$. Projection as in Qian, proof §2, bounds $b_{ij}=\|\omega_{ij}-\sigma_{ij}\otimes P_j\|_1\le 2\sqrt{f_{ij}}+f_{ij}$. For example, project a purification onto the return subspace. Removing the discarded amplitude costs at most $2\sqrt{f_{ij}}$ in full norm, and restoring the discarded marginal costs $f_{ij}$. Thus the root mean square of $b$ is at most $3\sqrt e$. At fixed $i$ and distinct bases $B,C$, sum the outputs within each basis and use equality of those sums. Pinch their product approximations in $B$. The projectors in $C$ have all diagonal entries $1/4$ in $B$ by Pauli orthogonality, and the mean of their $\sigma$'s equals $\Phi(P_i)$. Thus

$$
\sum_{j\in B}\|\sigma_{ij}-\Phi(P_i)\|_1
 \le\sum_{j\in B\cup C} b_{ij}.
$$

Square, bound the right square by eight times the sum of squares, divide by four and average over ordered bases and $i$. The root mean square marginal error is at most four times that of $b$. Hence the joint errors against $\Phi\otimes{\rm id}$ have root mean square at most $15\sqrt e$.

By the design moment, $K_P=5P-I$ gives $a=4\mathbb E_P P\operatorname{Tr}(K_Pa)$. For any joint density matrix the reconstruction weights against the uniform product design are $16\operatorname{Tr}[\rho(K_P\otimes K_Q)]$. Their mean square is

$$
16(25\operatorname{Tr}\rho^2-5\operatorname{Tr}\rho_A^2
       -5\operatorname{Tr}\rho_R^2+1)\le376
$$

by $\mathbb E K_P\otimes K_P=(5\,\mathrm{Swap}-I)/4$. Cauchy–Schwarz gives full error at most $\delta$ on every algebraic input state, in particular on $\Omega$. Since $\widehat G(\Omega)$ is physical, $r=\operatorname{Tr}(J_\Phi)_-\le\delta/2$. For clarity, Qian's repair uses $J_\Phi=J_+-J_-$, $M=\operatorname{Tr}_A J_-$ and

$$
J_\Lambda=(J_++\tau\otimes(rI-M))/(1+4r)
$$

for a density matrix $\tau$. The marginal is $I/4$ and $0\le M\le rI$. In $J_\Phi-J_\Lambda$ the positive CP summand $4rJ_+/(1+4r)$ has effect bounded by $4rI$. The subtracted CP summand has equal effect by TP. Full output cost is at most $8r$ even on extensions. This argument only needs Hermiticity and TP of the extension in addition to the stated Choi estimate. Combining the costs proves (7).

In particular when $e=0$ the same finite-domain argument makes the extension exactly $\Phi\otimes{\rm id}$ with CPTP $\Phi$. At nonzero error, (7) by itself does not imply a positive extension on all states.

With **only separable preparations**, transposition on $A$ tensored with identity on $R$ gives zero error on every product and a physical affine rule there. Its formal Choi output is swap divided by four, negative on the antisymmetric sector. No full-domain conclusion follows. A classical record of which path was used cannot replace an entangled probe.

**Statistics.** At each fixed protocol independently choose a uniform computational path pair and a uniform design input on each of $n$ predeclared i.i.d. trials. Include all failures. For $k<n$ failures solve $\sum_{j=0}^k {n\choose j}u^j(1-u)^{n-j}=\gamma$ for the upper limit $u$, and put $u=1$ for $k=n$. Lower-tail inversion gives coverage at least $1-\gamma$, as in Qian, sharp §5. At zero counts $u=1-\gamma^{1/n}$. Add a justified bound on systematic undercount and cap at one before using a monotone envelope. Allocate error probabilities across settings if drawing simultaneous conclusions. A fixed per-basis schedule or drifting devices require a suitable different sampling argument. Counts alone cannot verify the preparation domain. An independently certified full diamond mismatch $\xi$ to a specified path map adds $\xi/2$ to a half-norm comparison against the calibrated map. A known fixed decoding change defines another experiment. None of the bounds allows fitting a different rotation to each unknown input.

**From a code to an apparatus.** One sufficient physical implementation has scalar action on each logical label by the complete carrier stress, constraints, storage controls and interaction, with a common state of the other modes after encoding and a decoder preserving the labels and coherences. Equivalently in an ideal tensor representation the controlled evolution on the code and its environment acts as an isometry on everything else tensored with $I_R$, after known free motion. In [Qian, gravity §§1–3](https://github.com/QingyunQian/OpenProblemHunter/blob/0a589b35147fa774e561c0b1227a1a2700e56f02/problems/PC-015024-solution/gravity.md) an invariant internal multiplet realizes this under a $U(4)$ symmetry and no transfer of the label. The orbit of the carrier still gravitates. We next break this internal isolation during the cycle and calculate how much of it a reversal recovers.

## 7. A four-level carrier in linearized gravity

### 7.1 The controlled source

We now **assume** quantum evolution of the retained codes and the free linear metric with prescribed branch sources. This is a separate sufficient model. Use $-+++$, $c=\hbar=1$ except in conversions. Lengths below are in an arbitrary $\ell_0$, times in $\ell_0/c$, masses are transported energies divided by $c^2$, and phases are in radians. Set

$$
\beta=G_{\rm N}m^2/(\hbar c)=808282629/1851687500,\quad
 a_0=1,\quad a_1=2,\quad b_0=1/4,\quad \tau=1000,\quad T=100000 .
$$

The two main laboratories use the [PC-2474 §4](https://github.com/persach/pc-2474-entanglement-threshold/blob/3088c315bda9a117855795861320d256fe9c73fe/submission/PROOF.md) recoil pair used in [PC-15022 §§2–3](https://github.com/persach/pc-15022-classical-metric-histories/blob/a87809c9c04164b4511977d24ca069c2b5a751e4/PROOF.md), with the balanced geometry credited there to Qingyun Qian. Take $i=(a,b)$ in the order right, left. The bit 1 launches an excursion, 0 stays at rest.

| center on the axis | moving probe and recoil partner, mass each | launch and hold |
|---|---|---|
| 20, right path bit $a$ | $m$ | launch $s=0$ or $50000$, hold $T$ |
| 0, left path bit $b$ | $m$ | launch 0, hold $T$ |
| 14 and 6, two modules of one $R$ carrier | $\mu m$ | one module per pulse, windows $[14000,36000]$ and $[66000,88000]$, hold $r=20000$ each |

Take $\mu=10^{-4}$ in the certificate. For the limiting family vary $\mu$ with the common geometry fixed within the external-source model. Each module contains both bodies also when stationary. The four logical levels $|q,j\rangle$ are two degenerate internal bits, $q=\pm1$, $j=0,1$. An isometry can encode the sign redundantly in identical stationary, stress-degenerate switches in the two modules, $|q\rangle\mapsto |q\rangle_{14}|q\rangle_6$, with the second bit kept in a stationary memory. It acts linearly on superpositions. Local coherent gates condition a small mechanical excursion on the preloaded sign, without measuring it. The first pulse uses 14 for $+$ and 6 for $-$. For the second, repeat this rule ($p=+1$) or exchange the assignments ($p=-1$, echo). Thus the carrier **including its controlled motion** has weakly different stress histories. There is no permanent energy splitting. The unused bit is preserved with no bit-dependent phases or records. The center of mass of each pair stays fixed. All orbital degrees of freedom belong to the controller and records except for the logical labels. In particular a conditional orbit is not discarded as an independent fresh state halfway through.

**Preparation and operations.** Before launch prepare the two path-control memories and the sign and idle bits while all masses rest. We assume coherent universal gates in their common past, including distribution and decoding of a fixed code by initially blank, degenerate memories. For instance prepare two Bell pairs between path bits and reference bits, then encode the sign. Any four-bit pure state is allowed, and classical mixtures provide all density matrices. There is no superselection of these labels. Common free phases are fixed from the idle codes before the run. The two sign routes have identical nongravitational action and phase convention by exchange symmetry, including time controls. No observed level-dependent gravitational phase is subtracted. Changing $p$ or $s$ specifies a new device setting independent of the input. Pre-synchronize the local controllers and use co-moving phase references with common stress. Their logical action at preparation and readout can break the storage symmetry.

The endpoint stress, currents and boundary charges are independent of every bit. Assume preparation and transport of the degenerate memories leave no external label record and put all other independent modes in the same reset state. A fixed encoding attaches any required constraint solution. This is plausible *within* the model because the free initial data have a common resting source and branch differences vanish until launch. It is an assumption on earlier operations, including their waves. A field reset conditional on a superposed label is not available. At the end reverse the drives coherently. Decode the redundant sign in the common future, for example invert the original copying gate, and measure arbitrary joint logical effects or local Pauli products. Transport, storage and decoding outside the listed strokes must have common stress or be included in the error budget. Allow time for causal distribution and readout. A separated sign code is one composite register. It does not enable an instantaneous nonlocal gate.

Use a fixed trace-preserving quantum decoder. Count every shot. For each branch the residual local records are normalized vectors after purification, independent of the radiative state at fixed branch. Their Gram factor is
$E^1_{aa'}E^2_{bb'}E^R_{qq'}$ with diagonal one, path moduli $0.9\le\eta_1,\eta_2\le1$ fixed under launch translation and real sign overlap $\eta_R\in[0,1]$. Independent reset hardware, branch-local drives and the neglect of field deflection in the source approximation allow this product assumption. It would fail with a common quantum controller keeping additional information. The two modules may leave a *joint* sign record. The idle bit leaves none. The ideal sign return used numerically is $\eta_R=1$. The overlaps refer to everything still unobserved, including actuator and decoding errors consistent with this model. Loss requiring different output spaces needs an explicit fixed recovery or an additional error bound. No conditioning on successful return is used.

### 7.2 Conservation including the actuator

For each excursion use the normalized smooth radial profile $f\propto\exp[-1/(1-|\mathbf x|^2/b_0^2)]$ inside radius $b_0$ and zero outside. During the up ramp set $a(t)=1+S(t/\tau)$ in local time with $S(u)=10u^3-15u^4+6u^5$, hold at 2, then reverse, with constant resting separation coordinate 1 outside. Here $a(t)$ denotes displacement, distinct from the bit. In coordinates relative to each center set $x_\pm=\pm a(t)$, $f_\pm=f(\mathbf x-x_\pm\mathbf e_x)$ and $F_\pm=\int_{-\infty}^x f_\pm(x',y,z)\,dx'$. Use the total laboratory stress of PC-2474 (13), with $m_d=m$ or $\mu m$,

$$
T^{00}=\rho_{\rm frame}+m_d\sum_{\pm} f_\pm,\quad
 T^{0x}=T^{x0}=m_d\sum_{\pm}\dot x_\pm f_\pm,\quad
 T^{xx}=m_d\sum_{\pm}(\dot x_\pm^2 f_\pm-\ddot x_\pm F_\pm).        \tag{8}
$$

Other components vanish in this prescription. Static frames include supports, memories and clocks. They can be tapered outside the tubes and chosen identical in mirror pairs. A plateau exceeding $2m_d[(2v+v^2)\|f\|_\infty+A_c\|\int f\,dx\|_\infty]$ dominates fluxes and stress, with $v=15/(8\tau)$, $A_c=15/\tau^2$. This describes transported energy managed by the actuator. It is not a constant-rest-mass dust calculation. Compactness of the actuator term follows from opposite accelerations and equal primitives on the right. Using $\partial_t f_\pm=-\dot x_\pm\partial_x f_\pm$ proves both divergence equations, including cancellation of acceleration. Positions, speeds and accelerations match at joins.

Equivalently the excursion minus the resting tensor is
$(\partial_x^2,-\partial_t\partial_x,\partial_t^2)Q$ in the order $00,0x,xx$, where

$$
Q=m_d\int [ (a(t)-|u|)_+-(1-|u|)_+]\,f(\mathbf x-u\mathbf e_x)\,du.
$$

Twice differentiating the tents gives the endpoint densities and drive in (8). This identity proves conservation even at switching and $\int dt\,\Delta T^{xx}(t,\mathbf x)=0$. Coupling such a difference to a metric perturbation gives a curvature integral by parts as in PC-15022 (2). Pure gauge terms pair to zero. Total energy and dipole match exactly. A lone accelerated point source or a time-dependent switch on the Newton potential would miss these facts.

### 7.3 Field, boundary data and reduced evolution

Let $X_s,Y$ be the two long differences, and $P_{x,k}$ a short difference centered at $x$ for stroke $k=1,2$ **at mass $m$**. In this section $P_{x,k}$ is a stress tensor. Define

$$
C=\tfrac{\mu}{2}\sum_{k=1}^2(P_{14,k}+P_{6,k}),\qquad
 Z=\tfrac{\mu}{2}(P_{14,1}-P_{6,1}+p P_{14,2}-pP_{6,2}),\qquad
 L_{iq}=aX_s+bY+qZ.
$$

Here $2Z$ is the **difference** between the two sign branches at fixed path. The source is $T_{\rm rest}+C+L_{iq}$. The actual small motions $C+qZ$ have nonnegative transported masses, including on the echo. No negative body is required.

For precision about the field model we use PC-2474 §§1.1–1.2. With physical perturbation $\gamma=g-\eta$, the trace reverse satisfies $(\partial_t^2-\nabla^2)\bar\gamma=16\pi G_{\rm N}T$ in harmonic gauge. Choose a decaying static solution for $T_{\rm rest}$, the retarded solution of the excursions and one common incoming Minkowski vacuum of physical radiation. The divergence constraint follows from conservation and initial data. Subtract the sourced solution and its time derivative on a slice to identify the free modes. Equivalently solve the scalar and vector constraints before quantizing the transverse traceless modes. The Newton field is fixed by the source at this order. A bare unsourced vacuum cannot stand for different compulsory fields. Define

$$
\begin{split}
 {\cal P}_{\mu\nu\rho\sigma}
 &= (\eta_{\mu\rho}\eta_{\nu\sigma}+\eta_{\mu\sigma}\eta_{\nu\rho}
       -\eta_{\mu\nu}\eta_{\rho\sigma})/2,\\
 g_R(t,\mathbf x)&=\delta(t-|\mathbf x|)/(4\pi|\mathbf x|),\qquad
 g_H(t,\mathbf x)=\int\frac{d^3k}{2|\mathbf k|(2\pi)^3}
 \cos(|\mathbf k|t-\mathbf k\cdot\mathbf x),\\
 B(U,V)&=8\pi G_{\rm N}\,U{\cal P}g_R V,\qquad
 N(U,V)=8\pi G_{\rm N}\,U{\cal P}g_H V .
 \end{split}                                                     \tag{9}
$$

Integrate over both spacetime arguments, $U$ receiving from $V$. The symmetric kernel $g_H$ uses the half anticommutator. The metric couples through $\gamma_{\mu\nu}T^{\mu\nu}/2$, so the sourced response carries $16\pi G_{\rm N}/2$. Conservation on shell makes the contraction the inner product of trace-free transverse spatial parts (choose the 3-axis along $\mathbf k$ and cancel the longitudinal components). Thus $N$ is positive semidefinite. Keep the **full** contraction off shell in $B$.

Write $L=L_{iq}$, $L'=L_{i'q'}$. The decoded map multiplies each matrix element, including arbitrary idle-bit indices, by

$$
E^1_{aa'}E^2_{bb'}E^R_{qq'}
 \exp\left[i(\alpha_i-\alpha_{i'})
       +\tfrac i2 B(L-L',L+L')-\tfrac12 N(L-L',L-L')\right].       \tag{10}
$$

To derive it, the linear free-field coupling has central commutator. For a compact source $U$ its ordered exponential has phase $B(U,U)/2$ and Weyl part $\exp(iO_U)$, with $[O_U,O_V]=-i[B(U,V)-B(V,U)]$. Multiplying the bra and ket factors adds $[B(U,V)-B(V,U)]/2$ to the phase for ket $U$, bra $V$. The vacuum average gives the real Gaussian exponent in (10). Insert $U=C+L$, $V=C+L'$ and add the resting field as a classical solution. The full common pairing $B(L-L',C+T_{\rm rest})$ is linear. Reflection about 10 interchanges the modules, reverses vector components and preserves the kernels. The common source is even and $Z$ is odd, so this pairing contains **no** sign phase. Mirror symmetry also matches nongravitational route phases. Remaining common-source and drive phases are additive path phases $\alpha_i$. Equal sign self-actions cancel because $q^2=1$. The argument uses no Fock state for an eternal Coulomb source.

Equation (10) is a Gram multiplier with diagonal one, obtained by resolving the conditional field and record vectors $v_{iq}$, including phases. It is CPTP, also for entangled inputs. Equivalently the isometry sends $|i,q,j\rangle$ to $|i,q,j\rangle v_{iq}$, with untouched labels, followed by a trace. The mixed-reference $\Phi$ is consequently CPTP whether or not $R$ is isolated. The protocol is a reduced model in which the source responds to a prescribed control bit, with no tracking of gravitational deflection, matter loops or graviton nonlinearities. It retains order $G_{\rm N}$ in the exponent, including radiation and arbitrarily accumulated phases.

## 8. Response and return

### 8.1 Retardation in both directions

The longest signal time between a path tube and a module is $14+2(2+1/4)=18.5$. At zero delay every short pulse, dilated by this margin in **both** time directions, lies in the long hold $[1000,101000]$. At delay 50000 only the second pulse lies in the right hold $[51000,151000]$. Even the end of the first pulse plus the margin precedes the right launch. Both still lie in the left hold. For instance $36000+18.5<50000$ while $66000-18.5>51000$ and $88000+18.5<101000$. The two directed retarded pairings for an out-of-reach pair are zero. This statement concerns $B$, not the vacuum correlations.

For a contained pulse, integrate (9) first over the long history. Both $t-|\mathbf x-\mathbf y|$ and $t+|\mathbf x-\mathbf y|$ see its same static difference for every point of the short history. Thus the two orderings are equal, including the ramps. The contraction against the static $00$ entry is half the sum of the short $00$ and $xx$ differences. The integrated $xx$ term vanishes by the tent identity. The remaining pairing has coefficient $G_{\rm N}$ and the exact Coulomb kernel. For disjoint radial densities, spherical averaging of a harmonic kernel twice gives the center value. This proves an exact plateau reduction in this linear model, with the control stresses and finite propagation included. It also gives a direct check on the sign and factor of two independent of frequency-space differentiation.

For mass $m$ at both ends and center distance $d=6,14$ put

$$
\begin{split}
 J_d(x,y)&=\tfrac{2d}{d^2-(x-y)^2}+\tfrac{2d}{d^2-(x+y)^2},\\
 h_d(x,y)&=J_d(x,y)-J_d(x,1)-J_d(1,y)+J_d(1,1),\\
 K_d&=\beta\left[r h_d(2,2)+2\tau\int_0^1 h_d(1+S(u),2)\,du\right],\\
 \theta&=\mu(K_6-K_{14}).
 \end{split}                                                     \tag{11}
$$

The four denominators in $J$ count the two moving and two recoiling endpoints in a pair of labs. The subtraction is between excursions and rest. Integration by parts with $p_x(u)=(x-|u|)_+-(1-|u|)_+$ gives $h_d(x,y)=24\iint p_x(u)p_y(v)/(d+u-v)^5\,du\,dv$. Hence $K_6>K_{14}$, and the ramp integrand increases. [PC-15022, Appendix A3](https://github.com/persach/pc-15022-classical-metric-histories/blob/a87809c9c04164b4511977d24ca069c2b5a751e4/APPENDIX.md), credited there to Sol, treats two long cycles with a partially overlapping plateau. Here the different durations and full containment remove one ramp integral of the long device entirely.

For either orientation of each pair define

$$
t_i=B(Z,aX_s+bY)=B(aX_s+bY,Z)=\theta(k_1 a+k_2 b).
$$

| second stroke | right delay $s$ | $B(X_s,Z)/\theta=B(Z,X_s)/\theta$ | $B(Y,Z)/\theta=B(Z,Y)/\theta$ |
|---|---:|---:|---:|
| repeat | 0 | 1 | $-1$ |
| exchange | 0 | 0 | 0 |
| repeat | 50000 | $1/2$ | $-1$ |
| exchange | 50000 | $-1/2$ | 0 |

Each near-minus-far pulse contributes $\theta/2$ on the right, with opposite sign on the left. Stroke two has the factor $p$. No such reciprocity is assumed for the two long paths at nonzero delay. A fixed sign-only rotation cannot remove the differences $2(t_i-t_{i'})$ between conditional fringes.

The last two columns are $k_1,k_2$. In the exponent the mixed terms are $[(q+q')(t_i-t_{i'})+(q-q')(t_i+t_{i'})]/2=qt_i-q't_{i'}$.

### 8.2 A first radiation bound and synchronous echo

Write $\Gamma(U)=N(U,U)/2$. For a single excursion difference at mass $m$ and either hold length the one-device estimate of [PC-2474 §4.3](https://github.com/persach/pc-2474-entanglement-threshold/blob/3088c315bda9a117855795861320d256fe9c73fe/submission/PROOF.md) is $\Gamma\le\gamma_*<6.517\cdot10^{-9}$. Section 9.1 gives the derivation and tighter bounds.

For a sign flip the source difference is $2Z$. Triangle inequality in the positive radiation seminorm, **without** an independent-pulse approximation, gives

$$
\Gamma_R=\Gamma(2Z)\le16\mu^2\gamma_*,
 \qquad \nu=\eta_R e^{-\Gamma_R},\qquad
 1-\nu\le (1-\eta_R)+16\mu^2\gamma_* .                            \tag{12}
$$

The path-sign correlations are retained in (10), with $|N(X_s,2Z)|\le2\sqrt{\Gamma(X_s)\Gamma_R}$ and likewise for $Y$. Even correlations across a retarded null need not vanish.

In fact $\Gamma_R>0$ for either route if $\mu>0$. In the radiation integral the spacetime transform with convention $e^{i\omega t-i\mathbf k\cdot\mathbf x}$ of the short tent in $2Z$ contains the translation factors
$(e^{-14ik_x}-e^{-6ik_x})(1+p e^{52000i\omega})$
times the first pulse at the origin and $\mu$. The latter tent has strictly positive spacetime integral. By continuity its transform is nonzero near zero. For small positive $\omega$ and, for example, $1/4<\zeta<1/2$, both factors and the polarization weight are nonzero. Thus the echo has a strictly positive radiation loss even for ideal mechanical records. The loss is proportional to $\mu^2$ in the exponent.

**Echo at zero delay.** Reflect time about 51000, including reversal of the $0x$ components. Both long histories are even. The two shorter strokes exchange, making $Z$ odd when $p=-1$. The vacuum cosine kernel is invariant under this reflection (change $\mathbf k$ to $-\mathbf k$), as is the tensor contraction with both currents reversed. Hence $N(X_0,Z)=N(Y,Z)=0$. This proof concerns $N$. The vanishing of the generally non-time-symmetric retarded couplings used containment instead. Time reflection alone exchanges advanced and retarded kernels. The long paths retain their mutual interaction. With $E^1E^2E^R$ records independent of radiation within each branch, the prescribed phases and the idle bit untouched, (10) now factors exactly as

$$
G=\Lambda_0\otimes\left[(1-w){\rm id}+w\,{\rm Ad}_{Z_R}\right],
 \qquad Z_R|q,j\rangle=q|q,j\rangle,\qquad w=(1-\nu)/2,            \tag{13}
$$

where $\Lambda_0$ includes the path action, common carrier background and path losses. Here $\Phi=\Lambda_0$. The trial comparator costs at most $w$ in half norm. A balanced superposition of opposite signs becomes orthogonal under $Z_R$, so its marginal already forces cost $w$ against any path channel. This proves $D=w$ including the radiation. Perfect logical identity requires $\nu=1$. At delay 50000 this echo fails for the right path even with perfect mechanical return.

### 8.3 Conditional fringes and a simultaneous fit

Within a fixed path $i$ the $+,-$ coherence is multiplied by

$$
m_i=\langle v_{i-}|v_{i+}\rangle=\nu e^{2it_i}.                   \tag{14}
$$

Prepare an equal sign superposition at fixed $j$ and read the two transverse Pauli quadratures, retaining the path label. With $Y_{01}=-i$ in the order $+,-$, the expectations are $\operatorname{Re}m_i,-\operatorname{Im}m_i$. Opposite-sign conditional output fringes therefore distinguish a path effect from a common clock drift. For a test with input sign weight $x$, failure is $2x(1-x)(1-\operatorname{Re}m_i)$. The design gives $\mathbb E x(1-x)=2\cdot2/(4\cdot5)=1/5$. Thus

$$
e=\tfrac25\left[1-\tfrac14\sum_i\operatorname{Re}m_i\right]
   =\tfrac25(1-\nu)+\tfrac\nu5\sum_i\sin^2 t_i.                  \tag{15}
$$

At synchronous repeat $e=\tfrac25(1-\nu\cos^2\theta)$. For a randomized path run keep the path readout. A definite path is itself an admissible input for $D$, so its advantage carries no randomization weight. At synchronous echo, (13) gives

$$
e=\frac25(1-\nu),\qquad D=\frac{1-\nu}{2}=\frac54e. \tag{15a}
$$

This equality permits an imperfect sign return $\eta_R<1$ under the stated factorization. The small upper limits in §9 require $\eta_R=1$. Even then $\nu<1$ for $\mu>0$.

**A comparison for the entire code.** More generally, suppose there are unit branch vectors $v_{iq}$ independent of $j$, with fixed labels at output, as in (10). No factorization between path and sign records or Gaussian assumption is needed for

$$
\boxed{\quad\max_i\frac{|1-m_i|}{2}\ \le D(G)\le
       U=\max_i\sqrt{\frac{1-\operatorname{Re}m_i}{2}}\quad}.      \tag{16}
$$

The lower bound is the trace distance on the sign alone for the balanced input. For the upper bound use the path isometry $|i\rangle\mapsto |i\rangle w_i$ with $w_i=(v_{i+}+v_{i-})/\|v_{i+}+v_{i-}\|$. A zero denominator gives the unit cap, with any unit vector for the corresponding column. Otherwise the real overlap with **either** sign equals $\sqrt{(1+\operatorname{Re}m_i)/2}$. Orthogonal output labels make the real overlap on any pure input a convex combination, even with a further reference. Compare the dilations and contract. The channel defined this way is fixed simultaneously. For the particular $\Phi$, take the two path isometry columns $(v_{i+}\pm v_{i-})/2$ with orthogonal flags. Their combined channel is exactly $\Phi$. The difference of the first column from $w_i$ has norm at most $1-\sqrt{1-U^2}$ and the second has squared norm at most $U^2$. The two outer-product comparison and completion thus give

$$
D_\Phi(G)\le \min(1,U+1-\sqrt{1-U^2}+U^2/2).
$$

For (14) the difference of the squared bounds in (16) is exactly $(1-\nu^2)/4$. The lower square equals $\nu\max_i\sin^2t_i+(1-\nu)^2/4$. The upper square equals $\nu\max_i\sin^2t_i+(1-\nu)/2$. With ideal sign records, (11)–(12) give $\theta=\kappa_0\mu$, $\kappa_0>0$, $1-\nu=O(\mu^2)$, so at zero-delay repeat $e=\Theta(\mu^2)$ and $D=\Theta(\mu)$. These statements refer to scaling the prescribed difference sources, with weak-field and localization conditions maintained. The example realizes the square-root order despite conservation, equal total energy, equal dipole and perfectly matched endpoint sources. The delayed echo also has a linear joint signal since $k_1=-1/2$.

**What calibration buys.** The $m_i$ are measurable on additional fixed-path preparations with a trusted sign code. Formula (16) requires the structural hypothesis on the branch vectors, including the idle bit. It is not inferred just from the four fringes. Independently fixing a single $R$ rotation in advance would rotate all complex $m_i$ by one phase in the sign-rotation case. The circular differences survive. For instance the repeat at $s=0$ has opposite angles $\pm2\theta$. Even with any common output unitary on $R$, the distance between those two sign states is $\nu|\sin 2\theta|$, so at least one must still deviate from its common intended input by half as much. The reported $e,D$ do **not** make this extra adjustment. A reference-only rotation or dephasing can itself spoil return, with no gravitational interpretation. If an independent bound $\delta$ on the worst half output error from omitted effects is available, both $e$ and $D$ change by at most $\delta$ by measurement contraction and the triangle inequality. For example a bound on a residual interaction norm integrated in time and divided by $\hbar$ suffices under a common unitary dilation on the relevant evolution space. An unknown preparation-dependent record cannot be budgeted this way without evidence.

For the sign-only readout with $Y_{01}=-i$, (14) uses the **upper** off-diagonal entry. The path edges in §9.5 below use the lower entry. The different quadrature signs are intentional.

## 9. Radiation certificate and observable consequences

All estimates use the prescribed histories of §7, the same smooth nonnegative normalized radial profile in the translated devices and a common incoming Minkowski radiative vacuum. We set $\mu=10^{-4}$ in numerical statements. The estimates for $\Gamma_R$ concern the field alone. Those for the measured $e,D$ also require the specified encoding and readout.

### 9.1 Normalization and two intermediate checks

PC-2474 (2)–(4) and (16) use the half anticommutator, the on-shell measure $d^3k/[2\omega(2\pi)^3]$ and $N=8\pi G_{\rm N}\,U{\cal P}g_H V$. The squared transverse traceless projection of the axial dyad is $(1-\zeta^2)^2/2$ for $\zeta=\hat k_x$, with spatial source $-\omega^2\widetilde Q$. In PC-2474 the angular cosine is called $\mu$. Here we use $\zeta$ for that cosine and reserve $\mu$ for the mass ratio. Thus for an arbitrary axial tent
$\Gamma=G_{\rm N}\int d\Omega(1-\zeta^2)^2\int_0^\infty \omega^5|\widetilde Q|^2d\omega/(8\pi^2)$
on shell. Applying this to $2Z$, with the factor $1/2$ in $\Gamma=N/2$ already included, gives

$$
\Gamma_R=\frac{\beta\mu^2}{8\pi^2}\int d\Omega(1-\zeta^2)^2
 \int_0^\infty \omega^5|\widehat Q_0|^2
 |e^{-14i\zeta\omega}-e^{-6i\zeta\omega}|^2 |1+p e^{52000i\omega}|^2\,d\omega,     \tag{16a}
$$

where $Q_0$ is one short tent per unit mass at the origin on shell, and $d\Omega=2\pi\,d\zeta$ for these integrands. Our transform uses $e^{i\omega t-i\mathbf k\cdot\mathbf x}$.

Here $f_0$ denotes the normalized radial profile $f$ in §7.2, and $a$ denotes displacement. The spatial tent factor is $2(\cos k_x-\cos(k_xa))/k_x^2$ by direct integration. One integration by parts in time gives $\widehat Q_0=-\widetilde f_0\int_{-1}^1\widehat g_y\,dy/(i\omega)$, with

$$
h=a\dot a,\quad b=1+\zeta y\dot a,\quad r=t+\zeta y a,\quad g_y(r)=h(t)/b(t).
$$

Use bounds $v=15/(8\tau)$, $A_c=15/\tau^2$, $J=60/\tau^3$, $K=360/\tau^4$ on successive derivatives of $a$ inside each ramp and $b_*=1-v$. Put

$$
h_0=2v,\quad h_1=v^2+2A_c,\quad h_2=3vA_c+2J,\quad
 h_3=3A_c^2+4vJ+2K,
$$

$$
B_1=h_1/b_*^2+h_0 A_c/b_*^3,\quad
 R_2=(3h_1 A_c+h_0J)/b_*^4+3h_0 A_c^2/b_*^5,\qquad B_2=h_2/b_*^3+R_2.
$$

These follow by $b^{-1}\partial_t$ on $g_y$ once and twice. The extensions of $g_y,g_y'$ match zero, so the first two weak derivatives have no endpoint masses. The two ramps together occupy at most $2\tau(1+v)$ in $r$.

For a real signal the positive-frequency fourth moment is $\pi\|g_y''\|_2^2$. The third is at most $\pi\|g_y'\|_2\|g_y''\|_2$ by Cauchy. In particular the third moment is at most $2\pi\tau(1+v)B_1 B_2$. The $y$ integral costs at most four times a uniform squared bound and $|\widetilde f_0|\le1$. The angular integrals with extra factors $1,|\zeta|,\zeta^2$ are respectively $32\pi/15,2\pi/3,32\pi/105$. Thus the original one-device limit is $\gamma_*=(32/15)\beta\tau(1+v)B_1B_2<6.517\cdot10^{-9}$. The triangle inequality in the radiation seminorm gives $\Gamma_R\le16\mu^2\gamma_*$. For ideal sign return in synchronous echo this yields $e<4.171\cdot10^{-16}$ and $D<5.214\cdot10^{-16}$ before further improvements. The coarser intermediate $1.043\cdot10^{-15}$ would not suffice for those last digits.

**Spatial subtraction (Sol, first AI review).** The product of translation moduli squared is at most $4\min(4,64\zeta^2\omega^2)\le64|\zeta|\omega$. Use the fourth moment instead of the third in (16a). The resulting bound is $(128/3)\beta\mu^2\tau(1+v)B_2^2<8.017\cdot10^{-18}$.

**Low-frequency band (Sol, first AI review).** Restrict to $w_0=5\cdot10^{-6}\le\omega\le w_1=10^{-5}$ and $1/4\le\zeta\le1/2$. A centered nonnegative tent has phase bounded by $(11000+2.25)w_1<1/5$ and integral at least $3\cdot20000$ on the hold alone, so $|\widehat Q_0|\ge30000$. The spatial modulus $2|\sin(4\zeta\omega)|$ is at least $\omega$ and the temporal modulus is at least $26000\omega$ for both routes by $\sin x\ge x/2$ and $\cos x\ge1/2$ on $[0,1]$. The solid angle is $\pi/2$ and polarization weight at least $9/16$. Hence

$$
\Gamma_R\ge\frac{\beta\mu^2}{16(22/7)}\frac9{16}(30000\cdot26000)^2
 \frac{w_1^{10}-w_0^{10}}{10}>2.96\cdot10^{-44}.
$$

Using $\Gamma_R/2\le1-e^{-\Gamma_R}\le\Gamma_R$ in this range gives the intermediate synchronous echo intervals for ideal sign return
$5.92\cdot10^{-45}<e<3.207\cdot10^{-18}$ and $7.4\cdot10^{-45}<D<4.009\cdot10^{-18}$. The band alone gives no estimate of the fraction of total loss it captures.

### 9.2 Four disjoint switching intervals

**Theorem 5.** The following stronger bounds use the local time supports of derivatives. For either routing at either delay,

$$
1.603\cdot10^{-21}<\Gamma_R<6.510\cdot10^{-20}.                 \tag{16b}
$$

For synchronous echo with the records of (15a) and $\eta_R=1$,

$$
6.412\cdot10^{-22}<e<2.604\cdot10^{-20},\qquad
 8.015\cdot10^{-22}<D<3.255\cdot10^{-20}.                       \tag{16c}
$$

**Real signal.** At fixed direction put $A_\zeta$ equal to the inverse time transform of

$$
\widetilde f_0(\omega\hat{\mathbf k})\left(\int_{-1}^1\widehat g_y\,dy\right)
 (e^{-14i\zeta\omega}-e^{-6i\zeta\omega})(1+p e^{52000i\omega}).
$$

The spatial profile acts by convolution with a real probability law supported in $[-1/4,1/4]$ (the signed projection coordinate). Now (16a) uses the **third** moment of this signal with no remaining translations. There are four disjoint pieces, one for each ramp. The starts at 14000, 35000, 66000 and 87000 are separated by at least 21000. Each piece fits inside a translated interval of length $L=1013$ since the ramp, change of variable, radial profile and spatial shifts together require at most $1000+4+1/2+8$. These statements hold for all directions, including $\zeta=0$.

**Lower bound.** Before spatial differencing the mass of one piece is, up to its sign,
$\int_{-1}^1dy\int a\dot a\,dt=\pm3$. Spatial differencing therefore gives each piece $A$ zero mean and first moment of absolute value $24|\zeta|$. Neither the radial convolution nor time translation changes that difference moment. With $u$ measured from the interval midpoint, test $A'$ against $u^2-L^2/12$. The test has squared norm $L^5/180$ and integration by parts gives $-2\int u A$. Thus

$$
\|A'\|_2^2\ge720(24\zeta)^2/L^5.
$$

Each piece vanishes at the endpoints and has zero mean. Periodic Fourier series on the interval give $\|A\|_2\le L\|A'\|_2/(2\pi)$ by deleting the constant mode. Both squared norms add across pieces. Writing $M_j=\int_0^\infty\omega^j|\widehat A_\zeta|^2\,d\omega$, Hölder gives $M_2^3\le M_0 M_3^2$. Therefore

$$
M_3\ge\pi\|A_\zeta'\|_2^3/\|A_\zeta\|_2
 \ge(2\pi^2/L)\,4\cdot720(24\zeta)^2/L^5
$$

for a nonzero signal, and the final bound is trivial at $\zeta=0$. Angular integration gives the strict lower endpoint by using $3.14<\pi$ in

$$
\frac{\beta\mu^2}{4}\frac{4\cdot720\cdot24^2}{L^6}\frac{32\pi}{105}.
$$

Only local squared norms were added. There is no assumption of independence or cancellation of the cross terms of the third moment.

**Upper bound.** We also control translations on each ramp before convolution. With dots for $t$ derivatives and primes for $r$,

$$
g_y''=\ddot h/b^3-(3\dot h\dot b+h\ddot b)/b^4+3h\dot b^2/b^5 .
$$

On one ramp put $a_u=1+10u^3-15u^4+6u^5$ and
$I_h=\int_0^1[(a_u\,\partial_u a_u)'']^2du=1951680/1001$ with these two derivatives in $u$. This integral is evaluated by polynomial multiplication in [bounds.py](bounds.py). Time reversal gives the same squared norm on the other ramp. Using $dr=b\,dt$, the triangle inequality gives

$$
\|g_y''\|_2\le H_2=\sqrt{\tau(1+v)}
   \left(\frac{\sqrt{I_h}}{\tau^3 b_*^3}+R_2\right).
$$

Inside a ramp one further derivative is bounded by

$$
B_3=\frac{h_3}{b_*^4}
 +\frac{6h_2 A_c+4h_1 J+h_0 K}{b_*^5}
 +\frac{15h_1 A_c^2+10h_0 A_c J}{b_*^6}
 +\frac{15h_0 A_c^3}{b_*^7}.
$$

One cannot assume an $L^2$ third derivative across the joins. For the difference $D_\delta$ of translates separated by $|\delta|=8|\zeta|$,

$$
\|D_\delta g_y'\|_2\le|\delta|H_2,\qquad
 \|D_\delta g_y''\|_2\le J_2=\sqrt{16 B_2^2+64\tau(1+v)B_3^2}.
$$

The first bound integrates the weak derivative. For the second, the support interval has length at least $\tau(1-v)>8$. The two nonoverlaps have combined length $2|\delta|$ and integrand bounded in modulus by $B_2$. On the overlap use $|\delta|B_3$ by the interior derivative. This pays for endpoint jumps explicitly.

The $y$ integral costs a factor two in norm, probability convolution is contractive, and the four disjoint pieces cost a further factor two. Thus

$$
M_3\le\pi\|A_\zeta'\|_2\|A_\zeta''\|_2
 \le128\pi|\zeta|H_2 J_2,\qquad
 \Gamma_R\le16\beta\mu^2(2/3) H_2J_2 .
$$

For $\sqrt x$ the computation uses integer square roots of $\lfloor 10^{72}x\rfloor$ and a one-unit outward allowance at scale $10^{36}$. The coarser intermediate improvement from retaining the time translation inside the spatial-subtraction fourth moment would already halve that upper bound, since the two translated second derivatives have disjoint support. For the last decimal places in (16c), the calculation keeps the unrounded lower and upper values $g_-,g_+$ from the two formulas, using $g_-(1-g_+/2)$ below and $g_+$ above. Indeed $\Gamma_R(1-\Gamma_R/2)\le1-e^{-\Gamma_R}\le\Gamma_R$. This is an enclosure within the specified linear vacuum model. Neither its endpoints nor the earlier ones represent a measured loss, an exact integral, or achievable laboratory precision.

### 9.3 Which lower limits survive imperfect returns?

**Corollary 2 (all four settings).** This extension was proposed by Sol in a second AI review and rederived for this text. It warrants independent checking. Keep the sources and radiative state of Theorem 5, fixed decoding and the branch isometry of §7.3. Require preservation of the path, sign and idle labels, no dependence of the vectors or phases on the idle bit, and a product of the prescribed radiative vector with a normalized residual record **within each branch**. The residual record may depend jointly on path and sign. Its return may be imperfect. Then, for repeat and exchange at both delays,

$$
e>6.412\cdot10^{-22},\qquad D>8.015\cdot10^{-22}. \tag{16d}
$$

Indeed, write $v_{iq}=e^{i\phi_{iq}}f_{iq}\otimes h_{iq}$, with $f$ radiative and $h$ the residual record. At a fixed path the field difference is $2Z$. Thus $|m_i|=e^{-\Gamma_R}|\langle h_{i-},h_{i+}\rangle|\le e^{-\Gamma_R}$ regardless of the phases. Label preservation and independence of the unused bit still give the first expression for $e$ in (15) and the marginal lower bound of (16), with $m_i=\langle v_{i-},v_{i+}\rangle$. Consequently

$$
e\ge \tfrac25(1-e^{-\Gamma_R}),\qquad
 D\ge\tfrac12(1-e^{-\Gamma_R}).
$$

The strict numbers follow with the same unrounded $g_-(1-g_+/2)$ as in §9.2. These hypotheses alone give neither (15a) nor the small upper bounds of (16c). For instance orthogonal sign records erase a balanced sign coherence even in echo.

### 9.4 The four settings with ideal sign records

With the full record and phase assumptions of §§7–8, $\eta_R=1$ and the original single-device bound, the following outward intervals provide a separate check. For synchronous echo (16c) tightens both columns. The upper limits on residual decoherence may be far below systematic errors of a real setup.

| routing and delay | $e$ | $D$ |
|---|---:|---:|
| repeat, 0 | $[0.00146959808832,0.00146959808833]$ | $[0.06061349041925,0.06061349041927]$ |
| echo, 0 | $[0,4.171\,10^{-16}]$ | $[0,5.214\,10^{-16}]$ |
| repeat, 50000 | $[0.00110253664359,0.00110253664360]$ | $[0.06061349041925,0.06061349041927]$ |
| echo, 50000 | $[0.00036773759943,0.00036773759944]$ | $[0.03032068598480,0.03032068598482]$ |

[settings.py](settings.py) uses exact fractions. For $d=6,14$ it obtains $h_d(2,2)=169/2520,5617/12252240$ respectively. For the integral in (11) use $n=8192$ left endpoints and floor each value at scale $10^{22}$. The upper mean adds $10^{-22}+h_d(2,2)/n$ by monotonicity. Subtract opposite endpoints to get
$0.0606503077381\le\theta\le0.0606510273205$.

For the narrower certificate use a second exact enclosure. In $J_d(1+S,y)$ expand each reciprocal in powers of $(1+S\pm y)^2/d^2$, bounded by $x_y=(2+y)^2/d^2\le4/9$. Integrate powers 0 through 56 by the monomial rule, with integer polynomial coefficients. The omitted integral of the two terms together lies in $[0,(4/d)x_y^{57}/(1-x_y)]$. Keep the fixed endpoints exact and use lower minus upper and upper minus lower for the moving terms. Each resulting interval is contained in the panel bracket. This gives

$$
0.06065066752930341619\le\theta\le0.06065066752930341620 .
$$

For $0\le x<1$ used for the trigonometric evaluations, alternating Taylor sums ending in degrees 7 and 9 bound $\sin x$ and degrees 6 and 8 bound $\cos x$. With $\delta_R=16\mu^2\gamma_*<1.043\,10^{-15}$, use $\nu\ge1-\delta_R$ in (15)–(16). For the two echo entries at zero delay, substitute $16\mu^2(6.517\cdot10^{-9})$ or the exact rational bound **before** rounding. For the other settings $\sum_i\sin^2t_i<2$, so (15) is increasing in $1-\nu$ and setting $\nu=1$ gives a lower bound. For nonzero $z$ an upper bound on the largest sine, $\sqrt{z^2+\delta_R/2}\le z+\delta_R/(4z)$. The exact arithmetic also checks the travel-time margins. [Full output](../check_output.txt) includes the rounded floor sums and quadrature bounds. These are inequalities on the model, with no Monte Carlo interpretation.

### 9.5 Comparison with path-only readings

Here restrict the inputs to $|++\rangle$ on the two paths and an **independent** $R$ with equal sign probabilities. No joint $AR$ preparation gates during the experiment or signal-conditioned analysis are allowed for this comparison. Use the same path stress, pulse shapes, reset law, records, frames for analysis, two delays and unconditional grouping as PC-15022 (3)–(8). For this two-lab comparison the sign may be chosen by a fair classical coin before launch and implemented as a prescribed external background, with no read or feedback from either mass. Tracing the coherent sign produces the same path data because $q=q'$ in every retained term. The background common to both signs only adds local phases to the original path calculation. They can be centered using independent calibration data at each setting, with common axes across the two bins in a direction. The comparison below is to that centered calculation including the common background.

In (10) the sign cancels from the difference source when tracing $R$. For each path entry the remaining factor relative to that calculation is exactly $\cos(t_i-t_{i'})$. Write $z_{1,b}=4\rho_{1b,0b}$ and $z_{2,a}=4\rho_{a1,a0}$, measured by local $X,Y$ against the other path's $Z$ as in PC-15022. The two edges in direction $j$ are multiplied by the **same** positive $c_j=\cos(k_j\theta)$. Thus the directed phases $\arg(z_{j,1}z_{j,0}^*)$ are unchanged modulo $2\pi$ at the listed parameters. Write $R_1=B(X_s,Y)$ and $R_2=B(Y,X_s)$ for the real representatives supplied by the dynamics. The synchronous enclosure crosses $\pi$ and is an interval for these real pairings. Shifting a representative by $2\pi$ leaves $|\sin(R_j/2)|$ unchanged. With $\Gamma_1=\Gamma(X_s)$, $\Gamma_2=\Gamma(Y)$ and $V_j=\eta_j e^{-\Gamma_j}$ the new readings are

$$
H=\tfrac12\sum_{j,l}|z_{j,l}|=V_1 c_1+V_2 c_2,\qquad
 W=\tfrac12\sum_j|\operatorname{Im}(z_{j,0}-z_{j,1})|
   =\sum_j V_j c_j|\sin(R_j/2)|                                \tag{17}
$$

on the centered axes. The double magnitudes $4|\rho_{11,00}|$ and $4|\rho_{10,01}|$ acquire $|\cos((k_1+k_2)\theta)|$ and $|\cos((k_1-k_2)\theta)|$. In particular at synchronous repeat one is unchanged, the other has factor $\cos(2\theta)$. Interpreting their log ratio as vacuum covariance alone would give a spurious shift. Here the path-only change is quadratic while a joint test has linear sensitivity.

For clarity we give the delay argument used for the numerical margins, specializing [PC-15022 §§2–3, (6)–(7)](https://github.com/persach/pc-15022-classical-metric-histories/blob/a87809c9c04164b4511977d24ca069c2b5a751e4/PROOF.md). Let $w_u$ be the long tent difference at spatial offset $u$ convolved in time with the unit line projection of the profile. Write $p(u)=(2-|u|)_+-(1-|u|)_+$, $\ell=20+u-v'$ and $F(h)=\int w_u(t)w_{v'}(t+h)\,dt$. The full conserved contraction contributes $(k_x^2-\omega^2)^2/2$. Radial averaging of the outgoing Helmholtz kernel at disjoint centers contributes the two profile transforms at $|\omega|$ (each shell gives $\sin(\omega r)/(\omega r)$). Applying $(\partial_\ell^2+\omega^2)^2$ to $e^{i\omega\ell}/\ell$ gives $24 e^{i\omega\ell}(1-i\omega\ell-\omega^2\ell^2/3)/\ell^5$. Thus either orientation is

$$
24\beta \int du\,dv'\,\ell^{-5}
 \left[F+\ell F'+\ell^2 F''/3\right]\!(\pm s-\ell).
$$

The hold and support lengths after convolution are bounded below by $T-2b_0$ and above by $T+2\tau+2b_0$, respectively. The overlap term is bounded between $[T-2b_0-|s|-d_+]_+$ and $[T+2\tau+2b_0-(|s|-d_+)_+]_+$ times $p(u)p(v')$, where $d_\pm=20\pm4$. Total variation gives $|F'|\le2p(u)p(v')$. Moving one derivative to the other factor gives $|F''|\le2p(u)v\,{\bf 1}_{|v'|\le2}$, where $v$ is the speed bound. Use $\int p=3$ and $24\int p(u)p(v')\ell^{-5}du\,dv'=h_{20}(2,2)$.

Put $\lambda=\beta h_{20}(2,2)$ and $E_2=32\beta v\,2(4-1)/d_-^3$. For the two delays the PC-15022 (7) lower and upper limits for either direction are

$$
\lambda(T-|s|-2b_0-3d_+)-E_2,\qquad
 \lambda(T+2\tau+2b_0-(|s|-d_+)_++2d_+)+E_2 .
$$

They bound the long-long pairing by plateau overlap and the total variation of the two ramps, including retardation. They are applicable unchanged because the added carrier contributes only one-path terms at fixed sign. At zero delay this gives $3.13768<R_j<3.20437$ and at delay 50000 it gives $1.56768<R_j<1.63513$. For **zero delay**, put $\Delta_0=\max(22/7-3.13768,3.20437-3.14)$. Then $|R_j-\pi|\le\Delta_0$, and $|\sin(R_j/2)|\ge1-\Delta_0^2/8$. Using the unrounded phase bounds in this estimate and $e^{-x}\ge1-x$ for $x\ge0$ gives a centered value above $1.799$ before sign attenuation. Synchronous repetition multiplies it by $\cos\theta$ and gives $W>1.79575$. The reduction of $H$ is between $0.0033095$ and $0.0036775$. For synchronous echo both readings are unchanged. At delay 50000 the echo reduces $H$ by between $0.0004137$ and $0.0004598$. These bounds include the stated range of path returns. The zero-delay echo versus repeat changes neither the launch geometry of the paths nor their gravitational interaction with each other in this approximation.

This is a transfer of the **observables**. The coherent three-device experiment with general entangled inputs does not meet the two independent lab resource assumptions of PC-15022. Even for a random external background, retaining its coin as a record, any conditional phase or noise rules for a competing model would have to be checked afresh. We do not import a classical-exclusion theorem or infer quantum gravity from the bias.

### 9.6 Limits of the physical implication

The apparatus may be scaled to large $\ell_0$ at fixed dimensionless schedule, source masses and finite frame-to-probe mass ratios. Compactness $G_{\rm N} M_{\rm lab}/(c^2\ell_0)$ and this parameter times the squared dimensionless duration can then both be small. The latter controls free-fall displacement relative to the size scale. Packets may be broad compared with the relevant Compton lengths. For a varying small module mass the scale must be chosen accordingly. The velocities, in particular $v_{\max}/c=3/1600$, stay small. This is a regime argument for prescribed weak sources. It supplies no accuracy guarantee at $10^{-16}$ for nonlinear gravity, preparation, timekeeping, material excitations or readout. A non-vacuum time-asymmetric field, noncommon dressings, phase offsets, or memory in the actuators can destroy the echo. Even small unmodeled terms may dominate its residual.

For a real apparatus the operational identification of the codes, preparation independence, return records, and omitted forces and phases all require independent evidence. These calculations give sufficient conditions and a test of their consequences for [PC-15024](https://openrsi.foundation/openrsi-physics/commons/p/PC-015024/). They leave the general physical justification open. They address a reduced experiment within [PC-4](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/2aa3f48e6103aa78e39e01b97fc39aebdd000ca4/data/records/PC-000004.json). For source versions, related results and attribution see [Related work](RELATED.md).
