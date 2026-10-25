# Symbolic fiber and global smoothing

Date: 2026-10-25. Status: a new volume bound for a rational surface fibration of the primitive rank-one source, closing the determinant surface-image branch at \(H^3\le8208\), and an exact global smoothing criterion for the isolated anti-invariant contraction. These deductions await independent review. They do not bound the remaining three-dimensional determinant-image branch or establish deformation finiteness.

Continuation: [finite determinant selection](general-determinant-finite-selection.md) constrains the generic degree of the remaining three-dimensional determinant image and records the associated image and base-divisor inequalities. These conclusions do not bound primitive volume or remove the entire base locus.

## Rational-fibration bound

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be a numerically primitive ample line bundle. Put \(d=H^3\). Suppose there is a dominant rational map from \(X\) to a projective surface. Resolve the map and take its Stein factorization:

\[
\pi:T\longrightarrow X,\qquad f:T\longrightarrow S.
\tag{1}
\]

Here \(T\) is smooth, \(S\) is normal, and a general fiber \(F\) of \(f\) is a smooth connected curve. Its image \(C=\pi(F)\subset X\) is integral, and

\[
\nu=\pi|_F:F\longrightarrow C
\]

is its normalization. Write \(q=H.C\).

**Theorem.** With

\[
m=\left\lceil\frac{3q}{2}\right\rceil,
\]

one has

\[
\boxed{d\le 2q\,m(m+1).}
\tag{2}
\]

The theorem allows singular fiber closures and ramified normalization maps. It imposes no local-generator bound on \(\mathcal I_C\). Freeness of \(H\) is not needed.

