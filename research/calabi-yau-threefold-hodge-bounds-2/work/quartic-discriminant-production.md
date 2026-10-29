# The quartic discriminant algebra on a weak del Pezzo image

Date: 2026-10-28. Active baseline: `8620a6a`. Status: a new discrepancy bound for the actual image, acyclicity of the actual discriminant eigensheaves, and a uniform source bound in the supplied canonical weak-del-Pezzo image sector. The deductions await separate mathematical review. The hypotheses that the intrinsic fixed part vanishes and that the actual image belongs to this surface class are retained; neither is produced universally.

## Result and exact scope

Retain the actual quartic field and complete generic canonical image from [quartic-fixed-part-production.md](quartic-fixed-part-production.md):

$$
S\xrightarrow{\sigma}Y_0\xrightarrow{q_0}T_0,
\qquad [k(Y_0):k(T_0)]=4,
\qquad k=\mathbf C(t),
$$

$$
K_S=(q_0\sigma)^*L_0+Z,
\qquad P_0=(q_0)_*\sigma_*Z,
\qquad p=p_g(S),\quad\delta=L_0^2.
\tag{1}
$$

The actual $T_0$ is normal, Cohen–Macaulay and geometrically rational, with rational singularities. The class $L_0$ is ample Cartier and generated, and $h^0(T_0,L_0)=p$. Throughout this note assume

$$
\boxed{P_0=0.}
\tag{2}
$$

The accepted theorem then makes $Y_0$ Gorenstein canonical with $K_{Y_0}=q_0^*L_0$.

**Theorem.** Under (1)–(2):

* The actual target $T_0$ is rationally factorial and $1/4$-lc. This conclusion does not assume that $T_0$ is Gorenstein or weak del Pezzo.
* The two rank-one reflexive eigensheaves on the actual discriminant cover of degree at most two are acyclic. Their cohomology is inherited from the original finite algebra, including when that cover is connected.
* Suppose, in addition, that the actual geometric $T_0$ is a **canonical weak del Pezzo surface**, meaning that it has Du Val singularities and $-K_{T_0}$ is nef and big. There is one universal constant $C$ such that either the original quartic field has a quadratic intermediate, or

$$
\boxed{2p-\delta\le C\sqrt{p+1}.}
\tag{3}
$$

  The same $C$ works for every polarization $L_0$ and every actual algebra satisfying the stated hypotheses. Root eigendivisors need not be nef.

For the retained Calabi–Yau jet configuration, this entire additional surface sector is uniformly Hodge bounded. Indeed its actual section surplus is of order $m^2$, while (3) permits only order $m^{3/2}$; the exact comparison appears below. A quadratic intermediate instead gives the already established $H^3<256^4$.

The theorem concerns the actual canonical image and its actual discriminant cover. It is not an application of a surface MMP replacing an arbitrary rational image by a weak del Pezzo surface. Uniform $1/4$-lc singularities alone do not supply that extra geometry.

## The finite canonical source controls target discrepancies

A canonical surface is rationally factorial. Let $D$ be a target Weil divisor. Locally at a target point, take a common multiple of its divisorial pullback that is Cartier near the finite source fibre. Over the resulting semilocal ring this Cartier divisor is principal. The norm of its defining rational function makes a positive multiple of $4D$ principal on the target. Thus $T_0$ is rationally factorial, in particular $K_{T_0}$ is rational Cartier.

Write the finite ramification formula as

$$
K_{Y_0}=q_0^*K_{T_0}+R_q,
\qquad R_q\ge0.
$$

For any divisorial valuation $v$ over $T_0$, choose an extension $w$ to $k(Y_0)$ and let $e$ be its ramification index. Comparing canonical divisors on models representing these valuations gives

$$
A_{Y_0}(w)=eA_{T_0}(v)-w(R_q).
$$

The source is canonical, so $A_{Y_0}(w)\ge1$ for every divisorial $w$. The effective rational Cartier divisor $R_q$ has nonnegative order at $w$, and $e\le4$. Hence

