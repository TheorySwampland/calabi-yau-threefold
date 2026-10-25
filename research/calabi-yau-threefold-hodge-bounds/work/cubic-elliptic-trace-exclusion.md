# Trace exclusion for a cubic two-plane elliptic kernel

Date: 2026-10-25. Status: new target-structure theorem and conditional source consequence, pending separate mathematical review. For a normal cubic section of the smooth quadric containing two planes whose common line has generic simple elliptic type $\widetilde E_7$, the distinguished elliptic exceptional surface is rational. This excludes a nontorsion class in a constant elliptic trace. The plane kernel has either positive height, covered by the signed norm coefficient theorem, or a Cartier pencil after a multiple of order at most six. The source consequence in the latter case retains the established orthogonality requirement.

Current role: the [canonical moving-volume theorem](canonical-moving-volume-bound.md) independently bounds the entire actual minimum-selector range $c_2(X)H\ge2H^3-8$ by $H^3\le254016$. Thus no plane-kernel case remains an obstacle in the high-Chern source branch considered here. The rationality and Cartier-index conclusions are independent target geometry; the weaker source bound below records their earlier application and does not assert global Calabi–Yau realizability.

## Result

Let $T=(2,3)\subset Q^4\subset\mathbf P^5$ be normal and integral. Suppose two planes $\Pi_+,\Pi_-$ meet in a line $\Gamma$, and the generic transverse singularity along $\Gamma$ is simple elliptic with minimal exceptional curve of self-intersection $-2$. Let $E$ be the distinguished exceptional surface over $\Gamma$ on a resolution of $T$.

Then

$$
\boxed{E\text{ is rational}.}
\tag{1}
$$

Here rationality means rationality of its function field, so it persists through normalization, resolution, and passage to the relatively minimal elliptic surface. No assumption about the special fibres is needed for (1).

For the plane-kernel conclusion, assume in addition that each plane meets $\operatorname{Sing}T$ only in $\Gamma$ and finitely many other points. A general hyperplane section $S$ then meets each plane in a line $C_\pm$ whose only singular surface point is the common transverse simple elliptic point. Put

$$
P=C_++C_-.
$$

Its Mumford matrix is $\frac12\left(\begin{smallmatrix}-1&1\\1&-1\end{smallmatrix}\right)$, so $P$ is nef and $P^2=0$. Let $\Delta$ be the degree-zero restriction of its integral numerical pullback to the generic elliptic exceptional curve, equivalently the class used in [the elliptic height norm theorem](elliptic-plane-height-norm-bound.md). Exactly one of the following occurs:

* $\Delta$ has positive Mordell–Weil height.
* There is an integer $1\le m\le6$ such that $mP$ is Cartier on $S$ and
  $$
  h^0(S,\mathcal O_S(mP))\ge2,\qquad h(mP)=2m\le12.
  \tag{2}
  $$

The integer $m$ may be five; the assertion is not that $6P$ is always Cartier. Height-zero nontorsion trace classes do not occur in this cubic pair sector.

## Weighted normal form

Choose coordinates $s,t,z,v,a,b$ such that

$$
Q=sa+tb+zv,
\qquad
\Pi_+=V(a,b,v),\quad\Pi_-=V(a,b,z),
\qquad
\Gamma=V(a,b,z,v).
\tag{3}
$$

Give $a,b$ weight two, $z,v$ weight one, and $s,t$ weight zero. After adding a multiple of $Q$ to the cubic equation of $T$, its terms of weight less than four vanish. Its weight-four part is

$$
F_4=sq_s(a,b)+tq_t(a,b)+a q_a(z,v)+b q_b(z,v),
\tag{4}
$$

where each displayed $q$ is a binary quadratic form with constant complex coefficients.

Here is the low-weight reduction. Plane containment puts the cubic in $(a,b,zv)$. Its weight-two part is

$$
aA_2(s,t)+bB_2(s,t)+zvL_1(s,t).
$$

Singularity along $\Gamma$ gives $(A_2,B_2)=(s\ell,t\ell)$. Subtracting $Q\ell$ leaves only a multiple of $zv$. At a generic transverse point, the quadratic tangent cone of a degree-two simple elliptic singularity has rank one. Both plane directions lie on it, so this rank-one form involves only the remaining normal coordinate. The $zv$ term is therefore zero.

The weight-three terms involving $a,b$ have the form

$$
z\{aA_1(s,t)+bB_1(s,t)\}
+v\{aC_1(s,t)+bD_1(s,t)\}.
$$