The proof uses actual symbolic thickenings on \(X\) and the established [source-curve criterion](general-small-wall-continuation.md#a-source-curve-obstruction):

\[
\Gamma\subset X\ \text{nonempty pure locally CM},\qquad
H^0(\omega_\Gamma(-H))\ne0
\quad\Longrightarrow\quad
d\le4H.\Gamma.
\tag{3}
\]

## Ramification and discrepancy

Choose (1) to resolve the base ideal as well as the rational map. Since \(X\) is smooth with trivial canonical bundle,

\[
K_T=\sum_E a_EE,\qquad a_E\in\mathbb Z_{>0},
\tag{4}
\]

where the sum runs over the \(\pi\)-exceptional prime divisors.

Choose \(F\) general enough to avoid every exceptional divisor vertical over \(S\), every intersection of distinct exceptional divisors, and the exceptional divisors' singular loci. For each exceptional divisor dominating \(S\), the generically finite map \(E\to S\) is étale over a dense open set. Thus \(F\) meets each such divisor transversely at general points.

At least one exceptional divisor dominates \(S\). Indeed, take an ample free line bundle \(Q\) on \(S\). The pullback system defines a movable divisor class \(kH\) on \(X\), with \(k>0\), and resolution gives the numerical equality

\[
\pi^*(kH)=f^*Q+E_Q
\tag{5}
\]

with \(E_Q\) effective and \(\pi\)-exceptional. If all exceptional divisors were vertical, the general \(F\) would avoid them. Intersecting (5) with \(F\) would give \(kq=0\), a contradiction. The same argument works if the divisor class on \(X\) differs from \(kH\) by a numerically trivial line bundle.

Let \(g=g(F)\), and define the effective ramification divisor \(R\) by

\[
\operatorname{im}\bigl(\nu^*\Omega_X^1\longrightarrow\Omega_F^1\bigr)
=\omega_F(-R).
\tag{6}
\]

The saturated conormal kernel

\[
0\longrightarrow K\longrightarrow\nu^*\Omega_X^1
\longrightarrow\omega_F(-R)\longrightarrow0
\tag{7}
\]

is a rank-two vector bundle. Since \(K_X\) is trivial,

\[
\det K=\omega_F^{-1}(R),\qquad
b:=-\deg K=2g-2-\deg R.
\tag{8}
\]

In particular, the ramification correction cannot be discarded when the fiber closure is singular.

**Lemma.** In this situation,

\[
\boxed{\deg R\le g-2,\qquad b\ge g\ge2.}
\tag{9}
\]

**Proof.** The differential of \(\pi\) embeds \(K\) generically isomorphically into

\[
\ker\bigl(\Omega_T^1|_F\longrightarrow\Omega_F^1\bigr)
\simeq\mathcal O_F^{\oplus2}.
\tag{10}
\]

For the sharper bound, take a general point \(z\in F\cap E\). Coordinates \((s,u,v)\) on \(T\) can be chosen with \(E=(s=0)\), \(f=(u,v)\), and \(F=(u,v)=\text{constant}\). The center \(\pi(E)\) has codimension at least two in smooth \(X\). At its general point choose two target coordinates \(x,y\) vanishing along that center. Write

\[
\pi^*x=s^{m_x}\alpha,\qquad
\pi^*y=s^{m_y}\beta,
\]

where \(m_x,m_y\ge1\) and \(\alpha,\beta\) are units at the chosen general point.

Put \(r_z=\operatorname{ord}_zR\). On \(F\), differentiation of these two expressions gives

\[
r_z\le m_x-1,\qquad r_z\le m_y-1.
\tag{11}
\]

The \(u,v\) derivatives of \(\pi^*x\) have \(s\)-order at least \(m_x\), while the \(s\) derivative has order \(m_x-1\); likewise for \(y\). In each term of the three-by-three Jacobian determinant, at most one of these two rows uses the \(s\) column. Therefore its order along \(E\) satisfies

\[
a_E\ge m_x+m_y-1\ge2r_z+1.
\tag{12}
\]

Away from the exceptional locus, \(\pi\) is an isomorphism and \(R\) has no support. Adjunction for a smooth fiber, together with its transverse exceptional intersections, now gives

\[
\begin{aligned}
2g-2
&=K_T.F\\
&=\sum_{z\in F\cap\operatorname{Exc}(\pi)}a_{E(z)}\\
&\ge2\deg R+
\#\bigl(F\cap\operatorname{Exc}(\pi)\bigr).
\end{aligned}
\tag{13}
\]

The final cardinality is positive by (5). Since \(\deg R\) is integral, (13) implies \(\deg R\le g-2\), and then (8) gives \(b\ge g\ge2\). \(\square\)

## Symbolic jet

Let \(\mathcal I=\mathcal I_C\) and let \(\mathcal I^{(k)}\) denote its \(k\)-th symbolic power. For \(k\ge0\), set

\[
\mathcal G_k=\mathcal I^{(k)}/\mathcal I^{(k+1)},
\qquad \mathcal I^{(0)}=\mathcal O_X.
\]

**Lemma.** There is an injective map of coherent sheaves on \(C\)

\[
\boxed{\mathcal G_k\hookrightarrow
\nu_*\operatorname{Sym}^kK.}
\tag{14}
\]

Its cokernel has finite length.

**Proof.** For \(k=0\), use the normalization inclusion \(\mathcal O_C\hookrightarrow\nu_*\mathcal O_F\).

For \(k\ge1\), characteristic-zero differential characterization of symbolic powers says that every differential operator of order at most \(k-1\), applied to a local section of \(\mathcal I^{(k)}\), vanishes on \(C\). This is the Zariski–Nagata theorem in the form of [De Stefani–Grifo–Jeffries, Theorem 3.6](https://arxiv.org/pdf/1709.01049#page=7).

Consequently the \(k\)-th Taylor differential of such a section is coordinate independent after restriction to \(C\): all coordinate-change correction terms involve lower derivatives and vanish. It is \(\mathcal O_C\)-linear in the section and vanishes on \(\mathcal I^{(k+1)}\). After pulling back to \(F\), it defines a tensor in \(\operatorname{Sym}^k\nu^*\Omega_X^1\).

Differentiate the vanishing of each \((k-1)\)-st derivative along \(F\). The chain rule shows that contraction of the resulting \(k\)-tensor with \(d\nu\) vanishes in every slot. On the dense unramified locus, it therefore belongs to \(\operatorname{Sym}^kK\). Because (7) has a line-bundle quotient, \(\operatorname{Sym}^kK\) is a subbundle of \(\operatorname{Sym}^k\nu^*\Omega_X^1\). Membership extends across the ramification points; no pole is introduced there.

At the generic point of \(C\), the curve is regularly embedded and the resulting map is the usual conormal symmetric-power isomorphism. Moreover \(\mathcal G_k\) is torsion-free over the integral curve \(C\). To see this, if \(a\) is nonzero modulo \(\mathcal I\) and \(af\in\mathcal I^{(k+1)}\), then \(a\) is invertible at the generic point of \(C\), so the definition of symbolic power gives \(f\in\mathcal I^{(k+1)}\). The generically injective map thus has zero kernel. Both sides have generic rank \(k+1\), so the cokernel is finite-length. \(\square\)

The differential theorem supplies the lower-jet vanishing. The saturated-kernel construction, injection (14), and estimate below are the additional deductions here.

## Euler characteristic of the actual thickening

For \(m\ge1\), define

\[
C^{(m)}=V(\mathcal I^{(m)}),\qquad
M_m=\frac{m(m+1)}2,\qquad
T_m=\binom{m+1}{3}.
\tag{15}
\]

The symbolic power is primary to the prime ideal of \(C\). Hence \(C^{(m)}\) has no embedded point and is a pure Cohen–Macaulay curve. At the generic point, the codimension-two regular embedding gives

\[
H.C^{(m)}=M_mq.
\tag{16}
\]

The filtration by symbolic powers has graded pieces \(\mathcal G_k\), \(0\le k<m\). Formula (14) and finite-map Euler characteristic give

\[
\chi(\mathcal G_k)\le
\chi(F,\operatorname{Sym}^kK).
\]

For a rank-two bundle of degree \(-b\) on \(F\), Riemann–Roch reads

\[
\chi(F,\operatorname{Sym}^kK)
=(k+1)(1-g)-\frac{k(k+1)}2b.
\]

Summing yields

\[
\boxed{
\chi(\mathcal O_{C^{(m)}})
\le M_m(1-g)-T_mb.
}
\tag{17}
\]

This inequality retains all singularity corrections: the finite cokernels in (14) only decrease the left side.

Duality for a proper Cohen–Macaulay curve and (16)–(17) give

\[
\begin{aligned}
\chi\bigl(\omega_{C^{(m)}}(-H)\bigr)
&=-\chi\bigl(\mathcal O_{C^{(m)}}(H)\bigr)\\
&\ge M_m(g-1-q)+T_mb\\
&\ge M_m(1-q)+2T_m\\
&=\frac{M_m}{3}(2m+1-3q).
\end{aligned}
\tag{18}
\]

The curve duality used here applies to nonreduced Cohen–Macaulay curves; see [Stacks, §53.4](https://stacks.math.columbia.edu/tag/0E31).

For \(m=\lceil3q/2\rceil\), the final quantity is strictly positive. Thus \(H^0(\omega_{C^{(m)}}(-H))\ne0\). Apply (3) to the actual embedded curve \(C^{(m)}\):

\[
d\le4M_mq=2q\,m(m+1).
\]

This proves (2).

## Determinant surface image

Apply the theorem to the determinant subsystem

\[
W=\operatorname{im}\left(
\bigwedge^2V\longrightarrow H^0(X,2H)^-
\right)
\]

from [global elliptic pencil variation](general-elliptic-pencil-variation.md). The established [surface-image degree estimate](general-ulrich-fiber-selection.md#a-separate-bound-for-a-surface-determinant-image) gives

\[
d>351,\qquad \dim\psi_W(X)=2
\quad\Longrightarrow\quad
q=H.C\le12
\tag{19}
\]

for the general integral fiber closure after Stein factorization.

Taking \(m=18\) uniformly in this range, one has \(M_{18}=171\), \(T_{18}=969\), and

\[
\chi\bigl(\omega_{C^{(18)}}(-H)\bigr)
\ge171(1-12)+2\cdot969=57>0.
\]

Therefore

\[
\boxed{\dim\psi_W(X)=2\quad\Longrightarrow\quad d\le8208.}
\tag{20}
\]

The case \(d\le351\) already satisfies this conclusion. The former base-locus obstacle is handled by its discrepancy and ramification contribution, rather than by replacing the rational fibration with a morphism on a Calabi–Yau model. For \(d>8208\), the determinant map has three-dimensional image, since its curve-image case was already excluded.

## Global smoothing of the isolated anti-invariant contraction

There is a separate advance for the finite exceptional set identified in [anti-fiber Hilbert selection](general-antifiber-hilbert-selection.md).

Retain the persistent all-elliptic symplectic double-map setup, with

\[
L=q^*A,\qquad 2B=\sum_{i=1}^eE_i,\qquad N=2L-B.
\]

At the large volumes under consideration, the Stein factorization of the full anti-invariant morphism is a projective small crepant contraction

\[
\rho:Z\longrightarrow T
\tag{21}
\]

from smooth \(Z\) to a normal terminal Gorenstein Calabi–Yau threefold. Its exceptional fibers are finitely many disjoint reduced curves \(C_j\simeq\mathbb P^1\). They satisfy

\[
L.C_j=1,\qquad
N_{C_j/Z}\simeq
\mathcal O(-1)^{\oplus2}
\quad\text{or}\quad
\mathcal O\oplus\mathcal O(-2).
\tag{22}
\]

Write \(J_0\) for the first set and \(J_+\) for the second. The singularities indexed by \(J_0\) are precisely ordinary double points.

**Proposition.** The entire target \(T\) is smoothable if and only if

\[
\boxed{
\exists\ \sum_j a_j[C_j]=0\text{ in }H_2(Z,\mathbb C),
\qquad a_j\ne0\text{ for every }j\in J_0.
}
\tag{23}
\]

There is no nonvanishing requirement on the coefficients indexed by \(J_+\).

**Proof.** Form the analytic partial small resolution \(T'\to T\) resolving the ordinary double points and leaving the other singularities unresolved. It is obtained topologically from \(Z\) by collapsing precisely the disjoint curves indexed by \(J_+\). Their first homology vanishes, so the relative homology sequence gives

\[
H_2(T',\mathbb C)
\simeq H_2(Z,\mathbb C)/
\operatorname{span}\{[C_j]:j\in J_+\}.
\tag{24}
\]

[Namikawa, Theorem 2.5](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=12) characterizes smoothability by a relation among the exceptional curves of this node-only partial resolution with every nodal coefficient nonzero. Using (24) gives exactly (23). \(\square\)

In particular, if every exceptional fiber has normal bundle \(\mathcal O\oplus\mathcal O(-2)\), the entire target is smoothable. Arbitrary isolated deformation width at these nonnodal fibers does not add a support condition to (23).

## Incidence criterion and persistent node

Put

\[
\beta_j=(E_1.C_j,\ldots,E_e.C_j)\in\mathbb Z_{\ge0}^e.
\]

The actual geometry supplies

\[
\sum_i\beta_{ij}=4.
\tag{25}
\]

Indeed, no \(C_j\) is contained in an \(E_i\): a rational curve in the ruled surface over an elliptic center is a ruling fiber, whereas \(L.C_j=1\). Its intersections with the \(E_i\) are therefore nonnegative; \(N.C_j=0\) gives their sum.

The classes \(L,E_1,\ldots,E_e\) span \(\operatorname{NS}(Z)_\mathbb Q\). Since \(H^2(Z,\mathcal O_Z)=0\), divisor pairings detect rational curve homology. A relation \(\sum_j a_j\beta_j=0\) also has \(\sum_j a_j=0\) by (25), and hence kills the \(L\) pairing. Consequently the relation spaces of the \(\beta_j\) and the \([C_j]\) agree.

Thus (23) becomes the explicit criterion

\[
\boxed{
T\text{ is smoothable}
\iff
\beta_j\in\operatorname{span}_{\mathbb C}
\{\beta_\ell:\ell\ne j\}
\quad\text{for every }j\in J_0.
}
\tag{26}
\]

For the reverse implication, choose a relation nonzero at each prescribed nodal coordinate. A general linear combination of these finitely many relations is nonzero at all those coordinates simultaneously.

In particular, smoothability follows if every nodal class is repeated by another exceptional curve, or if the nonnodal classes span the whole exceptional-class space. Merely having some repeated class is insufficient.

Let \(K_0\subset J_0\) consist of the nodal columns outside the span of all the other columns. In linear-algebra terminology these are the nodal coloops. They are linearly independent, and every relation has zero coefficient at each of them. Hence

\[
k:=|K_0|\le r:=\operatorname{rank}\{\beta_j\}\le e.
\tag{27}
\]

Their obstruction also has a projective geometric realization. The exceptional-class space splits as the span of these independent columns plus the span of the complementary columns. There is therefore a rational divisor class \(D\) on \(Z\) with

\[
D.C_j=
\begin{cases}
1,&j\in K_0,\\
0,&j\notin K_0.
\end{cases}
\tag{28}
\]

The relative cone of curves for (21) is generated by the finitely many \(C_j\). Thus \(D\) is relatively nef; it is relatively big for the birational morphism \(\rho\). After clearing denominators, relative basepoint freeness factors (21) through a projective partial small resolution

\[
Z\longrightarrow T_{K_0}\longrightarrow T
\tag{29}
\]

which contracts exactly the complementary curves and resolves exactly the nodes indexed by \(K_0\).

Every nodal column remaining in that complementary set is in the span of the other complementary columns: all relations already vanish on \(K_0\). Applying (23) to \(Z\to T_{K_0}\) shows that \(T_{K_0}\) is smoothable. Its smoothing is projective, since an ample bundle extends through \(H^2(T_{K_0},\mathcal O)=0\).

Namikawa's deformation argument in the [proof of Theorem 2.5](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=14) identifies the deformation spaces of this partial resolution and \(T\). It leaves exactly the \(k\) coloop nodes on a general deformation of \(T\). Thus the failure of global smoothability has been isolated to a projectively realizable independent nodal set.

## Remaining scope

The rational-fibration theorem closes the determinant surface-image alternative without a local complete-intersection assumption on its general fiber closure.

For the small anti-invariant contraction, the obstruction to smoothing is now exactly the nodal-coloop set. This criterion does not give a uniform bound on \(e\), on the number of exceptional curves in a class, on isolated Hilbert multiplicity, or on primitive source volume. If \(N\) is ample, there is no exceptional set to which this argument applies.

All source lifts of the isolated anti-fibers have degree two and arithmetic genus one in the established large-volume range. Their pushforward classes on the Picard-rank-one source are proportional, but that pushforward forgets the incidence vectors in (25); it does not supply the required relations on \(Z\). A smoothing transition of the quotient resolution also does not identify its endpoint with a smooth deformation of the original source \(X\).
