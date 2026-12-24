# Bringing the two branches together

[Model and theorem](model.md) · [Propagation and loss](front.md) · [Shared drive](reference.md)

The oscillator can hide a sign even after a qubit has recorded the occupied level. To read the sign from that qubit, arrange for the oscillator to end in the same state on both branches. What the environment learned along the way determines the remaining contrast.

A single tag qubit suffices. Under block control, the packets approach one another along the same ray. With a shared drive, move them along opposite rays and reflect one at the end. The ideal radii follow identical paths in both experiments. The emitted fields distinguish the second pair more easily.

We prove that at scaled duration tending to $`1/2`$, the respective biases converge to $`e^{-x/12}`$ and $`e^{-x/4}`$. The [propagation and loss bound](front.md) and the [scalar-drive bound](reference.md) give the converse statements.

## What the qubit measures

Write $`M=2N`$ for the last number level. Initialize the tag in $`|\ell\rangle`$. A number-controlled flip on level $`N`$ gives the two tagged branches

```math
\begin{aligned}
|0,\ell\rangle &= |0\rangle|\ell\rangle,\\
|N,h\rangle &= |N\rangle|h\rangle .
\end{aligned}
```

The input is their normalized sum or difference. The flip keeps the superposition coherent. Let $`X_0=|0,\ell\rangle\langle N,h|`$, let $`\mathcal E`$ denote all subsequent dynamics, and let $`O`$ exchange the two tag states, acting trivially on the oscillator. Measure $`O`$ and report its eigenvalue as the sign. For equal priors,

```math
\begin{aligned}
B &= 2P_{\mathrm{correct}}-1\\
  &= \mathrm{Re}\,\mathrm{Tr}
       [O\,\mathcal E(X_0)] .
\end{aligned}
```

Indeed, the two input density matrices differ by $`X_0+X_0^\dagger`$, and the two measurement effects differ by $`O`$. An error in the cross term costs at most its trace norm in bias. Every channel below contracts this norm even on a non-Hermitian operator. In a Stinespring representation the isometry preserves singular values, and the partial trace contracts by duality with the operator norm.

## Shaping the high packet

Use $`\eta=+1`$ for block control and $`\eta=-1`$ for the shared drive. Keep the low branch at vacuum during ideal preparation. On the high tag prepare a coherent state of real amplitude $`\eta\sqrt N`$ restricted to a window. Here and below $`|c(z)\rangle`$ denotes a coherent state, with number coefficients

```math
c_j(z)=e^{-z^2/2}\frac{z^j}{\sqrt{j!}} .
```

Choose any integer $`1\le w\lt N`$. Put $`L=N-w`$, $`U=N+w`$, and let $`W`$ project onto levels $`L`$ through $`U`$. The desired normalized state is

```math
|\phi_\eta\rangle=
\frac{W|c(\eta\sqrt N)\rangle}
     {\|W|c(\eta\sqrt N)\rangle\|}.
```

This window specifies the pulse angles. There is no measurement or rejection step.

**A sequence of rotations.** On edge $`j,j+1`$ use the anti-Hermitian generator

```math
G_j=|j+1\rangle\langle j|
     -|j\rangle\langle j+1|
```

on the high tag only. An angle $`-\pi/2`$ brings the upper basis state to the lower one without a minus sign. Descend from $`N`$ to $`L`$ in $`w`$ steps. To ascend, let $`b_j`$ be the positive coefficients of $`|\phi_+\rangle`$ in the window and define

```math
r_j=\sqrt{\sum_{k=j}^{U} b_k^2} .
```

Visit $`j=L,\ldots,U-1`$ in order. Choose the angle in $`[0,\pi/2]`$ with cosine $`b_j/r_j`$ and sine $`r_{j+1}/r_j`$. Each step leaves $`b_j`$ behind and passes the remaining amplitude $`r_{j+1}`$ upward. For $`\eta=-1`$, apply the parity $`(-1)^n`$ on the high tag. This fixes the signs of all coefficients, including the relative phase between the tags.

