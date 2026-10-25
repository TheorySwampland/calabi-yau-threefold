# A three-dimensional cubic kernel for a parameter base

Date: 2026-10-25. Status: new full-section-ring deduction, pending separate mathematical review. When the finite base is a parameter ideal at every base point, compatibility across all residual support points reduces the kernel of the cubic constant map to dimension at most three. It vanishes unless the general residual section lies on a rational normal curve. The proof first detects every reduced quartic value by supported cubic relations, then varies the linear parameter space. It does not lift an arbitrary tangent from a finite or Artin quotient.

## Result

Use the Calabi–Yau, birational finite-base, exact cubic-quotient and residual-position setting of [quartic detection for a cubic-weight tangent](cubic-weight-quartic-detection.md). For the full section ring $R=P/I$, write

$$
P=\mathbf C[x_i,y_j,z_k],\qquad
\deg x_i=1,\quad\deg y_j=2,\quad\deg z_k=3,
\tag{1}
$$

$$
r=\dim R_1,\quad a=r-3,\quad
\beta=\operatorname{length}B>0,\quad
M=\operatorname{length}Z_{\mathrm{base}}-\beta.
\tag{2}
$$

Assume

$$
\boxed{M=0,\qquad a\ge\beta+4,\qquad d=\operatorname{length}\Gamma\ge2a+1,}
\tag{3}
$$

with the general reduced residual section $\Gamma\subset\mathbf P^{a-1}$ in linear general position. Thus the complete local base ideals are parameter ideals, and $Z_{\mathrm{base}}=B$ for general linear parameter triples. Let $c_3$ be the cubic constant map on $T_R^1(-3)$. Then

$$
\boxed{\dim\ker c_3\le3.}
\tag{4}
$$

If the general residual section is not contained in a rational normal curve, then

$$
\boxed{\ker c_3=0.}
\tag{5}
$$

Put $v=H^3$ and $\delta_2=\dim(R_2/R_1^2)$. A numerical sufficient condition for (5) is

$$
\boxed{\delta_2<v-3a+1=v-3r+10.}
\tag{6}
$$

The three parameters in (4) are necessary compatible residue data; their realization by full-ring tangents is not asserted. Neither a nonzero tangent nor a zero of the primary quadratic obstruction is produced.

## The complete-intersection algebra

Fix a general three-dimensional linear parameter space $S\subset R_1$ and put $\mathscr A=R/(S)$. Use compatible trivializations on the finite scheme $Z=B\sqcup\Gamma$. The complete-intersection trace calculation gives

$$
V=\mathscr A_1=F_1,\qquad \dim V=a,
\qquad F_2=H^0(B,2H)\oplus W,
\tag{7}
$$

where $W\subset\mathbf C^\Gamma$ is the weighted trace-orthogonal $V^\perp$. Every element of $V$ vanishes on $B$, and restriction of $V$ to $\Gamma$ is injective. Write the residual trace as

$$
\operatorname{Tr}_\Gamma(f)=\sum_{p\in\Gamma}\tau_p f(p),
\qquad \tau_p\ne0.
\tag{8}
$$

The degree-three space and its decomposable subspace are

$$
F_3=\ker\operatorname{Tr}_Z,
\qquad D:=VF_2=\ker\operatorname{Tr}_\Gamma\subset\mathbf C^\Gamma,
\qquad F_3/D\simeq C:=H^0(B,3H).
\tag{9}
$$

Here (9) uses the exact cubic quotient. Also $\mathscr A_2=F_2$, $\mathscr A_3=F_3$ and $\mathscr A_n=H^0(Z,nH)$ for $n\ge4$.

Take an actual conormal map $\varphi$ of weight minus three with zero cubic constants. Its restriction $\varphi_S$ to $\mathscr A$ has zero value on every relation of weight at most three. The added linear parameter equations have zero value by degree.

Choose $b\in C$ with base trace one. Let $e_p$ be the residual cubic supported at $p$ with trace one, so $e_p(p)=\tau_p^{-1}$. The cubic lifts

$$
z_p=b-e_p,\qquad K_p=\ker[\operatorname{ev}_p:V\to\mathbf C]
\tag{10}
$$

have $K_pz_p=0$ on $Z$. Define the supported quartic maps

$$
A_p:K_p\longrightarrow V,\qquad A_p(x)=\varphi_S(xz_p).
\tag{11}
$$

