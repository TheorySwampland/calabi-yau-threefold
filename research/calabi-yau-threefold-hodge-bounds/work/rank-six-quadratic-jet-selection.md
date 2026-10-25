# Rank-six selection at quadratic complete-base points

Date: 2026-10-25. Status: new actual relation-selection result, pending separate mathematical review. Above the complete-base benchmark $7c_2(X)H>10H^3+312$, one can select a genuine rank-six relation whose quadratic coordinate jets span at most three dimensions at every isolated complete-base point of order two. The selection uses a linear condition on actual global relations and the complete-base multiplicity budget; it does not assume a small tangent defect or an expected-dimensional reduced relation component. It removes the six-dimensional quadratic-jet behavior at those points, but does not yet ensure three-generator hulls or Cartier Serre curves.

## Source and finite quadratic-jet condition

Let $X$ be a smooth strict projective Calabi–Yau threefold in a class with no fibred smooth flop model. Let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Put

$$
V=H^3\ge730,\qquad
c=c_2(X)H\le2V,\qquad
r=h^0(X,H)=\frac{2V+c}{12},\qquad
D=\frac{2V-c}{4}.
\tag{1}
$$

Let $I$ be the complete base ideal, and write

$$
S=H^0(X,H),\qquad
K=\ker\bigl(\operatorname{Sym}^2S\longrightarrow H^0(X,2H)\bigr),
\qquad
\eta=\dim\operatorname{coker}\bigl(\operatorname{Sym}^2S\to H^0(X,2H)\bigr).
\tag{2}
$$

The actual minimum excludes all nonzero relations of rank at most four. Define

$$
e_6=\frac{c-V}{3}+\eta-16,\qquad
w_r=s_2(r-3)+s_2(r-2)+s_2(r-1)-5,
\tag{3}
$$

where $s_2$ denotes binary digit sum.

Choose any finite set of complete-base points $p_1,\ldots,p_b$ at which

$$
I_{p_i}\subset\mathfrak m_{p_i}^2.
\tag{4}
$$

After trivializing $H$ at $p_i$, every complete section has a quadratic initial term, giving

$$
j_{2,i}:S\longrightarrow
U_i:=\operatorname{Sym}^2T_{p_i}^*X.
\tag{5}
$$

This map can have rank less than six. Its definition does not require that the quadratic initial ideal be $\mathfrak m_{p_i}^2$.

A global relation $q\in K$ gives a tensor $\operatorname{Sym}^2(j_{2,i})(q)\in\operatorname{Sym}^2U_i$. Multiplying its quadratic forms gives the degree-four initial term of the zero section $\mu(q)$. Therefore the tensor lies in

$$
\mathcal V_i=
\ker\left(
\operatorname{Sym}^2(\operatorname{Sym}^2T_{p_i}^*X)
\longrightarrow
\operatorname{Sym}^4T_{p_i}^*X
\right).
\tag{6}
$$

Since $\dim T_{p_i}X=3$, multiplication in (6) is surjective and

$$
\dim\mathcal V_i=21-15=6.
\tag{7}
$$

These are the quadratic equations of the Veronese plane. The tensor in (6) need not vanish merely because its polynomial product vanishes.

## A linear cut producing genuine rank six

Define the actual linear subspace of global relations

$$
K_{\rm jet}
=\ker\left(K\longrightarrow\bigoplus_{i=1}^b\mathcal V_i\right).
\tag{8}
$$