$$
\boxed{
A_{T_0}(v)=\frac{A_{Y_0}(w)+w(R_q)}e
\ge\frac1e\ge\frac14.
}
\tag{4}
$$

This is a bound for the bare target. It does not assert that the normalized branch pair is $1/4$-lc, that the target has bounded Cartier index without further geometry, or that its canonical class is nef.

## The discriminant eigensheaf retains the full cohomology

Use the actual reflexive decomposition from the preceding note:

$$
\mathcal A_0=(q_0)_*\mathcal O_{Y_0}
=\mathcal O_{T_0}\oplus\mathcal N_0\oplus\mathcal E_0,
\qquad \mathcal N_0=\omega_{T_0}\otimes L_0^{-1}.
$$

Both $Y_0$ and $T_0$ have irregularity zero. The canonical section space of $Y_0$ is exactly the pulled-back $H^0(T_0,L_0)$. Finite pushforward, Serre duality and the direct decomposition therefore give

$$
\boxed{
H^j(T_0,\mathcal E_0)=
H^j(T_0,\mathcal E_0\otimes L_0)=0
\qquad(j=0,1,2).
}
\tag{5}
$$

For example, $H^2(\mathcal A_0)$ has dimension $p$, and $H^2(\mathcal N_0)$ already has that dimension by duality. Similarly $H^0(\mathcal A_0\otimes L_0)$ is exhausted by $H^0(L_0)$. The other vanishings follow from irregularity zero and duality. In the usual terminology, $\mathcal E_0(2L_0)$ is an Ulrich sheaf; only the explicit vanishings (5) are needed here.

Let $\rho:T_1\to T_0$ be the actual discriminant cover constructed from the binary Frobenius form. If it already gives a quadratic intermediate in $k(Y_0)/k(T_0)$, the accepted involution argument applies. Otherwise retain the normalization in the actual compositum and its split reflexive algebra

$$
\mathcal A_1=
\mathcal O_{T_1}\oplus\mathcal M_1\oplus\mathcal M_2\oplus\mathcal N_1,
\qquad
(\mathcal M_1\otimes\mathcal M_2)^{**}=\mathcal N_1,
\qquad
\mathcal N_1=\omega_{T_1}\otimes(\rho^*L_0)^{-1}.
\tag{6}
$$

When the degree-two cover is connected, its involution exchanges the two isotropic lines. Over the smooth locus, descent of their direct sum identifies

$$
\rho_*\mathcal M_i\simeq\mathcal E_0.
$$

Both sides are reflexive on the normal surface, so the identification extends across the isolated singular points. Finite pushforward and (5) prove

$$
\boxed{H^j(T_1,\mathcal M_i)=0
\qquad(i=1,2;\ j=0,1,2).}
\tag{7}
$$

For a degree-one component the assertion follows directly from the split decomposition of $\mathcal E_0$. Thus (7) is not an assumption that the new source is regular. It is an actual cohomological consequence of the retained algebra.

All subsequent numerical arguments may be made over $\bar k$ on a connected component. Vanishing of an actual coefficient after that field extension is vanishing before extension. The preceding note's quadratic-base-extension lemma then supplies an intermediate in the original $k$-field whenever one of the two coefficients vanishes.

## A normal quartic algebra limits negative root intersections

Write the rank-one summands in (6) as

$$
\mathcal M_1=\mathcal O_{T_1}(-U),
\qquad \mathcal M_2=\mathcal O_{T_1}(-V),
\qquad U+V=B-K_{T_1},\quad B=\rho^*L_0.
$$

These may be Weil divisors. At a codimension-one point the algebra has a basis $1,x,y,xy$, with $x,y$ the trace-zero isotropic directions. Its multiplication has the form

$$
x^2=\alpha+\gamma_1y,
\qquad y^2=\beta+\gamma_2x,
\tag{8}
$$

where the global coefficients are sections of the reflexive sheaves associated with

$$
2U,\quad 2V,\quad 2U-V,\quad2V-U,
$$