They satisfy $xA_p(y)=yA_p(x)$ on $\Gamma$, before any quadratic parameter quotient. The $(\beta-1)$-dimensional trace-zero subspace of $C$ has base-supported lifts annihilated by all of $V$. Its corresponding maps $V\to V$ are scalar by the [rectangular multiplier theorem](quartic-multiplier-scroll-and-transition.md). Cubic translations can normalize those scalars away.

## Compatibility across every support point

For $x\in V$ and $q\in W$, the following is an actual cubic relation of $\mathscr A$:

$$
L(x,q)=xq+\sum_p\tau_p x(p)q(p)z_p=0.
\tag{12}
$$

Indeed, $\sum_p\tau_p x(p)q(p)=0$, so the base contribution cancels, while the residual terms equal $-xq$. Polynomial representatives can be chosen in the fixed presentation. Applying $\varphi_S$ to $yL(x,q)-xL(y,q)$, whose cubic relation values are zero, yields

$$
\boxed{
\sum_p\tau_p q(p)
A_p\bigl(x(p)y-y(p)x\bigr)=0
\quad(x,y\in V,\ q\in W).
}
\tag{13}
$$

Suppose every $A_p$ is scalar inclusion, say $A_p=c_p\operatorname{incl}$. For fixed $q$, (13) says that the functional

$$
\ell_q(x)=\sum_p\tau_p c_pq(p)x(p)
$$

satisfies $\ell_q(x)y-\ell_q(y)x=0$ for all $x,y\in V$. Since $a\ge2$, it is zero. Thus multiplication by the vector $(c_p)_p$ preserves $W$, and trace duality makes it preserve $V$. Residual linear general position makes an endomorphism of $V$ obtained by coordinatewise multiplication scalar. Consequently

$$
\boxed{A_p\text{ scalar for every }p
\quad\Longrightarrow\quad c_p\text{ is independent of }p.}
\tag{14}
$$

This is the additional compatibility missing from the earlier support-transition calculation. Scalar values cannot vary independently with the supporting point.

## Supported values detect every reduced quartic

The following lemma concerns all quartic values of $\varphi_S$.

**Lemma.** If every $A_p$ in (11) is scalar, then one cubic-generator translation agrees with $\varphi_S$ on every quartic relation.

Choose a quadratic parameter $\eta$ invertible on $Z$. Since $\mathscr A_n=H^0(Z,nH)$ for $n\ge4$, the graded localization $\mathscr A[\eta^{-1}]$ has, at each residual point $p$, the component

$$
\mathbf C[\theta,\theta^{-1}],\qquad \deg\theta=1.
\tag{15}
$$

This component is smooth. The localized conormal map therefore extends to a homogeneous ambient derivation $\partial_p$ of degree minus three, with values in (15). Explicitly, the conormal sequence over this component has free module of differentials of rank one, so its dual map from ambient derivations to conormal homomorphisms is surjective. One may take the homogeneous degree-minus-three component of a lift.

Write $\partial_p(x)=v_p(x)\theta^{-2}$ for $x\in V$. For $x\in K_p$, the scalar condition gives $A_p(x)(p)=0$. On the other hand,

$$
\partial_p(xz_p)=z_p(p)v_p(x)\theta,
\qquad z_p(p)=-\tau_p^{-1}\ne0.
\tag{16}
$$

Hence $v_p$ vanishes on $K_p$ and is proportional to evaluation at $p$. Subtracting the corresponding derivation of the Laurent component, composed with the quotient map, does not change any conormal value. After doing so, assume

$$
\partial_p(V)=0.
\tag{17}
$$

Because relation values through degree three vanish, differentiation defines well-defined linear functionals

$$
\ell_p:F_2\to\mathbf C,\qquad
\nu_p:F_3\to\mathbf C,
\qquad
\nu_p(xq)=x(p)\ell_p(q).
\tag{18}
$$

The omitted Laurent factors are respectively $\theta^{-1}$ and $1$. One has $\ell_p(V^2)=0$. Also $\ell_p$ vanishes on the base-supported summand of (7): its product with every $x\in V$ is a cubic relation, and some $x(p)$ is nonzero.

Represent $\nu_p|_D$ by a vector $\alpha\in\mathbf C^\Gamma$ under the weighted trace pairing, modulo the constant vector. For $x\in K_p$ and $q\in W$, (18) gives

$$
\operatorname{Tr}_\Gamma(\alpha xq)=0.
$$

