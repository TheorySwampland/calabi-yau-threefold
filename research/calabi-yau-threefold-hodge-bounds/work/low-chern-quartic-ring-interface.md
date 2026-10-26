# Quartic ring interface in the low-Chern range

Date: 2026-10-25. Status: new all-Chern section-ring interface and gap-dependent generator bound, pending separate mathematical review. The general Du Val section theorem makes the original minimum selector's full ring quartic-generated without a Chern lower bound. The canonical fixed scheme, the primitive quartics and the normalization module over the cubic subalgebra all have explicit bounds in the canonical moving defect. The bounds grow with the negative Chern gap; they do not produce a uniformly Chern-poor divisor or a negative cone deformation.

Update, 2026-10-27: the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) and [aggregate cohomology bound](canonical-degree-cycle-cohomology.md) sharpen the quartic and module counts below to $q_4\le\lfloor3\beta/5\rfloor$ and $\mu_B(R)\le1+\lfloor3\beta/5\rfloor$. The full fixed divisor now determines the actual quartic quotient; the remaining numerical size still grows with the negative Chern gap.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in a nonfibred smooth flop class. Let $H$ be its actual integral nef-big minimum-volume selector, and put

\[
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},
\]

\[
J=\frac{c-2V}{4}=3r-V,
\qquad t=\max\{0,-J\},
\qquad R=\bigoplus_{n\ge0}H^0(X,nH).
\tag{1}
\]

No lower bound on $J$ is imposed. The original carried class $H$ retains its minimum-selector, birational-map and section-atomic properties. Then

\[
\boxed{|2H|\text{ and }|3H|\text{ are free},
\qquad R\text{ is generated in degrees at most four}.}
\tag{2}
\]

For a general $S\in|H|$, let $S_0\to S$ be its minimal resolution, and write

\[
K=K_{S_0},\qquad |K|=|M|+Z.
\]

Resolve the isolated base points of $|M|$, and let $d$ be the square of the resulting free moving divisor. Define

\[
\beta=V-d,\qquad a=KZ,\qquad b=MZ,
\qquad \kappa=a+\frac b2.
\tag{3}
\]

The entire fixed scheme $Z$ is retained, including exceptional components and every multiplicity. One has

\[
\boxed{0\le\beta\le10-J\le10+t,\qquad
\kappa\le\left\lfloor\frac{4\beta}{5}\right\rfloor.}
\tag{4}
\]

Consequently the actual primitive quartic space

\[
Q_4(R)=R_4/(R_1R_3+R_2R_2)
\]

satisfies

\[
\boxed{
h^1(Z,\mathcal O_Z)\le\left\lfloor\frac{3\beta}{5}\right\rfloor,
\qquad
q_4:=\dim Q_4(R)\le h^1(Z,\mathcal O_Z)
\le\left\lfloor\frac{3\beta}{5}\right\rfloor
\le\left\lfloor\frac{3(t+10)}5\right\rfloor.
}
\tag{5}
\]

The sharper, non-rounded intermediate estimate is

\[
\kappa\le
\frac{\beta+V-\sqrt{V(V-\beta)}}2.
\tag{6}
\]

These statements apply in particular to the now relevant range $J\le-3$. They do not assume that the degree-one base is finite.

## Normal section and free double

The [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) proves that the actual general $S$ and its ample-model counterpart are normal Du Val, without a lower bound on $c$. It supplies

\[
K^2=V,\qquad q(S_0)=0,\qquad p_g(S_0)=r-1,
\tag{7}
\]

and the complete canonical map is birational. Its Reider argument gives the first freeness assertion in (2).

