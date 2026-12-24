# How fast can the sign reach memory?

[Model and theorem](model.md) · [Attaining the bound](pulses.md) · [One shared drive](reference.md)

Two facts give the converse for the full control class. In the coordinate $`\sqrt{n/N}`$, each input branch can advance at most one unit per unit of scaled time, up to a small tail. While the branches are separated, a lost photon gives the environment information about which branch was present. For sharply localized branches at radii $`u,v`$, even perfectly aligned jumps cost a fraction $`x_N(u-v)^2/2`$ of the coherence per unit of scaled time. We prove the bound without assuming the branches remain localized.

Write $`s=gt/\sqrt N`$ and $`x_N=\kappa N^{3/2}/g`$. For $`x_N\to x\lt \infty`$, we will prove

```math
\begin{aligned}
\limsup_{N\to\infty}\sup_{T,\pi} B
 &\le e^{-x/12},\\
\sup_{\pi,\,s_T\le 1/2-d} B
 &\longrightarrow 0
\end{aligned}
```

for each fixed $`0\lt d\lt 1/2`$. Here $`\pi`$ ranges over protocols, $`s_T=gT/\sqrt N`$, and $`B=2P_{\mathrm{correct}}-1`$. Both statements allow the memory, controls and readout time to change with $`N`$. The [pulse construction](pulses.md) attains the first bound at $`s_T=1/2+o(1)`$.

## 1. Two branches and one cross term

Let $`\Phi_s`$ include the fixed initialization of memory and the entire evolution through time $`s`$, keeping the oscillator and memory. Define

```math
\begin{aligned}
\rho_j&=\Phi_s(|j\rangle\langle j|),\\
X&=\Phi_s(|0\rangle\langle N|),\\
F&=\|X\|_1 .
\end{aligned}
```

Use $`j=0,N`$ for the two branches. The difference between the two sign inputs is the sum of the initial cross term and its adjoint. Thus any memory measurement obeys

```math
\begin{aligned}
B&\le \tfrac12\|\mathrm{Tr}_{\mathrm{osc}}
 (X+X^\dagger)\|_1\\
 &\le \|\mathrm{Tr}_{\mathrm{osc}}X\|_1
 \le F .
\end{aligned}
```

Trace norm contracts under a channel even on a non-Hermitian operator. In a dilation the isometry preserves the norm, and partial trace contracts it by duality since tensoring a test operator with the identity preserves operator norm. In particular $`F(0)=1`$ and $`F`$ cannot increase.

Complete positivity gives the useful joint constraint

```math
\begin{pmatrix}
\rho_0 & X\\
X^\dagger & \rho_N
\end{pmatrix}\ge 0 .
```

Factor this matrix as its positive square root times its adjoint. Calling the two block rows of the square root $`C_0,C_N`$ gives $`X=C_0 C_N^\dagger`$ and $`\rho_j=C_j C_j^\dagger`$. For projections $`P,Q`$, Hilbert–Schmidt Cauchy–Schwarz now gives

```math
\begin{aligned}
\|PXQ\|_1
 &\le \|PC_0\|_2\|QC_N\|_2,\\
\|PXQ\|_1^2
 &\le \mathrm{Tr}(P\rho_0)\,
       \mathrm{Tr}(Q\rho_N).
\end{aligned}
```

This applies to the full protocol with its records retained. It requires no choice of a particular measurement history.

## 2. A speed bound with explicit tails

Use the dimensionless lowering operator $`A=a/\sqrt N`$ and radius $`q=\sqrt{n/N}`$, so $`A^\dagger A=q^2`$ and $`q\le\sqrt2`$. In scaled time the loss term is $`x_N\mathcal D[A]`$. The Hamiltonian $`K=\sqrt N H/g`$ has edge norm at most $`\sqrt{Nk}`$ between levels $`k-1`$ and $`k`$.

Choose a diagonal observable $`R`$ whose increments compensate these edge strengths. With $`q_j=\sqrt{j/N}`$, set

```math
\begin{aligned}
R_0&=0,\\
R_j&=\sum_{k=1}^j\frac{1}{2\sqrt{Nk}},\\
0&\le q_j-R_j\le N^{-1/2}.
\end{aligned}
```

The last line follows by bounding the sum by integrals of the decreasing function $`1/(2\sqrt{Nu})`$ over $`[1,j+1]`$ and $`[0,j]`$. The modified coordinate keeps the speed estimate valid even at the first edge.

Take either weight $`W=e^{\pm cR}`$ with $`c>0`$. For any branch state $`\rho`$, put $`M=\mathrm{Tr}(W\rho)`$. Number-diagonal controls commute with $`W`$. The Hamiltonian contribution to $`M'`$ is at most $`\|D\| M`$, where

```math
D=W^{-1/2}i[K,W]W^{-1/2}.
```

