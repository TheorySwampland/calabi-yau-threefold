# Betti bound for a moving K3 cap

This note proves a uniform Betti bound for the moving-anticanonical part of the smooth K3-cap problem. It uses the boundedness theorem for fibered Calabi–Yau threefolds of Engel–Filipazzi–Greer–Mauri–Svaldi. It does not prove boundedness of the rigid-anticanonical cap class or of all Calabi–Yau threefolds.

## Theorem

Let $V$ be a smooth connected projective complex threefold and let $S\subset V$ be a smooth K3 surface such that

\[
S\sim-K_V,
\qquad
H^1(V,\mathcal O_V)=H^2(V,\mathcal O_V)=0.
\tag{MK1}
\]

Write $D=-K_V$ and $N=\mathcal O_S(S)$. Suppose that

\[
N\text{ is not big},
\qquad
h^0(V,\mathcal O_V(D))\geq2.
\tag{MK2}
\]

There is a constant $B_{\mathrm{mov}}$, independent of $V,S,N$, such that

\[
\sum_{j=0}^{6}b_j(V)\leq B_{\mathrm{mov}}.
\tag{MK3}
\]

The constant is non-effective here. More precisely, one constructs a fibered normal projective Calabi–Yau threefold $Y$, with canonical singularities and $K_Y\sim0$, and obtains degreewise inequalities

\[
b_j(V)\leq\dim_{\mathbb Q}IH^j(Y,\mathbb Q).
\tag{MK4}
\]

The theorem applies to the smooth caps in [the cap reduction](cap-boundedness.md). Its moving hypothesis is equivalent to effectiveness of the normal bundle, because restriction gives

\[
0\longrightarrow\mathbb C\longrightarrow H^0(V,\mathcal O_V(D))
\longrightarrow H^0(S,N)\longrightarrow0.
\tag{MK5}
\]

Consequently, after this result and [the big-cap obstruction](big-cap-obstruction.md), the remaining smooth K3-cap branch has $h^0(V,-K_V)=1$ and $H^0(S,N)=0$.

## Anticanonical dimension

For every positive integer $m$, the divisor sequence of the original smooth boundary is

\[
0\longrightarrow\mathcal O_V((m-1)D)
\longrightarrow\mathcal O_V(mD)
\longrightarrow N^{\otimes m}\longrightarrow0.
\tag{MK6}
\]

Thus

\[
h^0(V,mD)
\leq1+\sum_{a=1}^{m}h^0(S,N^{\otimes a}).
\tag{MK7}
\]

Since $N$ is not big on a surface, its Iitaka dimension is at most one, or its positive powers have no sections. The usual section-growth estimate therefore gives $h^0(S,N^{\otimes a})=O(a)$. Equation (MK7) yields $h^0(V,mD)=O(m^2)$, so $D$ is not big. On the other hand, two independent sections of $D$ have nonconstant ratio; their degree-$m$ monomials give $m+1$ independent sections. Therefore

\[
1\leq\kappa(V,D)\leq2.
\tag{MK8}
\]

This argument controls the complete anticanonical section ring, rather than only the image of a selected pencil.

## Small anticanonical MMP

The linear system $|D|$ contains the given smooth prime divisor $S$. Smoothness and geometric connectedness hold on an open neighborhood of this member in the universal divisor family. Choose two distinct smooth prime members $S_0,S_1\in|D|$, and set

\[
\Delta=\tfrac12(S_0+S_1).
\tag{MK9}
\]

Each smooth pair $(V,S_i)$ has nonnegative discrepancies for exceptional divisors. Averaging the two discrepancy formulas shows the same assertion for $(V,\Delta)$. Its boundary coefficients are $1/2$, so the pair is klt. Choose a sufficiently small positive rational number $\varepsilon$, depending on this pair, such that

\[
B=(1+\varepsilon)\Delta\text{ is klt},
\qquad
K_V+B\sim_{\mathbb Q}\varepsilon D.
\tag{MK10}
\]

No uniform lower bound for $\varepsilon$ is needed; the two smooth members may be tangent.