Thus $\alpha x\in W^\perp=V$. Its value at $p$ is zero, so multiplication by $\alpha$ actually maps $K_p$ into $K_p$.

This endomorphism is scalar. To see this without any rational-normal-curve hypothesis, choose an eigenvalue $\lambda$ over $\mathbf C$. The map $x\mapsto\alpha x-\lambda x$ is a rectangular multiplier with a nonzero kernel. The no-zero-product argument of the rectangular theorem makes such a map zero. Therefore $\alpha$ is constant off $p$, because for every $q\ne p$ some element of $K_p$ is nonzero at $q$. It follows that $\nu_p|_D$ is a scalar multiple of evaluation at $p$. Equation (18) then makes $\ell_p|_W$ the same scalar multiple of evaluation. The equality $\ell_p(V^2)=0$, applied to a square nonzero at $p$, makes this scalar zero. Consequently

$$
\boxed{\partial_p(F_2)=0,\qquad \nu_p(D)=0.}
\tag{19}
$$

All lower polynomial generators are now fixed, and the cubic values factor through $C=F_3/D$. The base-supported trace-zero cubic maps give the same scalar functional on their $(\beta-1)$-dimensional subspace at every residual point. For the remaining class $b$, (14) gives a common scalar $c$. Evaluating (11) at a point $q\ne p$ and choosing $x\in K_p$ nonzero at $q$ shows that $\nu_q(b)=c$. Thus the values on every primitive cubic are a single functional $\lambda\in C^*$, independent of the residual point.

Let $D_\lambda$ be the corresponding ambient cubic translation. On every residual Laurent component, $\partial_p$ agrees with $D_\lambda$ on all polynomial generators. For a quartic relation $F$, therefore,

$$
\bigl(\varphi_S(F)-D_\lambda(F)\bigr)|_\Gamma=0.
$$

This difference lies in $V$, which restricts injectively to $\Gamma$. It is zero, proving the lemma. In particular, the pure linear-and-quadratic quartic transition values vanish once the supported maps are scalar. This conclusion uses the actual conormal map on the localized algebra, not normality of an arbitrary finite reduction.

## The exceptional rational normal curve

