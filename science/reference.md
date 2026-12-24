# What a shared drive can reveal

[Model and theorem](model.md) · [General bound](front.md) · [Pulse construction](pulses.md)

A classical drive seems to supply an unlimited phase standard. In the presence of loss, a *prescribed* drive admits an equivalent experiment with a finite coherent input. The reader in that experiment can only compare phases within a fixed total photon number. This limits even a reader with arbitrary number-selective processing and memory.

## 1. Replace the drive by an input field

Suppose $`\kappa\gt0`$. Divide each constant segment of a step drive into bins of duration $`h`$. Prepare a fresh bosonic mode $`b`$ per bin in a coherent state of amplitude

```math
\beta=u\sqrt{h/\kappa}.
```

Couple it to the truncated oscillator by

```math
V=\exp\big[\sqrt{\kappa h}
 (a^\dagger b-a b^\dagger)\big].
```

This conserves $`n+b^\dagger b`$ exactly, including at the cutoff. Each total-number sector is finite. The identity $`[n,a]=-a`$ suffices, so no canonical commutator at the top is needed.

To compute the reduced channel, displace the bin to vacuum. This replaces $`b`$ by $`b+\beta`$, giving the exponent $`\sqrt h\,G+hK`$, with

```math
\begin{aligned}
G&=\sqrt\kappa(a^\dagger b-a b^\dagger),\\
K&=u a^\dagger-u^*a .
\end{aligned}
```

Its exponential has matrix elements

```math
\begin{aligned}
V'_{00}&=I+h(K-\kappa n/2)+O(h^{3/2}),\\
V'_{10}&=-\sqrt{\kappa h}\,a+O(h).
\end{aligned}
```

Indeed $`\langle0|G^2|0\rangle=-\kappa n`$. The part with two or more photons has vector norm $`O(h)`$. At fixed $`N`$ the Taylor remainder through second order acting on the vacuum is uniformly $`O(h^{3/2})`$ in input vector norm. The integral remainder uses unitarity and at most three creation or annihilation operations on vacuum, with bounded system factors. The same estimate allows an untouched reference.

Tracing the bin gives the increment

```math
h\big([K,\rho]+\kappa\mathcal D[a]\rho\big)
 + O_1(h^{3/2}),
```

where the subscript denotes trace norm. Interleave the number-diagonal evolution and split bins at kicks. At fixed $`N,T`$ the errors vanish by telescoping the channel differences and applying trace-norm contraction. Piecewise continuous drives follow by step approximation in integrated Hamiltonian norm. Take this bin limit **before** the large-$`N`$ limit.

The input modes form a product of coherent states. Their total number is Poisson with mean

```math
\mu=\frac{1}{\kappa}\int_0^T |u(t)|^2dt
 \le \mu_*=\frac{g^2T}{\kappa}.
```

Add a decoupled coherent mode of mean $`\mu_*-\mu`$ to make the total mean $`\mu_*`$ for every schedule. This equivalent channel representation imposes no requirement that a laboratory send its drive through its loss port.

## 2. Which number sectors overlap?

All coupling unitaries, diagonal controls and final memory effects commute with total photon number on oscillator and bins. Memory is neutral under this symmetry. Keeping discarded bins idle until the end leaves the same memory statistics. We may erase coherences **between** total-number sectors before running the protocol.

Write $`p_k=e^{-\mu_*}\mu_*^k/k!`$. Denote the normalized projection of the input field onto sector $`k`$ by $`|r_k\rangle`$ when the weight is nonzero. In total sector $`k+N`$ the two unnormalized sign vectors are

```math
\frac{1}{\sqrt2}\left(
 \sqrt{p_{k+N}}|0,r_{k+N}\rangle
 \pm\sqrt{p_k}|N,r_k\rangle
\right).
```

The difference of their outer products has eigenvalues $`\pm\sqrt{p_k p_{k+N}}`$. Lower sectors carry no sign. Summing the half trace norms gives

```math
B\le \sum_{k\ge0}\sqrt{p_kp_{k+N}} .
```

This is the coherent-reference sector argument of [Skotiniotis, Dür and Sekatski, Sec. 3.1](https://arxiv.org/pdf/1705.07053#page=5), applied to opposite signs. Their superposition-versus-mixture comparison has half this trace distance. The bound grants arbitrary joint number-invariant tests. A physical memory-only reader still has to achieve it.

## 3. A finite bound without a Gaussian approximation

For any $`z\ge0`$, insert opposite exponential weights into the square root. Apply Cauchy–Schwarz and then extend the second sum to all nonnegative indices.

```math
\begin{aligned}
e^{zN}B^2
&\le \sum_{k\ge0} p_k e^{-zk}
       \sum_{j\ge N}p_j e^{zj}\\
&\le \exp[2\mu_*(\cosh z-1)].
\end{aligned}
```

For $`\mu_*\gt0`$ the tightest bound in this family takes $`z=\mathrm{arsinh}(N/(2\mu_*))`$. If $`\mu_*=0`$ the overlap vanishes. For a positive limiting scaled time $`s_T\to s_0`$ and bounded $`x_N`$, take $`z=N/(2\mu_*)`$. Substituting $`\mu_*=s_T N^2/x_N`$ gives

```math
\begin{aligned}
\log B&\le-\frac{N^2}{8\mu_*}
 +O(N^4/\mu_*^3)\\
&=-\frac{x_N}{8s_T}+O(N^{-2}).
\end{aligned}
```

For zero bias interpret the logarithm as minus infinity. A reader with success below one half can reverse its decisions, so it suffices to bound nonnegative bias. At zero loss the bound of one gives the required upper limit at $`x=0`$. At $`s_0=1/2`$ the shared-drive ceiling is $`e^{-x/4}`$, and the [opposite-ray construction](pulses.md) reaches it. At larger scaled times this bound weakens and the [block ceiling](front.md) still applies.

## Where the distinction enters

A tag-dependent force would require a bin amplitude conditioned on the tag in this construction. A single independently prepared coherent input would no longer implement the desired evolution with the same loss operator. Even if rapid sign flips simulate a chosen Hamiltonian on a closed ladder, conjugating the oscillator by conditional parity also changes the jump amplitude on just one branch. The relative sign of two emitted fields survives in their overlap. That is why equality of the noiseless controls at the end of a pulse does not imply equality of the readout biases.