There are $`J=3w`$ rotations. Driving the selected generator in either direction at rate $`g\sqrt{j+1}`$ takes time $`t_i`$ for rotation $`i`$, with

```math
\begin{aligned}
t_i &\le \frac{\pi}{2g\sqrt L},\\
T_p=\sum_i t_i
    &\le \frac{\pi J}{2g\sqrt L}.
\end{aligned}
```

Independent hopping implements these generators directly. We next realize the same preparations to controlled accuracy with scalar access.

## Selecting an edge with a common drive

First analyze the rotations without loss. Set $`a_M`$ to the truncated lowering operator. On both tags use the same generator $`A=\pm g(a_M^\dagger-a_M)`$, with the sign of the desired rotation. A diagonal sign gate $`D`$ assigns a sign to each vertex on each tag. On the high tag choose the product of neighboring signs to be $`+1`$ on the selected edge and $`-1`$ everywhere else. On the low tag make every product $`-1`$. Starting at level zero and multiplying successively by these prescribed products constructs the gate. It is an allowed instantaneous number-diagonal unitary.

Put $`C=DAD`$. The average $`(A+C)/2`$ retains just the desired tagged edge with its full rate. For each rotation use $`m`$ pairs of equal drive intervals of length $`d=t_i/(2m)`$. Each pair implements

```math
D e^{dA}D e^{dA}=e^{dC}e^{dA}.
```

The elapsed drive time is exactly $`t_i`$. To bound the operator-norm error per pair, compare the product at time $`r`$ with the flow of $`A+C`$. Its generator differs by $`e^{rC}Ae^{-rC}-A`$, of norm at most $`r\|[C,A]\|`$ by differentiation. Integration between unitaries gives a bound $`d^2\|[C,A]\|/2`$. Since $`\|A\|=\|C\|\le 2g\sqrt M`$, telescoping over all pairs gives total operator error

```math
\begin{aligned}
\delta &\le \frac{g^2 M}{m}\sum_i t_i^2\\
       &\le \frac{\pi^2 M J}{4mL}.
\end{aligned}
```

Take $`\delta=0`$ with independent hopping. The scalar sequence uses at most $`2mJ`$ drive intervals and $`2mJ`$ sign gates, during preparation, plus the tag flip and the first parity gate. The motion that follows uses one drive interval and a final parity gate. All controls are fixed in advance.

**Loss throughout preparation.** In the laboratory frame the actual drive always has dissipator $`\kappa\mathcal D[a_M]`$. Its induced trace norm is at most $`2\kappa M`$, from the jump term and the two halves of the anticommutator. Duhamel's formula on each interval compares the lossy and unitary evolutions with the *same* switches. Contractivity and the zero duration of the pulses bound the total error by $`2\kappa M T_p`$, independent of their count. The unitary approximation costs at most $`2\delta`$ on the dyad, one error from each side. Thus the error relative to ideal packet preparation is at most

```math
E_p=2\kappa M T_p+2\delta .
```

This estimate works because preparation is short. Averaging the Hamiltonian alone would give no justification for discarding loss during the long motion.

**The limit of many pairs at fixed ladder size.** The [finite checks](../verification/README.md) also compare scalar switching to a damped, selective rotation. Including loss, the product formula converges to the average of the two full generators. This follows by expanding each pair to first order in $`d`$ in finite dimension. The local remainder is $`O(d^2)`$ and the sum of the remainders vanishes as $`m`$ grows at fixed $`N`$. The two jump operators in this average are $`a_M`$ and $`Da_MD`$, with equal weights in the dissipator. Both kill a low ket in vacuum, and their number terms agree because $`D`$ commutes with number. The averaged Hamiltonian leaves the low ket in vacuum. Thus on this particular cross term the limiting evolution is exactly the damped high rotation, even though the averaged jump map can differ on other inputs.

## Motion and visibility