Thus $\operatorname{codim}_K K_{\rm jet}\le6b$. The [binary degree-divisibility theorem](rank-six-relation-degree-divisibility.md#result), applied to this smaller linear space, proves

$$
\boxed{
e_6-6b>w_r
\quad\Longrightarrow\quad
K_{\rm jet}\text{ contains a genuine rank-six relation}.
}
\tag{9}
$$

Indeed, its codimension in $\operatorname{Sym}^2S$ is at most $V+2r-\eta+6b$. Its rank-six expected dimension is consequently at least $e_6-6b$. The exclusion of ranks at most four persists in the subspace (8), so the same determinantal-degree argument applies. It does not require generic reducedness of the relation scheme.

Let $q\in K_{\rm jet}$ be such a relation and $W\subset S$ its six-dimensional support. The nonsingular form on $W^*$ and (8) make

$$
\operatorname{im}\left(U_i^*\longrightarrow W^*\right)
$$

totally isotropic. A totally isotropic subspace of a nonsingular six-dimensional quadratic space has dimension at most three. Hence

$$
\boxed{
\operatorname{rank}(j_{2,i}|_W)\le3
\qquad(1\le i\le b).
}
\tag{10}
$$

This is actual production of a relation satisfying the simultaneous quadratic-jet conditions, rather than an assumed open condition on a relation component.

## Complete-base charge controls the isolated points

Let $p_1,\ldots,p_b$ now be all isolated points of the support of the complete base satisfying (4). Points lying on a positive-dimensional complete-base component are not included in this count.

On a smooth principalization of the complete ideal, write

$$
\pi:Y\longrightarrow X,\qquad
I\mathcal O_Y=\mathcal O_Y(-F),\qquad
P=\pi^*H,\qquad M=P-F.
\tag{11}
$$

Both $P$ and $M$ are nef, and $M$ is free. Put

$$
\beta=V-M^3.
\tag{12}
$$

The complete-system calculation used in [the ratio benchmark](coordinate-base-projective-line-interface.md#complete-base-ratio-benchmark) gives

$$
0\le\beta\le D+10.
\tag{13}
$$

There is a useful source-side bound on the number of points in (4):

$$
\boxed{8b\le\beta.}
\tag{14}
$$

To see this, $F$ is exceptional over a set of codimension at least two, so $P^2F=0$. The cube identity gives

$$
\beta=F(P^2+PM+M^2)=FPM+FM^2\ge FM^2.
\tag{15}
$$

Every component contributes nonnegatively because $P,M$ are nef. Over an isolated basepoint $p$, the local ideal is primary. Its Rees charge is

$$
\sum_{\pi(F_j)=p}
v_{F_j}(I)\,M^2F_j
=e(I_p,\mathcal O_{X,p}),
\tag{16}
$$

the usual local multiplicity formula on the normalized blow-up. This is the same charge identity used in [the source-base multiplicity calculation](null-curve-nonplane-charge-bound.md#point-center), here applied to the whole primary ideal rather than a truncation. Since $X$ is smooth and $I_p\subset\mathfrak m_p^2$,

$$
e(I_p,\mathcal O_{X,p})\ge e(\mathfrak m_p^2,\mathcal O_{X,p})=8.
\tag{17}
$$

Summing (16) and using (15) proves (14).

The [all-Chern general-section theorem](all-chern-canonical-section-normality.md) also ensures that the order at each point in (4) is exactly two: order at least three for the whole ideal would force every member of $|H|$ to have multiplicity at least three there, contrary to the general Du Val section. This observation does not assert that the ideal is a power of the maximal ideal.

## Automatic selection above the ratio benchmark

Combining (13)–(14) with (3) gives

$$
\begin{aligned}
e_6-6b
&\ge\frac{c-V}{3}+\eta-16-\frac34(D+10)\\
&=\frac{25c-34V}{48}-\frac{47}{2}+\eta.
\end{aligned}
\tag{18}
$$

Suppose now

$$
7c>10V+312.
\tag{19}
$$

Then

$$
e_6-6b>\frac V{28}-\frac27+\eta.
\tag{20}
$$

For $c\le2V$, one has $r\le V/3$, and

$$
w_r\le3\log_2(V/3)-2<\frac V{28}-\frac27
\qquad(V\ge730).
\tag{21}
$$

For the last elementary comparison, the difference is positive at $V=730$ since $730/3<256$, and its derivative is
$1/28-3/(V\log 2)>0$ throughout this range.

Equations (9) and (20)–(21) prove the promised unconditional selection within (1) and (19):

$$
\boxed{
\begin{gathered}
V\ge730,\quad c\le2V,\quad7c>10V+312\\
\Longrightarrow\text{ there is a genuine rank-six relation whose}\\
\text{quadratic coordinate jets have rank at most three at every}\\
\text{isolated order-two complete-base point.}
\end{gathered}}
\tag{22}
$$

The word “isolated” refers to the support of the complete base on the smooth source. The more general finite-set criterion (9) remains valid for prescribed order-two points on base curves, but (14) has not been proved for that enlarged set.

## Geometric content and remaining selection

At one of the selected points, the ordinary blow-up has exceptional plane $\mathbf P(T_pX)$. If some quadratic coordinate initial form is nonzero, these initial forms define a rational map from that plane whose image is contained in a linear isotropic space of projective dimension at most two in $Q^4$.

Thus (22) excludes a six-dimensional span of quadratic coordinate initial forms, including a Veronese initial image, at every point counted in (14). It does not guarantee that the span has dimension three, that its three forms have no common point on the exceptional plane, or that the divided subsystem is generated there. If all its quadratic initial forms vanish, the additional base contains the entire first exceptional plane.

These distinctions matter for the desired spinor geometry. A zero coordinate first jet is intrinsic whenever the complete ideal is contained in $\mathfrak m_p^2$; no relation can remove that zero first jet. The selected smaller quadratic span is therefore a relative improvement, not the one-jet hypothesis of [the genus-loss theorem](spinor-first-jet-genus-loss.md). Higher hull generator number, failure of canonical evaluation to generate a hull, and noninvertibility of the coordinate ideal on the full Serre curve still require further control.

Condition (19) simultaneously says, by the existing complete-base benchmark, that no rank-five or rank-six relation can be a reduction of the complete ideal everywhere. The selected relation (22) must therefore retain additional base somewhere. Its location may be on a base curve, at another source point, or in a higher neighbourhood of one of the selected exceptional planes. The theorem does not bound that residual contribution or assert the Cartier-curve hypothesis needed by the spinor net argument.