The edge from $`k-1`$ to $`k`$ in $`D`$ has norm at most

```math
\begin{aligned}
 &2\sqrt{Nk}\,\sinh\!\left(\frac{c}{4\sqrt{Nk}}\right)\\
 &\quad\le 2\sqrt N\,\sinh\!\left(\frac{c}{4\sqrt N}\right).
\end{aligned}
```

Indeed, $`\sinh(u)/u`$ increases for $`u>0`$. The upward shift has norm at most the largest edge norm because its output levels are orthogonal. Adding its adjoint costs at most a factor of two. Thus simultaneously active edges give the bound

```math
\|D\|\le v_c=4\sqrt N\sinh\!\left(\frac c{4\sqrt N}\right).
```

At level $`k\ge1`$ the ratio of the adjoint loss term to $`W_k`$, before multiplying by $`x_N`$, is

```math
\frac{k}{N}\left(e^{\mp c/(2\sqrt{Nk})}-1\right).
```

It is zero at the vacuum. For both signs the contribution to $`M'`$ is bounded above by $`b_c M`$, using $`e^u-1\le ue^u`$ for $`u\ge0`$ and $`k\le2N`$, where

```math
\begin{aligned}
b_c&=\frac{x_N c}{\sqrt2 N}e^{c/(2\sqrt N)},\\
\Delta_c&=v_c-c+b_c\ge0.
\end{aligned}
```

Integration gives $`M(s)\le M(0)e^{(c+\Delta_c)s}`$. These estimates also hold across instantaneous number-diagonal gates, which preserve $`M`$ exactly.

For a margin $`w>0`$, define

```math
\begin{aligned}
\epsilon&=w+N^{-1/2},\\
p&=\min\{1,e^{-cw+\Delta_c/2}\}.
\end{aligned}
```

Apply Markov's inequality to the increasing weight from level zero and the decreasing weight from level $`N`$. The events $`R>s+w`$ and $`R\lt R_N-s-w`$ each have probability at most $`p`$ in their respective branches for all $`0\le s\le1/2`$. Converting to $`q`$ gives

```math
\begin{aligned}
\Pr_{\rho_0}(q>s+\epsilon)&\le p,\\
\Pr_{\rho_N}(q\lt 1-s-\epsilon)&\le p.
\end{aligned}
```

### Reading before the branches meet

If $`s_T\lt 1/2-\epsilon`$, take $`P`$ to project onto $`q\le s_T+\epsilon`$ and let $`Q=I-P`$. Then $`\mathrm{Tr}(P\rho_N)`$ and $`\mathrm{Tr}(Q\rho_0)`$ are each at most $`p`$. The partial trace over the oscillator kills the two off-diagonal blocks between these level sets. Section 1 gives

```math
\begin{aligned}
B&\le \|PXP\|_1+\|QXQ\|_1\\
 &\le 2\sqrt p .
\end{aligned}
```

For a fixed time deficit $`d`$, use $`w=d/2`$ and $`c=\alpha\sqrt N`$. For bounded $`x_N`$, the ratio $`\Delta_c/c`$ tends to $`4\sinh(\alpha/4)/\alpha-1`$. Choose $`\alpha>0`$ small enough that this limit is less than $`w`$. For all sufficiently large $`N`$ we have $`\epsilon\lt d`$ and $`p\le e^{-cw/2}`$. Hence the early bias decays exponentially in $`\sqrt N`$.

## 3. How loss contracts the cross term

Use the polar decomposition with left and right positive factors

```math
\begin{aligned}
L&=|X^\dagger|, &J&=|X|,\\
X&=LU=UJ, &\|U\|&\le1 .
\end{aligned}
```

Both factors have trace $`F`$. Their unnormalized second moments are

```math
\ell=\mathrm{Tr}(q^2L),\qquad
r=\mathrm{Tr}(q^2J).
```

The following differential inequality holds almost everywhere in scaled time.

```math
F'\le -\frac{x_N}{2}
  (\sqrt r-\sqrt\ell)^2 .
```

To see this, take a step of length $`h>0`$ and remove the Hamiltonian unitary, which preserves trace norm. To first order the remaining update is

```math
\begin{aligned}
Y&=e^{-h x_N q^2/2},\\
X&\mapsto YXY+h x_N AXA^\dagger\\
 &\qquad{}+o_1(h).
\end{aligned}
```

Here the remainder divided by $`h`$ tends to zero in trace norm. The factorization $`X=\sqrt L\,U\sqrt J`$ gives, for any bounded $`Z`$,

```math
\begin{aligned}
\|ZXZ^\dagger\|_1
 &\le \|Z\sqrt L\|_2\|Z\sqrt J\|_2 .
\end{aligned}
```

For $`Z=Y`$ bound the product by the arithmetic mean of the squared norms. For $`Z=A`$ keep the product. This yields