Let $X\to Y$ be the full-ring contraction and $H$ the pullback of the ample Cartier class $A$ on $Y$. The full ring is normal Cohen–Macaulay Gorenstein with $\omega_R\simeq R$: nef-big vanishing and Serre duality give the required intermediate cohomology vanishings in every twist, including strictness in degree zero. The birational first system has no fixed divisor, $r\ge V/6\ge5$, and $|2A|$ is free. Thus the general [free-double quartic-generation theorem](free-double-quartic-generation.md#result) applies directly to $R$.

The [cubic-subalgebra theorem](cubic-subalgebra-cartier-normalization.md#freeness-of-the-triple) then gives $|3A|$ free, hence $|3H|$ free. This proves (2) for the original selector; no replacement by a minimum for $2H$ or $3H$ occurs.

## The defect and fixed-degree estimate

If the successive point-base multiplicities of $|M|$ are $m_i$, put $Q=\sum_i m_i^2$. The exact canonical base identity is

\[
\beta=a+b+Q,
\qquad Z^2=a-b.
\tag{8}
\]

The birational canonical moving-image inequality gives $d\ge3p_g(S_0)-7=3r-10$, so

\[
\beta\le V-3r+10=10-J.
\tag{9}
\]

This is the elementary moving-image bound, not the sharper high-Chern scroll estimate. Since $c\ge0$ on a nef class,

\[
r\ge V/6,\qquad
\frac\beta V\le\frac12+\frac{10}{V}<\frac59
\qquad(V\ge730).
\tag{10}
\]

Both $K$ and $M$ are nef and big. The moving divisor has $M^2=d+Q\ge V-\beta$. Hodge index gives

\[
KM\ge\sqrt{VM^2}
\ge\sqrt{V(V-\beta)}.
\]

Equivalently, the first inequality is $(KM)^2\ge K^2M^2$. Thus

\[
a=V-KM
\le V-\sqrt{V(V-\beta)}
=\frac\beta{1+\sqrt{1-\beta/V}}
\le\frac{3\beta}{5}.
\tag{11}
\]

Using $a+b\le\beta$ in (8),

\[
\kappa=\frac{a+b}{2}+\frac a2
\le\frac\beta2+\frac a2
\le\frac{4\beta}{5}.
\tag{12}
\]

Adjunction makes $b$ even, so $\kappa$ is an integer. Equations (11)–(12) prove (4) and (6). In contrast to the earlier bounded-defect calculation, this proof does not assume $Z^2\le0$ or $a^2<V$; those assumptions need not follow when the negative gap is large.

## Transfer the canonical multiplication bound

The earlier cohomology and multiplication argument of [the quartic-generator theorem](even-cover-quartic-generator-bound.md#cohomology-of-the-full-fixed-scheme) only needs a regular smooth minimal surface with birational canonical map. Its cover-specific numerical estimates enter after the following two coarse general inequalities:

\[
h^1(Z,\mathcal O_Z)\le a+b/2,
\qquad
\dim Q_4\bigl(R(S_0,K)\bigr)\le3(a+b/2).
\tag{13}
\]

For clarity, the first uses the injection $\omega_Z\hookrightarrow\mathcal O_Z(2K)$ from a moving section and $h^0(Z,2K)=a+b/2$. For the second, a general integral moving curve $M_0$ is not honestly hyperelliptic: its normalization carries a free birational series of degree $d$ with $d\le g-1$. Generalized Noether therefore fills $H^0(M_0,\omega_{M_0}^2)$ with products. Extension by zero injects that product space into $H^0(M_0+Z,\omega_{M_0+Z}^2)$, leaving dimension at most $3(a+b/2)$. None of these steps uses a bound on the rank of the null fixed configuration or on its multiplicities.

If $x$ defines $S$, the actual restriction sequences identify

\[
R/(x)\simeq R(S_0,K).
\tag{14}
\]

Nef-big vanishing supplies every positive twist, strictness supplies degree one, and Du Val crepancy identifies the section rings. Since $xR_3\subset R_1R_3$, this quotient leaves the primitive quartic space unchanged. Equations (12)–(14) give the earlier coarse estimate $q_4\le3\lfloor4\beta/5\rfloor$.

The [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) now identifies $Q_4(R)$ with $H^0(Z,4K)/H^0(Z,2K)^2$ and proves $q_4\le h^1(Z,\mathcal O_Z)$. The [aggregate cycle theorem](canonical-degree-cycle-cohomology.md) gives $h^1(Z,\mathcal O_Z)\le a$, since (11) implies $a<V$. Combining these with $a\le3\beta/5$ proves the current sharper (5). Every fixed multiplicity and null component is retained.

## The actual normalization-module bound

Set $B=\mathbf C[R_1,R_2,R_3]$ and choose $q_4$ primitive quartic representatives $w_i$. The [module-generation theorem](cubic-subalgebra-cartier-normalization.md#from-algebra-generation-to-module-generation) gives

\[
\boxed{R=B+\sum_{i=1}^{q_4}Bw_i,
\qquad \deg w_i=4.}
\tag{15}
\]

Thus at most

\[
1+\left\lfloor\frac{3\beta}{5}\right\rfloor
\le1+\left\lfloor\frac{3(t+10)}5\right\rfloor
\tag{16}
\]

homogeneous module generators suffice. The cubic projective model $Y_3=\operatorname{Proj}B$ has an actual ample Cartier line bundle $A_3=\mathcal O_{Y_3}(1)$. If $\nu:Y\to Y_3$ is its finite birational normalization and $\mathcal Q=\nu_*\mathcal O_Y/\mathcal O_{Y_3}$, then

\[
\mathcal O_{Y_3}(-4A_3)^{\oplus q_4}\twoheadrightarrow\mathcal Q.
\tag{17}
\]

This is an explicit bound on the normalization module's number of degree-four generators. It does not bound the polarization degree of the support of $\mathcal Q$, the dimensions of its cotangent obstruction groups, or the cost of lifting an arbitrary deformation. Even a zero projective quotient can leave a vertex saturation defect between $B$ and the full section ring.

## A coarse presentation cutoff

The same actual regular sequence of degrees $(1,1,2,2)$ gives a Gorenstein Artin quotient of socle degree six. Its Hilbert vector is

\[
(1,r-2,V-1,2V-2r+4,V-1,r-2,1),
\tag{18}
\]

so $R$ is free of rank $4V$ over its parameter polynomial algebra, with a homogeneous basis of weights at most six. The multiplication-table presentation proved in [the independent slc interface](slc-section-cubic-freeness.md#a-bounded-relation-weight-and-tangent-cutoff) therefore has relation weights at most twelve. Eliminating basis variables of weights five and six using quartic generation preserves those relation weights. Thus the actual ring has a presentation with variables of weights at most four and relations of weights at most twelve, and

\[
\boxed{T_R^1(-m)=0\qquad(m>12).}
\tag{19}
\]

Indeed $\operatorname{Hom}_R(I/I^2,R)_{-m}=0$ when every relation generator has weight at most twelve and $m>12$. This is only a coarse first-order cutoff; it neither bounds $T^2_R$ nor produces a nonzero class in the remaining weights.

## Remaining scope

The all-Chern normal-section theorem removes the former need for a separate normalization interface at $J\le-3$. Equations (2), (5) and (15) make the actual low-Chern ring available with generator degree at most four and a defect-dependent finite normalization module. The exact fixed-quotient theorem removes the quartic gluing obstruction, but the sharper numerical size still grows with $t=-J$ in the low-Chern range. Substituting these sharper counts alone does not change the volume frontier. No uniformly bounded positive value of $c_2(X)D$, no nonbig movable class, and no nonzero negative tangent is constructed here.
