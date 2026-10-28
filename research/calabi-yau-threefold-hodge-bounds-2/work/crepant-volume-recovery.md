# Exact source trace and the critical volume recovery loss

Date: 2026-10-28. Status: new exact trace theorem and an actual generated-pencil construction, with derivation below; pending separate mathematical review. The trace theorem applies to every connected rational pencil on a smooth strict Calabi–Yau threefold. The generated construction applies to the inherited nonfibred minimum-selector sector. It identifies a critical exponent $4/3$ in recovering the source volume, even when the relative canonical divisor is nef and semiample. No unbounded family of Calabi–Yau threefolds is asserted.

## Result

Let $D$ be the integral movable trace of an actual connected rational pencil on a smooth strict Calabi–Yau threefold $X$. On a smooth graph write $F$ for a fibre and $L=K_{W/\mathbf P^1}$. For every $n\ge1$, the moving divisor of the complete system $|nL|$, after resolving its base ideal, has source trace exactly $2nD$. Thus

$$
\boxed{\operatorname{vol}_X(\operatorname{trace}_X|nL|)
=(2n)^3\operatorname{vol}_X(D).}
\tag{1}
$$

This remains true on the full log canonical model of $L$. Its smaller projective volume does not turn its tautological polarization into a different source divisor class.

There is also an actual generated model explaining the quantitative loss. Let $H$ be an integral nef-big minimum positive integral movable-volume selector in the nonfibred smooth flop class, and set $V=H^3\ge27^4$. Put

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad k=1536.
\tag{2}
$$

On the blowup of $N$ very general points, a fixed multiple of the adjoint point divisor is generated. A general pencil in that system has integral source trace $kH$, nef and semiample relative canonical divisor $L'$, and smooth minimal generic surface of canonical volume $v'$. With $b=k(m-2)$, its exact invariants satisfy

$$
\boxed{
\begin{aligned}
v'&=k^3V-Nb(b-2)^2,\\
(L')^3&=4v'+2N(b-2)^2,\\
k^3V&=v'+\frac b2\bigl((L')^3-4v'\bigr).
\end{aligned}}
\tag{3}
$$

In particular,