```math
\begin{aligned}
\|YXY\|_1
 &\le \tfrac12\mathrm{Tr}\big(Y^2(L+J)\big)\\
 &=F-\tfrac{h x_N}{2}(\ell+r)+O(h^2),\\
\|AXA^\dagger\|_1&\le\sqrt{\ell r} .
\end{aligned}
```

Taking the triangle inequality and collecting first-order terms proves the claim. No derivative of a singular value or inverse of a polar factor is needed. At $`F=0`$ the operator stays zero by linearity.

For time-dependent controls the expansion holds almost everywhere, where the equation of motion gives the trace-norm derivative of $`X`$. One may first remove the entire number-diagonal unitary evolution in an interaction picture. It preserves $`q`$, all edge norms and the identity $`A^\dagger A=q^2`$ for the transformed jump operator. At fixed $`N`$ the remaining generators are bounded independently of memory size. In that picture the trace-class trajectories are absolutely continuous on finite time intervals, as is their trace norm. Unitary kicks leave $`F`$ unchanged. The integrated bounds also pass to limits of such controls by trace-norm continuity of the output.

## 4. Putting the two estimates together

The front estimates concern physical states. The contraction estimate concerns $`L,J`$. To pass between them, use $`L=XU^\dagger`$ and $`J=U^\dagger X`$. For each projection $`P`$, Section 1 implies

```math
\begin{aligned}
\mathrm{Tr}(PL)&\le\|PX\|_1
 \le\sqrt{\mathrm{Tr}(P\rho_0)},\\
\mathrm{Tr}(PJ)&\le\|XP\|_1
 \le\sqrt{\mathrm{Tr}(P\rho_N)} .
\end{aligned}
```

Put $`u=s+\epsilon`$ and $`v=(1-s-\epsilon)_+`$, where the positive part means $`y_+=\max(y,0)`$. The two exceptional tails have polar mass at most $`\sqrt p`$. Since $`q^2\le2`$ and $`v\le1`$,

```math
\begin{aligned}
\ell&\le u^2 F+2\sqrt p,\\
r&\ge v^2 F-\sqrt p .
\end{aligned}
```

Take square roots using subadditivity, moving the error term in the second line to the left first. Define

```math
\begin{aligned}
f(s)&=(1-2s-2\epsilon)_+,\\
C&=1+\sqrt2 .
\end{aligned}
```

Then $`f=(v-u)_+`$, and

```math
\begin{aligned}
|\sqrt r-\sqrt\ell|
 &\ge (f\sqrt F-Cp^{1/4})_+,\\
(\sqrt r-\sqrt\ell)^2
 &\ge f^2 F-2Cp^{1/4} .
\end{aligned}
```

The second line uses $`f\sqrt F\le1`$. These bounds remain uniform for arbitrarily small $`F`$ because no normalization by $`F`$ was made.

Substitution gives

```math
F'+\tfrac12 x_N f^2 F\le x_N C p^{1/4}.
```

Integrate with an integrating factor. The error at any earlier time is multiplied by at most one. Since

```math
\int_0^{1/2} f(s)^2\,ds
 =\frac{(1-2\epsilon)_+^3}{6},
```

we obtain the finite-size estimate

```math
\begin{aligned}
F(1/2)&\le e^{-E}+\tfrac12 x_N C p^{1/4},\\
E&=\tfrac{x_N}{12}(1-2\epsilon)_+^3 .
\end{aligned}
```

**Why this bounds every readout time.** For a later readout, $`F`$ can only decrease after $`s=1/2`$. For an earlier one, park the result in noiseless memory and turn off all controls. The oscillator can continue to decay while the reduced memory state stays fixed, because the subsequent channel acts only on the oscillator. Apply the estimate to this extended protocol. An adaptive protocol can likewise keep its completed records in memory. If a stopping rule terminates almost surely, its finite cutoffs converge in success probability since the chance of an unfinished run tends to zero.

Consequently $`B\le e^{-E}+x_N C p^{1/4}/2`$ for every choice of $`c,w>0`$ and every allowed protocol. For example, for $`N\ge2`$ choose

```math
c=N^{1/3},\qquad w=8\log(N)/c .
```

Uniformly for $`0\le x_N\le M`$ with fixed $`M`$, the expansion of $`\sinh`$ gives $`\Delta_c=O_M(1)`$. Thus $`p=O_M(N^{-8})`$ and

```math
B\le e^{-x_N/12}
 +O_M\!\left(\frac{\log N}{N^{1/3}}\right).
```

This proves the claimed limit superior. The constant $`1/12`$ comes from integrating half the squared remaining gap $`(1-2s)^2`$ until the earliest meeting time. The proof allows each jump term to be aligned as favorably as its norm permits. The [shared-drive converse](reference.md) examines the extra constraint on that alignment when the two branches must use the same drive.