respectively. Isotropy removes the $xy$ coefficient in either square. Before imposing trace zero, the coefficient of $x$ in $x^2$ has twice its value as the algebra trace of $x$, as is seen in the basis $1,x,y,xy$; hence that coefficient is zero. The same calculation removes the $y$ coefficient in $y^2$. These statements extend reflexively from codimension one.

**Normality lemma.** Suppose the target is rationally factorial and intersections of distinct prime curves are nonnegative. If $C$ is a prime curve with $C^2=-n<0$, then

$$
\boxed{U\cdot C\ge-\frac n2,
\qquad V\cdot C\ge-\frac n2.}
\tag{9}
$$

Here the intersections may be rational, and an identically zero coefficient is assigned infinite vanishing order. To prove the first inequality, suppose $U\cdot C=-r$ with $2r>n$, and let $t$ be a target uniformizer at $C$. The coefficient $\alpha$ has order at least $\lceil2r/n\rceil\ge2$ there. If $V\cdot C\ge0$, the same is true of $\gamma_1$, and $x/t$ is integral by the first equation (8). This contradicts normality of the finite algebra and its displayed free basis.

If instead $V\cdot C=-s<0$, both $\alpha$ and $\beta$ vanish along $C$. The two cross coefficients cannot both vanish there: otherwise the special fibre algebra is $\kappa(C)[x,y]/(x^2,y^2)$, a local algebra of embedding dimension two. A normal one-dimensional finite algebra with this local special fibre would be a DVR with residue field $\kappa(C)$, whose quotient by $t$ has embedding dimension at most one.

Suppose $\gamma_1$ is a unit. Effectivity and intersection with $C$ force $s\ge2r$, so $\beta$ has order at least two. Eliminating $y$ gives the monic quartic

$$
x^4-2\alpha x^2-\gamma_1^2\gamma_2x
+\alpha^2-\gamma_1^2\beta=0.
$$

All nonleading coefficients vanish modulo $t$, and its constant coefficient has order at least two. Its local ring at $(t,x)$ therefore has embedding dimension two, again contradicting the DVR property. If $\gamma_2$ is a unit, elimination of $x$ gives the same contradiction: both $\beta^2$ and $\gamma_2^2\alpha$ have order at least two. This proves (9), and the other inequality is symmetric.

The lemma uses the actual normal algebra. A proposed pair of divisor classes and numerical section counts would not supply it. On a smooth target it implies nonnegative root intersection with every $(-1)$-curve, and intersection at least $-1$ with every $(-2)$-curve.

## The supplied weak del Pezzo geometry survives the cover

Now impose the additional hypothesis that $T_0$ is canonical weak del Pezzo. The discriminant cover is étale in codimension one. Thus $T_1$ is again canonical and $-K_{T_1}=\rho^*(-K_{T_0})$ is nef and big. Its minimal resolution is a smooth weak del Pezzo surface and is rational.

Continue over a geometric connected component and let $r\in\{1,2\}$ be its degree over $T_0$. Set

$$
p_1=h^0(T_1,B),\qquad \delta_1=B^2.
$$

Nef-big vanishing applies to $B-K_{T_1}$. Since $B$ is Cartier, Riemann–Roch therefore gives

$$
\boxed{p_1=1+r(p-1),\qquad\delta_1=r\delta.}
\tag{10}
$$

The normal compositum source is a quasi-étale cover of the canonical $Y_0$ and remains Gorenstein canonical. Equations (6)–(7), duality, and $H^1(T_1,B)=0$ show that it is regular and that its entire canonical space is $H^0(T_1,B)$. In particular the singular-cover construction has not silently replaced the complete canonical space by a smaller invariant space.

Assume neither actual $\gamma_i$ vanishes. Then $2U-V$ and $2V-U$ are effective Weil classes. Their positive linear combinations show that $U,V$ are pseudoeffective. Write

$$
h(D)=(-K_{T_1})\cdot D.
$$

Since $-K_{T_1}$ is nef, effectivity gives

$$
\boxed{\frac12h(U)\le h(V)\le2h(U).}
\tag{11}
$$

