# Integral nef repair from a Du Val member

Date: 2026-11-01. Seventh-batch deduction from `83cd588`. An actual normal Du Val member suffices for the integral repair previously proved only for a smooth member. The construction blows up the negative curves themselves. Their images remain smooth even when they pass through surface singularities, and the surface stays Du Val after each blowup. On one fixed minimal resolution, each step adds an effective integral root cycle. This preserves the threefold cube and canonical intersection and proves termination without bounding the number or type of the Du Val points. New deductions await separate mathematical review.

## Actual input and output

Use the actual elliptic blowup from [elliptic-surface-reflection.md](elliptic-surface-reflection.md):

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,\qquad
P=\pi^*H,\qquad E=\operatorname{Exc}(\pi),\qquad
M=P-E,\qquad Q=P-2E.
$$

Here $X$ is a smooth strict projective CY threefold, $C$ is a supplied smooth elliptic curve with $HC=1$ and $\deg N_{C/X}=0$, and $K_W=E$. Assume

$$
\boxed{M\text{ is nef},\qquad V:=H^3>45,\qquad
S\in|Q|\text{ is integral, normal, and Du Val}.}
\tag{1}
$$

**Theorem.** A finite sequence $g:T\to W$ of ordinary blowups along smooth rational curves produces an integral nef-big Cartier divisor $A$, the actual strict transform of $S$, such that

$$
\boxed{A^3=V-12,\qquad K_TA^2=4,\qquad
K_T+A=g^*M,\qquad\operatorname{vol}(K_T+A)=V-3.}
\tag{2}
$$

The surface $A$ remains normal with Du Val singularities. Its degree-one complete section space is the transported $H^0(W,Q)=H^0(X,HI_C^2)$, and the complete adjoint ring is $R(W,M)$. In particular,

$$
\beta(X)\le V-3,\qquad\gamma(X)\le2V-20.
\tag{3}
$$

The theorem does not require a uniform bound for the number of blowups. It does not resolve every surface singularity in the ambient threefold, and does not recover a new complete divisor on a smooth CY flop model.

## The fixed minimal resolution

Let $f_0:\widetilde S\to S$ be the minimal resolution, and put

$$
K=K_{\widetilde S},\qquad B_0=f_0^*(K_W|_S).
$$

Du Val crepancy and adjunction give

$$
\boxed{K=f_0^*(M|_S)\text{ nef-big},\qquad
K^2=V-5=:s>40,\qquad B_0^2=-1,\qquad KB_0=3.}
\tag{4}
$$

Suppose at some stage a smooth projective threefold $T_i$ contains a normal Du Val surface $S_i\in|Q_i|$, with

$$
K_{T_i}+Q_i=g_i^*M.
\tag{5}
$$

We will prove that the same $\widetilde S$ is its minimal resolution, and that

$$
B_i=f_i^*(K_{T_i}|_{S_i}),\qquad
B_i^2=-1,\qquad KB_i=3.
\tag{6}
$$

The numerical surface argument of [elliptic-plane-curve.md](elliptic-plane-curve.md) therefore applies at every stage. If an integral curve $D\subset S_i$ is $Q_i$-negative, write $\overline D$ for its strict transform and

$$
k=K\overline D\ge0,\qquad m=B_i\overline D\ge k+1.
$$

Hodge index and adjunction give

$$
s(m^2-k-2)\le k^2+6km+9k+18.
$$

Since $s>40$, this forces

$$
\boxed{k=0,\qquad m=1,\qquad
\overline D^2=-2,\qquad\overline D\simeq\mathbf P^1.}
\tag{7}
$$

The new issue is that $D$ initially lies on a singular surface. Its smoothness in the ambient threefold is supplied next, rather than assumed.

## A canonical-null curve has smooth image on a Du Val partial resolution

**Lemma.** Let $f:\widetilde S\to S_i$ be a crepant resolution of a normal Du Val surface with $K_{\widetilde S}$ nef-big. If $\overline D$ is a nonexceptional smooth rational $(-2)$-curve with $K_{\widetilde S}\overline D=0$, then $f|_{\overline D}$ is an isomorphism onto a smooth rational curve.

**Proof.** Fix a singular point $z\in S_i$ met by the image, and let $Z_z$ be its fundamental cycle on the exceptional locus. For a Du Val point,

$$
Z_z^2=-2,\qquad KZ_z=0.
$$

The Hodge-index form is negative definite on the numerical orthogonal complement of the nef-big $K$. The nonzero effective divisor $\overline D+Z_z$ lies in that complement, so