Reset the time origin at the end of preparation. To calculate the motion, first use the infinite ladder with exact coherent states. We will bound the residual on the finite ladder below. The two real drive velocities are

```math
v_\ell=g,\qquad v_h=-\eta g .
```

Each tag has Hamiltonian $`iv_j(a^\dagger-a)`$. The scalar protocol uses the single prescribed velocity $`+g`$ throughout this stage.

Suppress the fixed tag factor $`|\ell\rangle\langle h|`$ and write $`Y=|c(\alpha)\rangle\langle c(\beta)|`$. For real $`z`$, differentiating the coefficients gives

```math
\begin{aligned}
a|c(z)\rangle &=z|c(z)\rangle,\\
\partial_z |c(z)\rangle
  &=(a^\dagger-z)|c(z)\rangle .
\end{aligned}
```

The Hamiltonian acts on $`Y`$ as $`v_\ell\partial_\alpha+v_h\partial_\beta`$. In the dissipator the jump contributes $`\alpha\beta Y`$. The left number term is $`\alpha(\partial_\alpha+\alpha)Y`$ and the right one is $`\beta(\partial_\beta+\beta)Y`$. Consequently the evolving dyad is $`X(t)=V(t)Y(t)`$, where

```math
\begin{aligned}
\dot\alpha &=g-\kappa\alpha/2,\\
\dot\beta &=-\eta g-\kappa\beta/2,\\
\dot V &=-\tfrac{\kappa}{2}(\beta-\alpha)^2V .
\end{aligned}
```

Initially $`\alpha=0`$, $`\beta=\eta\sqrt N`$ and $`V=1`$. Define

```math
\begin{aligned}
E(t)&=e^{-\kappa t/2},\\
b(t)&=g\int_0^t E(r)\,dr .
\end{aligned}
```

Then $`\alpha=b`$ and $`\beta=\eta(\sqrt N E-b)`$. Stop when $`2b=\sqrt N E`$. For positive loss this occurs at

```math
t_*=\frac{2}{\kappa}\log\!
  \left(1+\frac{\kappa\sqrt N}{4g}\right).
```

For zero loss use $`t_*=\sqrt N/(2g)`$, the continuous limit. Both amplitudes stay within radius $`\sqrt N`$ up to this time.

With block control the amplitudes now agree. With the common drive apply parity once more on the high tag. It maps $`|c(-z)\rangle`$ exactly to $`|c(z)\rangle`$ and commutes with every number cutoff. The tag measurement therefore has infinite-ladder bias

```math
\begin{aligned}
V_* &= e^{-I_\eta},\\
I_\eta&=\frac{\kappa}{2}\int_0^{t_*}
            (\beta-\alpha)^2\,dt .
\end{aligned}
```

Parity erases the final oscillator distinction. It cannot change the light already emitted. The block drives reduce the separation from $`\sqrt N`$ to zero. Under the common drive the separation magnitude remains $`\sqrt N E(t)`$ right up to the last pulse.

## Controlling the ladder boundary

Let $`P`$ project onto levels zero through $`M`$. We compare the actual finite evolution directly with $`PX(t)P`$. Two tail estimates suffice. For a Poisson variable $`K`$ of mean $`N`$, put

```math
\begin{aligned}
p &= \Pr(|K-N|>w),\\
q &= (e/4)^N .
\end{aligned}
```

The exponential moment $`\mathbb E e^{rK}=\exp[N(e^r-1)]`$ gives $`p\le 2e^{-w^2/(3N)}`$ by the two Chernoff bounds for $`w\le N`$. At $`r=\log 2`$ it bounds the probability of $`K\ge 2N`$ by $`q`$, also for any smaller mean. Thus the normalized window ket differs from the full high ket in squared norm by $`2-2\sqrt{1-p}\le 2p`$. Projection cannot enlarge this difference, so the initial dyad mismatch costs at most $`\sqrt{2p}`$ beyond $`E_p`$.