By (7), the reflexive sheaves $\mathcal O(-U),\mathcal O(-V)$ have Euler characteristic zero. Riemann–Roch for Weil divisors on a Du Val surface gives

$$
\boxed{U^2=h(U)+O(1),\qquad V^2=h(V)+O(1).}
\tag{12}
$$

The constants in (12) are universal here. Indeed the resolution has degree $1\le K^2\le9$ and Picard rank at most nine; its exceptional ADE configuration has rank at most eight. There are finitely many possible local class groups and corrections. The correction formula is equivalently the ADE character calculation in [Lim–Rota, *Riemann–Roch coefficients for Kleinian orbisurfaces*, Proposition 3.6 and §4](https://arxiv.org/pdf/2103.10767). Only boundedness of this finite set is used.

The Cartier Riemann–Roch formula for $B=U+V+K$ now gives

$$
\boxed{UV=p_1+O(1),\qquad
2p_1-\delta_1=2+h(U)+h(V)-K_{T_1}^2.}
\tag{13}
$$

The second equality is exact. The first retains the local corrections from (12).

## An ample shift controls both nonnef roots

The necessary numerical data of canonical weak del Pezzo surfaces form a finite list. On a smooth resolution, the negative curves have square $-1$ or $-2$. Their classes are finite in each of the finitely many Picard lattices: their anticanonical degrees are respectively one and zero, and the orthogonal complement of $K$ is negative definite. The effective-cone description is [Derenthal–Joyce–Teitler, *The nef cone volume of generalized Del Pezzo surfaces*, Theorem 3.10 and §5](https://msp.org/ant/2008/2-2/ant-v2-n2-p03-s.pdf). Degrees eight and nine have the elementary plane or ruled descriptions.

Contracting any subset of the finite $(-2)$-configuration restricts the nef cone to its orthogonal subspace. Hence the normal canonical targets also have only finitely many numerical cone types and Weil lattices with bounded denominators. Choose one ample Cartier numerical class $A$ for each type. Its numerical data are uniformly bounded. No deformation of the actual surface or its algebra is performed by this choice.

If $C$ is a negative prime on $T_1$, its strict transform on the minimal resolution has square at least $-2$. Numerical pullback increases that square, so $C^2\ge-2$. Distinct prime curves have nonnegative intersection. Equation (9) therefore gives $U C,V C\ge-1$. Since $AC$ is a positive integer, both shifted classes

$$
P_U=U+A,\qquad P_V=V+A
\tag{14}
$$

are nef. For a nonnegative-square prime $C$, the class $C$ itself is nef, so pseudoeffectivity of $U,V$ already gives nonnegative intersection. This checks every curve in (14), including negative root curves on which $U$ or $V$ was not nef.

The slice $h(P)=1$ of each nef cone is compact, since $-K$ is nef and big. Its finite numerical list gives a uniform bound $AP\le C_0h(P)$ for nef $P$. Applying this to (14) and using (12) gives

$$
P_U^2\le C_1h(P_U)+C_2,
\qquad
P_V^2\le C_1h(P_V)+C_2.
\tag{15}
$$

These inequalities are the useful replacement for an unjustified claim that either root is nef.

## The finite nef cone gives the square-root gap

Fix one of the finitely many nef cones and express $P_U$ as a nonnegative combination of its fixed rational extremal generators. Each generator has positive anticanonical degree. If $h(P_U)$ is large, a largest coefficient is comparable to $h(P_U)$.

That generator must have square zero: a positive square would contribute a quadratic term contradicting (15). Distinct nef rays have positive intersection with a nef square-zero ray, by the Hodge index theorem. The cross terms in (15) therefore bound every other coefficient. Consequently

$$
U=aF+D,\qquad a\longrightarrow\infty,
\qquad D\text{ in a uniformly bounded numerical set},
\tag{16}
$$

where $F$ is a conic-fibre class. Such a ray is semiample, and its primitive fibre is Cartier with $F^2=0$ and $h(F)=2$. Its general fibre avoids the isolated singularities. In particular $UF$ is integral, even if $U$ is only Weil.

Substituting (16) in the original relation (12), rather than in the weaker shifted estimate, yields

$$
2a(UF-1)=O(1).
$$

The bounded term is uniform. Integrality therefore forces

$$
\boxed{UF=1\quad\text{when }h(U)\text{ is sufficiently large}.}
\tag{17}
$$

The same conclusion applies to $V$ with a conic-fibre ray $G$. If either root height is bounded, (11) bounds both. The compact nef slice applied to (14) then bounds both root classes, and (13) bounds $p_1$.

For unbounded heights, (11) makes the two leading coefficients in (16) comparable. If $F=G$, equation (17) gives

$$
BF=(U+V+K)F=1+1-2=0,
$$

contradicting bigness and nefness of $B$ against a nonzero nef fibre class. If $F\ne G$, their intersection is positive, and the two bounded remainders give

$$
UV=ab(FG)+O(a+b+1).
$$

Thus (11) and (13) imply $h(U)+h(V)\le C_3\sqrt{p_1+1}$. Equation (13) proves the universal estimate

$$
2p_1-\delta_1\le C_4\sqrt{p_1+1}.
$$

Finally (10), with $r\le2$, converts this to (3), after increasing the constant. This proof keeps the actual cross coefficients: if either coefficient vanishes, the accepted quadratic-subfield construction applies instead. It makes no assertion that arbitrary rational surfaces have this finite cone structure.

## The actual jet surplus bounds the source

Return to the current retained point count

$$
m=\lfloor V^{1/4}\rfloor\ge51,
\qquad
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21.
$$

The full adjoint calculation in [elliptic-excess-production.md, equations (10)–(12)](elliptic-excess-production.md#the-current-point-count-operation) retains every multiplier-ideal loss and proves

$$
8p-16-v\ge\frac{489m^2-78m-36}{3},
\qquad v<29m^3.
$$

Under $P_0=0$, $Y_0$ is the canonical model and its finite degree is four, so $v=4\delta$. Therefore

$$
\boxed{
2p-\delta\ge4+\frac{489m^2-78m-36}{12}>40m^2,
\qquad p\le\delta+2<\frac{29}{4}m^3+2.
}
\tag{18}
$$

The upper bound for $p$ uses the degree bound for a nondegenerate surface image, $\delta\ge p-2$. Combining (3) and (18) gives

$$
40m^2<C\sqrt{\tfrac{29}{4}m^3+3}
\le3Cm^{3/2}.
$$

Thus $m<(3C/40)^2$ in the branch with both nonzero coefficients. If a coefficient vanishes, the quadratic intermediate descends to the original field, and [the inherited adjusted packing argument](elliptic-excess-production.md#the-quadratic-outcome-is-bounded) gives $V<256^4$. Since $V<(m+1)^4$, both alternatives bound the actual source minimum uniformly. The inherited bounded-minimum theorem then bounds the source Hodge sum.

The constant obtained from the finite cone data is existential here; no explicit numerical Hodge bound is extracted. What is bounded is the supplied sector of actual sources, not a list of isolated examples.

## Remaining construction

The new general conclusion is the genuine $1/4$-lc, rationally factorial structure of the actual image under $P_0=0$, together with full acyclicity of the discriminant eigensheaves. Within the additional Du Val and nef-big anticanonical target class, normality controls the nonnef root intersections and the actual jet surplus excludes unbounded source volume.

For a general retained rational-singular image, neither Du Val singularities nor nefness and bigness of its anticanonical class has been produced. Its $1/4$-lc property does not license the finite weak-del-Pezzo cone argument. The branch $P_0>0$ also remains outside all canonical-source deductions here. No finite-order or scalar-absorption repair preserving the old frame is repeated.

The remaining genuine operation is to control that intrinsic positive fixed part, produce a suitable actual target without losing the source field and canonical frame, or force a cross coefficient to vanish in the remaining negative-curve geometry. The unrestricted Hodge bound remains unresolved.