The same rank-one tangent-cone condition gives $(A_1,B_1)=c(s,t)$ and $(C_1,D_1)=d(s,t)$ for constants $c,d$. Subtract $Q(cz+dv)$. The only remaining weight-three terms are multiples of $z^2v$ and $zv^2$. The cubic term on the two-dimensional tangent-kernel of a $\widetilde E_7$ singularity vanishes, so these coefficients vanish as well. These two local facts follow from its weighted normal form $u^2+z^4+v^4+\lambda uzv$, recorded in [Saito, *Towards a Categorical Construction of Lie Algebras*, §6, Table 6](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1611.pdf#page=12). This proves (4).

The weight-four exceptional equations are exactly $Q=F_4=0$ in the corresponding weighted projective bundle over $\Gamma$. Terms of larger weight do not affect the function field of the exceptional surface. The generic fibre is the smooth weighted quartic of the transverse simple elliptic resolution.

## Rational parametrization

Work on the base chart $s=1$ and the weighted chart $z\ne0$. Divide weighted coordinates by powers of $z$, and write

$$
\alpha=\frac{a}{z^2},\qquad
\beta=\frac{b}{z^2},\qquad
w=\frac vz,\qquad
r=\frac\alpha\beta.
$$

On the dense open subset $\beta\ne0$, the quadric equation gives

$$
t=-r-\frac w\beta.
\tag{5}
$$

Divide (4) by $\beta$ and substitute (5). The result is linear in $\beta$:

$$
\boxed{
\beta\{q_s(r,1)-r q_t(r,1)\}
=wq_t(r,1)-r q_a(1,w)-q_b(1,w).
}
\tag{6}
$$

The coefficient in braces is not identically zero. Indeed, at $s=1$, eliminate $a=-tb-zv$ from the local equation of $T$. The nonzero quadratic coefficient of the remaining normal coordinate $b$ is

$$
q_s(-t,1)+tq_t(-t,1).
$$

It is the coefficient in braces after $r=-t$, and the generic $\widetilde E_7$ singularity has a nonzero quadratic term.

Equation (6) therefore expresses $\beta$ rationally in $r,w$, and (5) expresses $t$ rationally in the same variables. Conversely these formulas recover a dense open subset of the exceptional surface. The generic smooth elliptic fibre is not contained in any of the discarded coordinate hyperplanes. Hence

$$
\mathbf C(E)=\mathbf C(r,w),
$$

which proves (1). This explicit function-field argument includes possible nonnormal or nonminimal special fibres; no inference from an arithmetic Euler characteristic of a singular model is being made.

## Zero height gives uniformly bounded torsion

Resolve $E$ and pass to its relatively minimal elliptic model $E_{\min}\to\Gamma$. Each plane trace gives a section, and (1) makes $E_{\min}$ a rational elliptic surface. Thus it has $\operatorname{Pic}^0=0$ and Néron–Severi rank ten.

The height projection has torsion kernel on a rational elliptic surface. Moreover every torsion point has order at most six. Both facts, including the possible torsion groups, are recorded in [Schütt–Shioda, *Elliptic Surfaces*, Proposition 11.4 and Corollary 11.8](https://arxiv.org/pdf/0907.0298#page=55). Consequently height zero gives

$$
m\Delta=0\text{ on the generic elliptic fibre}
\quad\text{for some }1\le m\le6.
\tag{7}
$$

Only this bounded order is used. In particular a constant $j$-invariant would not invalidate the argument: a rational isotrivial elliptic surface still has no nontorsion height-zero trace contribution.

There is also an elementary bound independent of the torsion-group list. The trivial lattice generated by a section, a fibre, and the nonidentity fibre components has rank at most ten. Its negative fibre-component block has rank at most eight and diagonal entries $-2$, so Hadamard's inequality bounds its determinant by $2^8=256$. If the height projection of an integral degree-zero class vanishes, clearing this determinant makes it an integral vertical class. Since $\operatorname{Pic}(E_{\min})=\operatorname{NS}(E_{\min})$, its restriction to the generic fibre is then trivial. This gives the weaker bound $m\le256$ without classifying the torsion groups.

## From elliptic torsion to an actual Cartier divisor

Choose a general $S$ so that it avoids every exceptional parameter where the elliptic family or the torsion identity (7) fails to spread. Let

$$
\rho:\widetilde S\longrightarrow S
$$

resolve its simple elliptic point, with exceptional elliptic curve $F$ and strict plane lines $A_+,A_-$. Near that point,

$$
\rho^*_{\mathrm{num}}P=A_++A_-+F=:D,
\qquad
F^2=-2,
\qquad
\mathcal O_F(D)=\Delta|_F.
\tag{8}
$$

The numerical pullback is integral. Equation (7) makes $\mathcal O_F(mD)$ trivial. Its triviality extends through every infinitesimal neighbourhood of $F$, because

$$
H^1(F,\mathcal O_F(-nF))=0\qquad(n\ge1):
\tag{9}
$$

the line bundles in (9) have positive degree $2n$ on the elliptic curve. Thus $\mathcal O_{\widetilde S}(mD)$ is formally trivial along $F$.

This formal statement gives Cartier descent. Formal functions identify the completed pushforward of this line bundle with the completed local ring of $S$; faithful flatness of completion makes that pushforward locally free of rank one. Away from the singular point it is $\mathcal O_S(mP)$, and normality identifies its reflexive extension with that same rank-one sheaf. Hence $mP$ is Cartier at the point. At every other point of $P$, the general-slice hypothesis puts the support in the smooth locus of $S$; outside its support the sheaf is already trivial. Therefore $mP$ is globally Cartier.

On the normal complete intersection $S=(2,3)$, one has $K_S\sim0$ and $\chi(\mathcal O_S)=2$. Cartier Riemann–Roch gives $\chi(\mathcal O_S(mP))=2$, since $P^2=0$. The negative divisor $-mP$ has no section, so Serre duality yields $h^0(mP)\ge2$. This proves (2). No rationality assumption on the resolution of the whole section $S$ is required.

## Signed norm and source consequence

Suppose the actual signed norm relation supplies

$$
D_T\sim kh+n_+\Pi_++n_-\Pi_-,
\qquad 0\le k\le K_0,
$$

with $D_T$ effective and containing neither plane. In the positive-height case, [the elliptic height theorem](elliptic-plane-height-norm-bound.md) bounds $n_+,n_-$ in its stated fixed-target or uniform-family scope. Formula (1) now shows that a nontorsion kernel in this sector always lies in that case.

In the zero-height case, (2) supplies an actual nef Cartier pencil class $mP$. The [plane-orthogonal pushforward theorem](plane-kernel-pushforward-volume-bound.md) bounds the source selector volume when this class is orthogonal to every point-centred plane image. A sufficient condition is that $\Pi_+,\Pi_-$ contain all point-centred plane images. More generally it suffices that the pair be a complete connected zero block in the matrix of all those images. Then the theorem applies with $h(mP)\le12$, $e\le8$, and $s\le11$, giving the explicit safe bound

$$
\boxed{H^3\le4\cdot12(8+182294)+22=8750518.}
\tag{10}
$$

No positive-degree vertical exclusion is needed. In particular, if the full marked matrix is negative semidefinite, its isotropic pair vector is automatically orthogonal to every marked line, so it satisfies the needed condition.

These are different source conclusions. Bounded negative coefficients on the other planes do not themselves prove the orthogonality required for the second one. Nor does the existence of a target pencil bound all possible effective coefficients $n_\pm$ in the displayed linear equivalence. The retained source hypothesis is essential.

The rational parametrization uses the cubic degree in (4). It does not exclude an elliptic trace for higher-degree targets or for other transverse singularity configurations. Those sectors remain outside this theorem.

## Semidefinite matrix

For a marked matrix containing both planes, negative semidefiniteness forces the absence of the additional singular curves excluded in the pencil part of the theorem. It also makes the pair a complete connected zero block of that matrix.

To see this, take a general normal surface section and its minimal resolution. Write $A_+,A_-$ for the strict plane lines and $R$ for the full exceptional intersection matrix. These strict transforms are smooth rational curves: their proper birational maps to the normal lines are finite and hence are isomorphisms. They are disjoint, because their only common image point is the stated simple elliptic point, where they meet the exceptional elliptic curve at distinct points.

Write $K_{\widetilde S}=\sum_j a_jF_j$, using $K_S\sim0$. There is no exceptional smooth rational curve of square $-1$ on a minimal resolution. Adjunction therefore gives $K_{\widetilde S}F_j\ge0$ for every exceptional component. Since $R^{-1}$ is entrywise nonpositive, this implies $a_j\le0$.

Set $u_j=(A_++A_-)F_j$. Adjunction for the two strict lines and numerical pullback give

$$
P^2=-4-a^{\mathsf T}u-u^{\mathsf T}R^{-1}u.
\tag{11}
$$

The stated simple elliptic point has $R=(-2)$, $a=-1$, and $u=2$, so its contribution to the last two terms is exactly four. Every other singular point on one of the lines has a nonzero vector $u$ in its exceptional block. Its contribution is strictly positive: $-a^{\mathsf T}u\ge0$ and $-u^{\mathsf T}R^{-1}u>0$. Hence

$$
P^2\ge0,
\qquad
P^2=0\ \Longleftrightarrow\
\text{neither line meets another singular point of }S.
\tag{12}
$$

If the marked matrix is negative semidefinite, it forces equality in (12). A further singular curve contained in either plane would meet its general line and give strict inequality, so no such curve exists. The pair matrix is therefore exactly the stated two-by-two zero block. Finally an isotropic vector for a negative-semidefinite symmetric matrix belongs to its kernel. Its nonnegative pair entries force every off-block intersection with the pair to vanish. The pair is a complete block, as claimed.

Applied to the matrix of all point-centred plane images, when it contains both planes, this supplies both the clean general-section hypothesis and the orthogonality used in (10). Applied only to the negatively marked matrix, it supplies the clean section but does not assert orthogonality to point-plane images omitted from that matrix.