$$
\boxed{7k^3V^{3/4}\le v'<17k^3V^{3/4}.}
\tag{4}
$$

Equivalently, $(v'/(17k^3))^{4/3}<V\le(v'/(7k^3))^{4/3}$. Every marked point-exceptional surface survives as a divisor on the semiample model of $L'$. Thus the critical scale in (4) is realized by actual generated pencils for each source satisfying the stated hypotheses; it is not an equality involving an unconstructed high-jet system. If such sources formed an unbounded sequence, these particular generated pencils would have exactly the critical volume scale $v'\asymp V^{3/4}$.

## The complete relative system has a fixed source trace

Resolve the rational pencil and take its connected Stein base:

$$
a:W\longrightarrow X,\qquad
g:W\longrightarrow\mathbf P^1,\qquad
F=g^*\mathcal O_{\mathbf P^1}(1).
$$

The base is rational because $H^1(X,\mathcal O_X)=0$. Choose a fibre representative and its trace $D$, and write

$$
a^*D=F+B,\qquad
K_W=E,\qquad
L=E+2F,
\tag{5}
$$

where $B\ge0$ is the exceptional base divisor. The canonical divisor is defined by pulling back a nowhere-zero volume form on $X$; consequently $E\ge0$ is $a$-exceptional.

The canonical form gives a subsystem

$$
\Omega_W^n\cdot
g^*H^0(\mathbf P^1,\mathcal O(2n))
\subset H^0(W,nL).
\tag{6}
$$

Since $|2nF|$ is generated, its image in (6) has fixed divisor precisely $nE$. The fixed divisor $Z_n$ of the complete system therefore satisfies

$$
0\le Z_n\le nE.
\tag{7}
$$

One may first make a further smooth resolution of the base ideal of $|nL|$. Pluricanonical invariance adds the relative canonical exceptional divisor to the fixed part and leaves the moving sections unchanged, so the same notation and argument apply on that resolution. Its generated moving divisor is

$$
M_n=nL-Z_n=2nF+(nE-Z_n).
\tag{8}
$$

The second term is effective and exceptional over $X$. Pushing (8) to $X$ gives $a_*M_n\sim2nD$, proving (1). No minimum-volume assumption, high multiplicity, freeness of $|D|$, or regularity of the original base scheme is used.

If the generic surface is of general type, the [relative fifth-canonical theorem](generic-fibre-support-production.md) makes $|5L|$ birational and gives

$$
\deg Z_5=M_5^3\le750v,
\qquad
\operatorname{vol}_X(a_*M_5)=1000\operatorname{vol}_X(D),
\tag{9}
$$

where $v$ is its intrinsic canonical volume. In particular, for the actual high-jet pencil with trace $H$,

$$
\frac{\operatorname{vol}_X(a_*M_5)}{\deg Z_5}
\ge\frac{4V}{3v}.
\tag{10}
$$

The recorded bound $v<10V^{3/4}$ makes this ratio greater than $\frac{2}{15}V^{1/4}$. Any improvement of that numerical constant improves (10) directly. This is a conditional statement along any hypothetical unbounded minimum-selector sequence, not evidence that such a sequence exists.

## The section conditions discarded by source saturation

Equation (5) gives an exact sheaf description:

$$
\begin{aligned}
\mathfrak J_n&=a_*\mathcal O_W(nE-2nB)\subseteq\mathcal O_X,\\
a_*\mathcal O_W(nL)&=
\mathcal O_X(2nD)\otimes\mathfrak J_n,\\
H^0(W,nL)&=
H^0(X,\mathcal O_X(2nD)\otimes\mathfrak J_n).
\end{aligned}
\tag{11}
$$

The first sheaf is an ideal: a rational local section has no pole at any prime divisor of the smooth source, and hence is regular. It equals $\mathcal O_X$ away from the codimension-at-least-two exceptional image. In particular,

$$
\mathfrak J_n^{**}=\mathcal O_X.
\tag{12}
$$

For an exceptional valuation with canonical discrepancy $e_P$ and pencil base order $b_P$, its additional membership condition is

$$
\operatorname{ord}_P(u)\ge n(2b_P-e_P).
\tag{13}
$$

At a marked smooth point of pencil order $\mu_i$, the first point blowup has $e_P=2$. Thus (11) retains at least the point conditions

$$
\mathfrak J_n\subseteq
\bigcap_i\mathfrak m_{q_i}^{,2n(\mu_i-1)}.
\tag{14}
$$

Further exceptional valuations can impose additional conditions. The system is therefore a graded series in the line bundles $\mathcal O_X(2nD)$, cut down by explicit ideals supported in codimension at least two. Taking the reflexive hull degree by degree erases those ideals and returns the full sheaf algebra $\bigoplus_n\mathcal O_X(2nD)$. This is the precise sense of divisorial saturation here; it is not a claim that integral closure of the graded section ring erases the valuation conditions.

## Passing to the log canonical model retains the loss

Choose four distinct smooth fibres and put

$$
\Delta=\frac12(F_1+F_2+F_3+F_4).
$$

Then $(W,\Delta)$ is a log-smooth klt pair, $K_W+\Delta\sim_{\mathbf Q}L$, and $L$ is big in the general-type branch. The accepted ordinary-pair [minimal-model theorem, Corollary 1.2](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), followed by [log abundance, Theorem 1.1](../input/openai/log-abundance/sections/introduction.tex), gives its log canonical model $C$ with ample rational Cartier divisor $A_C$. This uses effective rational boundary and zero generalized nef part, in the supplied papers' stated scope.

For every sufficiently divisible $n$, the polarization $nA_C$ is generated, its pullback gives the moving part of $|nL|$, and (1) still gives its source trace $2nD$. Its volume is $n^3\operatorname{vol}(L)$. Hence the exact inflation factor on the canonical model is

$$
\boxed{
\frac{\operatorname{vol}_X(\operatorname{trace}_X(nA_C))}
{(nA_C)^3}
=\frac{8\operatorname{vol}_X(D)}{\operatorname{vol}_W(L)}
\ge\frac{4\operatorname{vol}_X(D)}{3v}.}
\tag{15}
$$

Neither taking a Veronese system nor passing from the fifth-canonical image to the full log canonical model changes this factor. The integral divisor lattice generated by $L$, $F$, and source-exceptional divisors pushes into $\mathbf Z[D]$. When $D=H$ is the actual minimum selector, no positive big member of that source lattice lowers its volume. A different source class requires an additional operation; the argument does not rule out such an operation.

## Nefness of the actual point divisor

Retain the minimum-selector hypotheses of [the sublinear pencil theorem](selector-volume-deficit.md), including its inherited covering-curve input. Its published Ein–Küchle–Lazarsfeld and Küchle inputs give, at very general distinct points,

$$
\epsilon(H;N)\ge
\min\left\{\frac{V^{1/3}}3,
\frac{V^{1/3}(N-1)^{2/3}}N\right\}.
\tag{16}
$$

The following sharper use of that same inequality is new. More generally allow $0<R\le7m^2+6m$ and set $N=\lfloor(V-R)/D_m\rfloor$, where $D_m=m(m+1)(m+2)$, $m\ge27$, and $V\ge m^4$. This includes the fixed reserves $12$, $31$, $36$, and $186$ in the present range. The identity $(m-3)D_m=m^4-7m^2-6m$ gives $N\ge m-3$. The first term of (16) is at least $m$, because $V\ge m^4\ge27m^3$. The cube of the second term is at least

$$
\frac VN\left(1-\frac1N\right)^2
\ge D_m\left(\frac{m-4}{m-3}\right)^2
\ge m^3.
\tag{17}
$$

The last inequality follows from

$$
(m+1)(m+2)(m-4)^2-m^2(m-3)^2
=m^3-15m^2+32m+32>0.
$$

Consequently, on $a:T=\operatorname{Bl}_{\{q_1,\ldots,q_N\}}X\to X$,

$$
\boxed{P=a^*H-m\sum_iE_i\text{ is nef and big}.}
\tag{18}
$$

Bigness follows from $P^3=V-Nm^3>0$. This proves nefness of the original order-$m$ point divisor; it does not assert generation of $|P|$. The tuple is chosen in the same very-general locus supplied by (16), so there is no new uniformity assumption on the point configuration.

## An actual generated pencil

Return to $R=12$ as in (2). Since $K_T=2\sum E_i$, the divisor

$$
A_0=P+K_T=a^*H-(m-2)\sum_iE_i
\tag{19}
$$

is nef and big, and $A_0-K_T=P$ is nef and big. [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Tohoku Math. J. 61 (2009), Theorem 1.1 and Remark 1.2, printed p. 475](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1), gives the generated multiple

$$
\boxed{|kA_0|\text{ is free},\qquad
k=2^4\,4!\,(1+3)=1536.}
\tag{20}
$$

Here the theorem is applied to the smooth pair $(T,0)$, the nef Cartier divisor $A_0$, and parameter $a=1$. Its log-bigness condition is just bigness because the smooth pair has no log canonical centres. Generation is asserted for $kA_0$, not for $A_0$ or $P$.

Set

$$
D'=kA_0=ka^*H-b\sum_iE_i,\qquad
b=k(m-2),\qquad
A=K_T+D'=ka^*H-(b-2)\sum_iE_i.
\tag{21}
$$

Both $D'$ and $A$ are nef and big. For $A$, this follows directly from (18), since $(b-2)/k=m-2-2/k<m$. A general member $S\in|D'|$ is smooth. It is connected: nef-big vanishing gives $H^1(T,\mathcal O_T(-D'))=0$, and the restriction sequence then gives $H^0(S,\mathcal O_S)=\mathbf C$. Adjunction gives $K_S=A|_S$, which is nef and big. Thus $S$ is a smooth minimal surface of general type.

Choose a general pencil in $|D'|$. Its base curve is a smooth transverse complete intersection, and blowing it up gives

$$
\pi:W'\longrightarrow T,\qquad
g':W'\longrightarrow\mathbf P^1,\qquad
F'=g'^*\mathcal O(1).
$$

Its general fibres are the connected smooth surfaces just described. If $G$ is the base-curve exceptional divisor, then

$$
F'=\pi^*D'-G,\qquad
K_{W'}=\pi^*K_T+G,
\qquad
\boxed{L'=K_{W'/\mathbf P^1}=\pi^*A+F'.}
\tag{22}
$$

In particular $L'$ is nef. Applying the accepted log abundance theorem to one half of four smooth fibres makes it semiample. This establishes an actual nef relative-canonical model, with no unresolved residual base ideal.

## The second moment controls the model and the third moment restores the source

The generic fibre has

$$
v'=K_S^2=A^2D'=k^3V-Nb(b-2)^2.
\tag{23}
$$

Since $(F')^2=0$, equation (22) gives

$$
\begin{aligned}
(L')^3&=A^3+3A^2D',\\
A^3-v'&=2N(b-2)^2.
\end{aligned}
$$

These are exactly (3). The relative-canonical volume theorem still gives $(L')^3\le6v'$, so

$$
N(b-2)^2\le v',\qquad
\boxed{k^3V\le(b+1)v'
\le3v'+\frac{(v')^{3/2}}{\sqrt N}.}
\tag{24}
$$

The final inequality uses $b\le2+\sqrt{v'/N}$. Thus the model controls the second multiplicity moment $N(b-2)^2$, whereas recovery of the source restores the third-order term $Nb(b-2)^2$. A bound for $b$ would give a linear reverse inequality; a sufficiently stronger point-count bound relative to $v'$ would also improve the exponent. Neither follows solely from (24).

For completeness, the actual construction has the two-sided scale (4). Let $s=m-2$. Then

$$
v'=k^3(V-Ns^3)+4k^2Ns^2-4kNs.
\tag{25}
$$

Since $ks\ge1$, the final two terms have nonnegative sum. Also

$$
V-Ns^3\ge V\frac{9m^2-10m+8}{D_m}
\ge\frac{7V}{m}\ge7V^{3/4}.
\tag{26}
$$

The middle inequality follows from $2m^2-31m-6>0$ for $m\ge27$. This proves the lower bound in (4).

For the upper bound, the already established scalar estimate in the sublinear-pencil construction gives $V-Nms^2<10V^{3/4}$. Since $Ns^2\le V/m<(28/27)V^{3/4}$,

$$
\begin{aligned}
V-Ns^3&=(V-Nms^2)+2Ns^2
<\frac{326}{27}V^{3/4},\\
v'&<\left(\frac{326}{27}k^3+\frac{112}{27}k^2\right)V^{3/4}
<17k^3V^{3/4}.
\end{aligned}
\tag{27}
$$

No freeness, ordinary-singularity, or base-curve assumption on the original order-$m$ pencil was used to construct this different generated pencil. Its trace is $kH$, as stated; it is not an integral movable-volume decrease.

## The extracted surface survives and the boundary wall tends to zero

The general base curve in (22) meets each $E_i\simeq\mathbf P^2$ in $b^2$ distinct transverse points, because $D'|_{E_i}=\mathcal O_{\mathbf P^2}(b)$. Let $\widetilde E_i\subset W'$ be its strict transform, with plane line class $h$ and exceptional curve classes $e_j$. Then

$$
F'|_{\widetilde E_i}=bh-\sum_{j=1}^{b^2}e_j,
\qquad
L'|_{\widetilde E_i}=(2b-2)h-\sum_{j=1}^{b^2}e_j,
$$

and hence

$$
\boxed{(L')^2\widetilde E_i
=(2b-2)^2-b^2=(b-2)(3b-2)>0.}
\tag{28}
$$

Since $L'$ is semiample, every $\widetilde E_i$ maps onto a surface on its canonical model. It is therefore an actual extracted prime over the smooth source, not an exceptional surface that disappears when the canonical model is taken. The total degree of these marked surfaces with respect to the rational canonical polarization is $N(b-2)(3b-2)$, of second-moment size. Equation (3) still requires the third-moment contribution to recover the source.

There is also a direct obstruction to repairing this using only a fixed boundary denominator or Cartier index. Choose the strict transform $\ell\subset\widetilde E_i$ of a general plane line avoiding the $b^2$ base points, and let $\Delta'=\frac12(F'_1+F'_2+F'_3+F'_4)$. Then

$$
K_{W'}\ell=-2,\qquad
F'\ell=b,\qquad
\boxed{(K_{W'}+\lambda\Delta')\ell=-2+2\lambda b.}
\tag{29}
$$

The numerical wall on these curves is $\lambda=1/b$. The initial canonical divisor is Cartier and the log-smooth boundary has fixed coefficient $1/2$, but neither datum bounds this wall away from zero as the source parameter grows. This calculation concerns the generated model (22); no claim is made that a general exceptional line avoids the residual base of an arbitrary original high-jet pencil.

## Remaining recovery problem

The complete relative pluricanonical system, its fixed multiples, and its full log canonical model preserve the tautological source class $2nD$. The generated construction further shows that freeness, nef relative canonical divisor, fixed boundary denominator, and control of the marked exceptional second moment do not themselves remove the critical recovery factor. The exact missing operation is either a different integral movable source class, or an additional geometric restriction on the surviving extraction multiplicities that strengthens (24) beyond the critical scale.

These conclusions do not disprove a universal reverse inequality $V\le C\nu_{\rm surf}(X)^a$ with $a<4/3$, nor do they prove an unbounded source family. They identify why the present sublinear pencil construction and its canonical model do not establish such an inequality on their own. No unrestricted Hodge bound follows here.