Run the three-dimensional klt MMP for $K_V+B$. Existence and termination of the required flips are [Kollár et al., *Flips and abundance*, Proposition 6.15, p. 86](https://numdam.org/item/AST_1992__211__1_0.pdf). The final nef log canonical divisor is semiample by [Keel–Matsuki–McKernan, Theorem 1.1](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf), with [Matsuki's correction](https://arxiv.org/abs/math/0302360).

Every step is small. Indeed, $S_0,S_1$ show that $|D|$ has no fixed prime divisor. This remains true after a small birational modification: normality identifies sections of the corresponding rank-one reflexive sheaves across the common codimension-one open set. If a $D$-negative divisorial contraction had exceptional divisor $E$, its contracted curves covering $E$ would have negative intersection with every member of $|D|$. Each such curve must lie in every member, forcing $E$ to be fixed, a contradiction. A fiber-type contraction is excluded in the same way by curves covering the whole threefold, or by pseudoeffectivity of $K+B$.

One therefore obtains a finite sequence of flips

\[
V=V_0\dashrightarrow V_1\dashrightarrow\cdots\dashrightarrow V_r=W,
\tag{MK11}
\]

where all $V_i$ are projective, $\mathbb Q$-factorial and klt, and

\[
D_W=-K_W\text{ is semiample}.
\tag{MK12}
\]

All divisorial sections, including sections of each positive multiple, are preserved by (MK11). In particular the anticanonical section rings and their Iitaka dimensions agree. Equations (MK8) and (MK12) give a morphism with connected fibers

\[
f:W\longrightarrow T,
\qquad
1\leq\dim T=\kappa(V,D)\leq2.
\tag{MK13}
\]

The small modifications do not need to preserve smoothness or terminality. Their klt property suffices for the following topological argument.

## Intersection cohomology under a small map

**Lemma.** Let $X$ be a normal complex threefold with quotient singularities away from a finite set. If $g:X\to Z$ is a proper small birational morphism onto a normal threefold, then

\[
Rg_*IC_X\simeq IC_Z.
\tag{MK14}
\]

Here the intersection complex is normalized by $IC_X=\mathbb Q_X[3]$ when $X$ is smooth. In particular, a small birational correspondence consisting of two such morphisms preserves rational intersection cohomology.

**Proof.** A complex finite quotient of a smooth space is a rational homology manifold. Thus $IC_X\simeq\mathbb Q_X[3]$ outside a finite set. The intersection-complex support conditions imply that its only possibly nonzero cohomology sheaves are in degrees $-3,-2,-1$, and the latter two are supported on finitely many points. These support conditions and the intermediate-extension characterization are recalled in [de Cataldo–Migliorini, §3.8](https://arxiv.org/pdf/math/0306030).

A proper small birational morphism of normal threefolds is an isomorphism away from finitely many points of the target, with fibers of dimension at most one. For such a fiber $F=g^{-1}(z)$, use

\[
E_2^{a,b}=H^a(F,\mathcal H^b(IC_X)|_F)
\Longrightarrow\mathbb H^{a+b}(F,IC_X|_F).
\tag{MK15}
\]

When $b=-3$, constructible cohomology on the curve $F$ vanishes for $a>2$. When $b=-2,-1$, the coefficient sheaf is point-supported and has no positive-degree cohomology. All terms therefore have $a+b\leq-1$. Proper base change gives

\[
H^j(i_z^*Rg_*IC_X)=0\qquad(j\geq0).
\tag{MK16}
\]

The complex $Rg_*IC_X$ is self-dual, by properness and self-duality of $IC_X$. Hence its costalks at these points vanish in degrees at most zero. Together with its known restriction on the isomorphism locus, these strict stalk and costalk bounds characterize the intermediate extension. This proves (MK14). $\square$

The lemma applies to every $V_i$ in (MK11): klt varieties have quotient singularities in codimension two by [Greb–Kebekus–Kovács–Peternell, Proposition 9.4 in arXiv v4](https://arxiv.org/pdf/1003.2913v4) (Proposition 9.3 in the linked [published manuscript](https://sites.math.washington.edu/~kovacs/current/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf)). Applying it on both sides of each flip yields

\[
H^j(V,\mathbb Q)=IH^j(V,\mathbb Q)\simeq IH^j(W,\mathbb Q).
\tag{MK17}
\]

The codimension-two quotient hypothesis is included explicitly. A bare dimension count for an arbitrary singular source would not justify (MK14).

## Double cover

Construct the cover before running the MMP. Choose defining sections $s_i\in H^0(V,\mathcal O_V(D))$ for $S_i$, and let

\[
\pi_0:Y_0=\operatorname{Spec}_V(\mathcal O_V\oplus\mathcal O_V(-D))
\longrightarrow V,
\tag{MK18}
\]

where multiplication on the second summand is defined by $s_0s_1\in H^0(V,\mathcal O_V(2D))$. Its function field is the quadratic extension obtained by adjoining $\sqrt{s_1/s_0}$. The reduced branch divisor $S_0+S_1$ makes $Y_0$ normal; its odd branch multiplicities make the cover connected. The double-cover canonical-bundle formula gives

\[
K_{Y_0}\sim\pi_0^*(K_V+D)\sim0,
\qquad
(\pi_0)_*\mathcal O_{Y_0}=\mathcal O_V\oplus\omega_V.
\tag{MK19}
\]

Moreover, $Y_0$ is canonical. For a divisorial valuation upstairs, the finite-cover discrepancy formula is

\[
A(F;Y_0)=e(F/E)A(E;V,\Delta),
\tag{MK20}
\]

where $A=a+1$ is the log discrepancy. If $F$ is exceptional over $Y_0$, then $E$ is exceptional over $V$, since a finite map preserves codimension of centers. The canonical exceptional discrepancies of $(V,\Delta)$ give $A(E;V,\Delta)\geq1$, and hence $A(F;Y_0)\geq1$. The cover is Gorenstein, so (MK19) is a Cartier linear equivalence.

Now let $Y$ be the normalization of $W$ in the same quadratic function field. Then

\[
\pi:Y\longrightarrow W
\tag{MK21}
\]

is a finite degree-two morphism, and $Y_0\dashrightarrow Y$ is small. Indeed, normalizing the common open set of the small correspondence $V\dashrightarrow W$ produces a common open set upstairs whose complements still have codimension at least two.

A rational volume form trivializing $K_{Y_0}$ has zero divisor on $Y$, because every prime divisor is visible on that common open set. Thus $K_Y\sim0$ is Cartier even if $K_W$ is not Cartier. On a common resolution, the two zero canonical divisors pull back to the same divisor. All discrepancies therefore agree, and $Y$ is canonical.

By (MK1), (MK19), and Serre duality,

\[
H^1(Y_0,\mathcal O_{Y_0})=H^2(Y_0,\mathcal O_{Y_0})=0.
\tag{MK22}
\]

Canonical singularities are rational, so these vanishings pass through a common smooth resolution to $Y$. The extension theorem for reflexive differentials, [Greb–Kebekus–Kovács–Peternell, Theorem 1.4](https://arxiv.org/pdf/1003.2913v4), then gives

\[
H^0(Y,\Omega_Y^{[1]})=H^0(Y,\Omega_Y^{[2]})=0.
\tag{MK23}
\]

Hence $Y$ is Calabi–Yau in the precise sense of [Engel–Filipazzi–Greer–Mauri–Svaldi, Definition 2.1](https://arxiv.org/html/2507.00973v1#S2.SS1).

The composite $f\circ\pi:Y\to T$ has image dimension one or two by (MK13). Its Stein factorization supplies a fibration $Y\to T'$, where $T'\to T$ is finite and $1\leq\dim T'\leq2$. This construction needs no resolution of the rational map defined by the branch pencil.

## Boundedness transfer

For any finite surjective morphism of normal projective varieties of the same dimension, the target intersection complex is a direct summand of the pushforward of the source intersection complex over $\mathbb Q$. To see this, restrict to a dense smooth open set over which the map is étale. The permutation local system has the constant local system as a direct summand, split by the averaged trace. The decomposition theorem extends this summand to the target intersection complex; see [de Cataldo–Migliorini, Theorem 2.3.3](https://arxiv.org/pdf/math/0306030). In our case,

\[
IH^j(W,\mathbb Q)\text{ is a direct summand of }IH^j(Y,\mathbb Q).
\tag{MK24}
\]

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8) states that Calabi–Yau threefolds admitting a fibration form a bounded family. The statement includes canonical models, with no terminal or $\mathbb Q$-factorial requirement; the distinction is discussed immediately afterward in Remark 8.4.

A finite type projective bounding family has a finite algebraic stratification of its base on which the fibers are topologically locally trivial. For example, use [de Cataldo–Migliorini, Theorem 3.2.3](https://arxiv.org/pdf/math/0306030). The intersection Betti numbers therefore have a finite maximum. Let $B_{\mathrm{mov}}$ bound their sum over this family. Combining (MK17) and (MK24) proves (MK3) and (MK4). $\square$

## Scope

The proof bounds the topology of each cap before any gluing or smoothing. It requires neither a bound on the number of flips nor a bound on the Cartier index of the final anticanonical divisor. It uses boundedness of fibered Calabi–Yau threefolds only after proving that the complete anticanonical system has Iitaka dimension one or two.

The [nef isotropic cap bound](nef-isotropic-k3-cap-bound.md) is a special case. Rigid caps with $H^0(S,N)=0$ are not treated by this construction: their anticanonical system supplies no second smooth branch member. The indefinite-normal survivor in [K3 interface propagation](k3-interface-propagation.md) therefore remains within the unresolved branch.