$$
0>(\overline D+Z_z)^2=-4+2\overline D Z_z.
$$

As the curve meets this exceptional fibre, the positive integer $\overline D Z_z$ is consequently one.

The needed local multiplicity statement is [Brevik, *Curves on normal rational cubic surfaces*, Proposition 5.3, p.91](https://msp.org/pjm/2007/230-1/pjm-v230-n1-p05-s.pdf#page=20). Despite the paper's global title, that proposition is stated for any rational double point: the multiplicity of the image of a nonexceptional smooth curve is its intersection with the fundamental cycle. Its proof uses Artin's equality $\mathfrak m_z\mathcal O_{\widetilde S}=\mathcal O_{\widetilde S}(-Z_z)$. The latter equality is also explicit in [Lipman, *Rational singularities with applications to algebraic surfaces and unique factorization*, proof of Theorem 27.1, p.276](https://www.numdam.org/article/PMIHES_1969__36__195_0.pdf#page=82).

Thus the image has multiplicity one at $z$ and is smooth there. The equality $\overline D Z_z=1$ also gives a unique preimage point, with simple contact. Away from the surface singularities, $f$ is an isomorphism. It follows that the finite birational map from $\overline D$ onto its image is an isomorphism. $\square$

Applied to (7), this makes every negative curve $D$ a smooth rational ambient blowup centre. Moreover

$$
K_{T_i}D=1,\qquad Q_iD=-1,\qquad
\deg N_{D/T_i}=2g(D)-2-K_{T_i}D=-3.
\tag{8}
$$

No classification of all curves through Du Val points is being assumed. The small intersection with each fundamental cycle is forced by the complete canonical-null intersection form.

## Blowing up the curve preserves the Du Val surface

Blow up the actual smooth curve from (8):

$$
\rho_i:T_{i+1}=\operatorname{Bl}_D T_i\longrightarrow T_i,
\qquad F_i=\operatorname{Exc}(\rho_i),\qquad
Q_{i+1}=\rho_i^*Q_i-F_i.
\tag{9}
$$

The divisor $Q_{i+1}$ is the strict transform $S_{i+1}$ of $S_i$. The normal surface $S_i$ is smooth at the generic point of $D$, so its generic multiplicity along the centre is exactly one. The ordinary blowup formula gives the exact identity

$$
\boxed{K_{T_{i+1}}+S_{i+1}
=\rho_i^*(K_{T_i}+S_i).}
\tag{10}
$$

Inversion of adjunction makes $(T_i,S_i)$ purely log terminal because $S_i$ is klt; this is the same input used in [elliptic-wall-trace.md](elliptic-wall-trace.md), and is stated in [Kollár, *Families of varieties of general type*, Theorem 11.17.1](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf#page=417). In (10), the exceptional boundary coefficient is zero. Discrepancies are therefore unchanged, and $(T_{i+1},S_{i+1})$ is again purely log terminal. Its coefficient-one component is normal, and adjunction makes it klt. As a Cartier hypersurface in the smooth threefold, it is Gorenstein; its discrepancies are integral, so it is canonical. Thus $S_{i+1}$ is again Du Val.

The restricted map $S_{i+1}\to S_i$ is crepant. Composing its minimal resolution with that map gives a crepant resolution of $S_i$. A crepant resolution of a Du Val surface is its unique minimal resolution: any additional blowup of a smooth surface has a positive canonical discrepancy. Consequently all stages are dominated by the same $\widetilde S$ and have the same canonical class $K$ there.

This is the step that avoids ambient point resolutions. The strict surface can remain singular at unrelated Du Val points throughout the entire repair.

## The correction is an integral root cycle

Pull back the effective Cartier divisor $F_i|_{S_{i+1}}$ to $\widetilde S$ and call the result $Z_i$. Equivalently,

$$
I_D\mathcal O_{\widetilde S}=\mathcal O_{\widetilde S}(-Z_i).
$$

The ideal is invertible there because the fixed resolution factors through the actual ambient blowup. The cycle $Z_i$ is integral and effective, with coefficient one on $\overline D$. Its other components lie over the Du Val points on $D$. Every component is $K$-null. Formula (10) gives

$$
\boxed{B_{i+1}=B_i+Z_i.}
\tag{11}
$$

The exact intersection calculation is especially simple. For a curve blowup, $F_i^2\rho_i^*L=-LD$ and $F_i^3=-\deg N_{D/T_i}$. With $d=Q_iD=-1$, $k=K_{T_i}D=1$, and $n=\deg N_{D/T_i}=-3$, projection formula on the surface gives

$$
\begin{aligned}
Z_i^2&=F_i^2(\rho_i^*Q_i-F_i)=-d+n=-2,\\
B_iZ_i&=(\rho_i^*K_{T_i})F_i(\rho_i^*Q_i-F_i)=k=1,\\
KZ_i&=(\rho_i^*g_i^*M)F_i(\rho_i^*Q_i-F_i)=g_i^*M\cdot D=0.
\end{aligned}
\tag{12}
$$

Therefore (11) is precisely the root reflection $B_i\mapsto B_i+(B_iZ_i)Z_i$. It preserves $B_i^2=-1$ and $KB_i=3$. The correction is generally a reducible root, not just the strict transform of the chosen curve.

The ambient cubic and canonical intersection are preserved as well:

$$
\begin{aligned}
Q_{i+1}^3-Q_i^3&=-3d+n=0,\\
K_{T_{i+1}}Q_{i+1}^2-K_{T_i}Q_i^2&=-k+2d-n=0.
\end{aligned}
\tag{13}
$$

These identities hold even though the chosen curve is not Cartier on the singular surface.

## Finite termination on the fixed surface

The smooth minimal surface $\widetilde S$ has only finitely many $K$-null curves. A decomposition of a positive multiple of $K$ into an ample rational divisor plus an effective divisor puts every such curve in the finite support of the latter. Each is a smooth rational $(-2)$-curve by adjunction.

Their classes generate a negative definite integral lattice $\Lambda$. Numerical independence follows as in the smooth-surface repair: a relation would separate into disjoint nonzero effective divisors with equal numerical class, giving a nonnegative square in $K^\perp$, contrary to Hodge index.

At every step $B_{i+1}-B_i=Z_i\in\Lambda$, and (12) preserves the square of the projection of $B_i$ to $\Lambda_{\mathbf R}$. A bounded sphere in a negative definite lattice coset contains only finitely many points. Fix an ample integral divisor $A_{\widetilde S}$ on $\widetilde S$. Since $Z_i$ is effective and nonzero,

$$
A_{\widetilde S}B_{i+1}>A_{\widetilde S}B_i.
$$

Thus no projected class, and hence no full numerical class $B_i$, can recur. The process terminates. At termination the effective divisor $Q_N=S_N$ has no negative curve inside itself. Curves outside it already have nonnegative intersection with an effective Cartier divisor. Hence $Q_N$ is nef.

At any one stage the previous at-most-two calculation still bounds the number of negative curves, but termination does not require a bound for the number of stages, the total root rank, or the Du Val indices. Singularities away from the selected curves need not be touched.

## A local model showing the full correction

For a concrete local description, take

$$
S=(xy=z^{n+1})\subset\mathbf A^3,\qquad
D=(x=z=0).
$$

Blowing up the smooth ambient curve $D$ has charts $z=xt$ and $x=zs$. The strict transforms are

$$
y=x^n t^{n+1},\qquad sy=z^n.
$$

The first chart is smooth and the second has type $A_{n-1}$, with the smooth convention when $n=1$. This is a crepant partial resolution of the surface inside a smooth ambient blowup.

On the original minimal resolution the pulled-back ideal has cycle

$$
Z_i=\overline D+E_1+\cdots+E_n,
$$

where $\overline D$ meets an end of the $A_n$ chain. In the global canonical-null setting its square is $-2$, as (12) proves. Adding only $\overline D$ would omit the exceptional contribution and would give the wrong update of $B_i$ at a singular point.

## Completion of the numerical statement and its limit

Initially $Q^3=V-12$ and $K_WQ^2=4$. Equation (13) preserves both values. The final nef divisor therefore has positive cube and is big. Equation (10) gives $K_T+A=g^*M$, whose volume is $M^3=V-3$.

Every section of $Q_i$ vanishes along the chosen curve, because $Q_i|_D=\mathcal O_{\mathbf P^1}(-1)$. Hence $H^0(I_D(Q_i))=H^0(Q_i)$; the blowup identity transports the whole degree-one section space to $Q_{i+1}$. The adjoint identity preserves every graded piece of the complete adjoint ring. This proves (2)–(3) and the stated section-space claim.

The theorem strengthens the earlier smooth-member repair to the actual Du Val-member gate, without the cube loss caused by unrelated ambient point resolutions. Existence of such a member is still required. The resulting integral nef divisor is on a non-CY blowup, and the known unchanged-trace recovery does not turn its smaller adjoint volume into a smaller complete source polarization. No universal bound for $V$, $\gamma$, or the Hodge sum follows from this repair alone.