If $\Gamma$ is not contained in a rational normal curve, the codimension-one case of the [scroll theorem](quartic-multiplier-scroll-and-transition.md#the-scroll-forced-by-a-nonscalar-map) makes every $A_p$ scalar. The lemma therefore removes all reduced quartic values modulo translation.

Suppose instead that $\Gamma$ lies on a rational normal curve. Put $n=a-1$. Choose an affine parameter $t$ with every point $t_p$ finite, and use the compatible frames from $\mathcal O_{\mathbf P^1}(n)$. Then

$$
V=\operatorname{ev}_\Gamma\mathbf C[t]_{\le n},
\qquad K_p=(t-t_p)\mathbf C[t]_{\le n-1}.
\tag{20}
$$

The rectangular dimension bound is two. Inclusion and division by $t-t_p$ are independent compatible maps, so every $A_p$ has the form

$$
A_p((t-t_p)g)=\bigl(c_p(t-t_p)+d_p\bigr)g.
\tag{21}
$$

Put $r_p=d_p-t_pc_p$. For $x,y\in\mathbf C[t]_{\le n}$, their Bezoutian

$$
B_{x,y}(s,t)=\frac{x(s)y(t)-y(s)x(t)}{t-s}
\tag{22}
$$

is symmetric and has degree at most $n-1$ in each variable. These Bezoutians span $\operatorname{Sym}^2\mathbf C[t]_{\le n-1}$: the map from $\bigwedge^2\mathbf C[t]_{\le n}$ is injective, since multiplication by $t-s$ recovers its alternating polynomial, and both spaces have dimension $n(n+1)/2$.

Evaluate (13) at any affine $t$. Orthogonality to $W$ gives

$$
\bigl((tc_p+r_p)B_{x,y}(t_p,t)\bigr)_{p\in\Gamma}\in V.
\tag{23}
$$

By the spanning assertion this holds for every symmetric Bezoutian, including $B(s,t)=f(s)f(t)$. Choose two distinct $t$ away from the zeros of $f$ and subtract the resulting conditions. It follows that

$$
(c_p)_p\,\operatorname{ev}_\Gamma f\in V,
\qquad (r_p)_p\,\operatorname{ev}_\Gamma f\in V
\quad(f\in\mathbf C[t]_{\le n-1}).
\tag{24}
$$

Taking $f=1$ represents these two vectors by polynomials of degree at most $n$. Taking $f=t^{n-1}$ makes each polynomial times $t^{n-1}$ agree on $\Gamma$ with a polynomial of degree at most $n$. The difference has degree at most $2n-1<d$, so is zero. Both representing polynomials consequently have degree at most one. Thus there are four scalars $\alpha,b_0,\gamma,\delta$ such that

$$
c_p=\alpha t_p+b_0,\qquad
r_p=\gamma t_p+\delta,\qquad
d_p=\alpha t_p^2+(b_0+\gamma)t_p+\delta.
\tag{25}
$$

A common cubic translation changes $c_p$ by a constant and $r_p$ by the opposite constant times $t_p$. Its one-dimensional subspace is the kernel of the displayed quadratic polynomial $d(t)$. After quotienting by translation, at most three parameters remain.

The preceding lemma makes the restriction from all reduced quartic values modulo translations to these supported data injective: a tuple with zero supported class has scalar supported maps and hence is itself a translation. Including the already scalar trace-zero base classes, the full reduced quartic-value space therefore has dimension at most $\beta+3$ before translations, and at most three after them. This is only an upper bound on values compatible with all actual relations; arbitrary quadratic polynomials $d(t)$ are not asserted to occur.

## Return to the full ring

We use a finite-dimensional projection lemma. Let $U$ have dimension $a+3$, and let $\mathcal L\subset\operatorname{Hom}(E,U)$ be a fixed linear space of dimension at most $a$. For a general three-plane $S\subset U$, coefficient projection

$$
\mathcal L\longrightarrow\operatorname{Hom}(E,U/S)
\tag{26}
$$

is injective. A nonzero map of rank $k\le3$ is killed only when its image lies in $S$; the locus of such three-planes has dimension $(3-k)a\le2a$. Maps of larger rank cannot be killed. The incidence over $\mathbf P(\mathcal L)$ consequently has dimension at most

$$
\dim\mathcal L-1+2a<3a=\dim\operatorname{Gr}(3,U).
\tag{27}
$$

Its image misses a general three-plane, proving the lemma.

The [full-ring quartic detector](cubic-weight-quartic-detection.md) says that actual maps with zero cubic constants are determined by their quartic tuples in $\operatorname{Hom}(E_4,R_1)$, and that the cubic translation space has dimension exactly $\beta$. If $\ker c_3$ contained four independent classes, their quartic tuples together with the translations would span a fixed $(\beta+4)$-dimensional space. By (3) and (26), projection modulo a general $S$ would preserve that dimension. Its projected tuples are actual quartic values on $R/(S)$, whose dimension was just bounded by $\beta+3$. This contradiction proves (4).

When the general residual section is not on a rational normal curve, the reduced bound before translations is $\beta$. The same argument using one independent class and the translations proves (5). For this vanishing conclusion alone, the projection step needs only $a>\beta$, in addition to the other hypotheses of the quartic detector and $a\ge3$.

Finally, when $M=0$, quadratic products of $V$ are supported on $\Gamma$. Since $\dim F_2=v-a$,

$$
\delta_2=v-a-\dim V^2.
\tag{28}
$$

A rational normal curve containing $\Gamma$ gives $\dim V^2=2a-1$. Thus (6) excludes that curve and implies (5). In the high-Chern notation $j=(c_2(X)H-2v)/4$, Riemann–Roch gives $v=3r-j$, so the exceptional numerical endpoint is $\delta_2=10-j$.

In the established smooth-or-cDV finite-base range with $\beta\le5$, $v\ge360$ and $0\le c_2(X)H\le2v+24$, the size conditions in (3) hold whenever $M=0$. The hypothesis $M=0$ remains essential here. The note gives neither a bound for the corresponding nonparameter-base kernel nor a solution of the remaining cubic-weight primary obstruction or the general Hodge problem.

The separate [minimum-selector corollary](parameter-base-minimum-cubic-kernel-vanishing.md) excludes the residual rational-normal-curve alternative in the established nonfibred high-Chern minimum branch with $v\ge730$. It reuses the accepted canonical-image scroll mechanism and therefore supplies $\ker c_3=0$ there. This additional conclusion retains that minimum-selector and pencil-exclusion input; it is not inferred from the parameter-base hypotheses alone.