**Residual during motion.** For $`f_z=P|c(z)\rangle`$, lowering before projection has an extra term

```math
\begin{aligned}
d_z &=Pa|c(z)\rangle-a_M f_z\\
    &=z c_M(z)|M\rangle,\\
\|d_z\|&\le\sqrt{Nq}.
\end{aligned}
```

The second line follows from $`\sqrt{M+1}\,c_{M+1}(z)=z c_M(z)`$. Raising before projection has no extra term. The number operator commutes with $`P`$ and its restriction equals $`a_M^\dagger a_M`$. Hence the projected time derivative differs from the truncated generator applied to $`PXP`$ by at most $`2g\sqrt{Nq}`$ in the drive terms. In the jump term, replace each of the two lowered vectors in turn. Both $`Pa|c(z)\rangle`$ and $`a_M f_z`$ have norm at most $`\sqrt N`$ by the coefficient identity and truncation. The two replacements together cost at most $`2\kappa N\sqrt q`$ in trace norm. These bounds use $`V\le1`$.

Duhamel's formula now uses only the finite channel as propagator. Integrating the residual over $`t_*\le\sqrt N/(2g)`$ costs at most $`(N+x_N)\sqrt q`$, where $`x_N=\kappa N^{3/2}/g`$. After the final alignment the trace of the projected coherent projector is short of one by at most $`q`$. Combining all terms gives a finite, deterministic guarantee for either protocol,

```math
\begin{aligned}
T &= T_p+t_* ,\\
|B-V_*| &\le E_p+\sqrt{2p}\\
 &\quad +(N+x_N)\sqrt q+q .
\end{aligned}
```

## Taking the limit

Use $`w=\lceil\sqrt N\log N\rceil`$ once $`w\lt N`$ and take $`m=N`$. Then $`T_p=O(\log N/g)`$. The scalar preparation uses $`O(N^{3/2}\log N)`$ drive intervals. Its contribution to the bias error, including loss, is $`O((1+x_N)\log N/\sqrt N)`$. The window and boundary errors vanish. This count relies on arbitrarily fast number-diagonal gates.

To see both constants explicitly, put $`s=gt/\sqrt N`$, $`y=x_N/N`$, and $`s_*=gt_*/\sqrt N`$. The logarithm bounds $`z-z^2/2\le\log(1+z)\le z`$ for $`z\ge0`$ give

```math
\tfrac{1}{2}-y/16\le s_*\le\tfrac{1}{2} .
```

Write $`D_\eta=(\beta-\alpha)/\sqrt N`$ and $`\chi(s)=e^{-ys/2}`$. In these units

```math
\begin{aligned}
D_+(s)&=\chi(s)-2\int_0^s \chi(r)\,dr,\\
D_-(s)&=-\chi(s),\\
I_\eta&=\frac{x_N}{2}\int_0^{s_*}D_\eta^2\,ds .
\end{aligned}
```

On this interval $`1-\chi(s)\le ys/2`$, so $`D_+`$ differs from $`1-2s`$ by at most $`3y/8`$ and $`D_-`$ differs from $`-1`$ by at most $`y/4`$. The actual and comparison separations have magnitude at most one. Squaring at most doubles the error. Integrating over length at most $`1/2`$ and allowing another $`y/16`$ for the missing end of the comparison integral gives

```math
\begin{aligned}
|I_+-x_N/12| &\le x_N^2/(4N),\\
|I_--x_N/4|  &\le x_N^2/(4N).
\end{aligned}
```

Here the squared comparison paths integrate to $`1/6`$ and $`1/2`$ respectively. Thus for $`x_N\to x`$ finite, the two operational biases tend to $`e^{-x/12}`$ and $`e^{-x/4}`$. Both achieve $`gT/\sqrt N\to 1/2`$ with the preparation time included. The construction uses the freedom to spend a subleading amount of time on preparation. It makes no promise at the exact finite deadline $`\sqrt N/(2g)`$.
