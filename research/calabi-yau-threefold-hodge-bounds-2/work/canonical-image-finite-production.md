# Finite quotient production from the original canonical field

Date: 2026-10-28. Starting state: 876fc24. Status: a new finite realization preserving the original selector, followed by a jet-packing volume bound; pending separate mathematical review. The inherited minimum-selector positivity, ample-model descent, and adjoint-field results retain their recorded evidence status. This note does not apply the generated multiple of the selector to the original jet system.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be an actual integral nef-big minimum positive integral movable-volume selector in a smooth flop class without a nontrivial fibration. Put $V=H^3$. Choose the original jet points simultaneously very generally as specified below, and set

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-186}{m(m+1)(m+2)}\right\rfloor,\qquad
U=H^0(X,H\otimes I_Q^m).
$$

Let $A=H^0(X,H\otimes\mathcal J(\mathfrak b_U))$ be the actual adjoint section space, and let

$$
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X).
$$

Assume the full jet system has three-dimensional image, as holds outside the inherited Hodge-sum-$42$ alternative. If $F/R$ is Galois of degree $d\ge2$, then

$$
\boxed{V<M_d^4,\qquad M_d=\max\{128,\,27d^2+3\}.}
\tag{1}
$$

In particular,

$$
\boxed{d=2\Longrightarrow V<128^4,\qquad
d=3\text{ and Galois}\Longrightarrow V<246^4.}
\tag{2}
$$

These are bounded-volume, hence uniformly Hodge-bounded, source sectors by the inherited [bounded minimum-volume saturation](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md#result). No assumption on $\rho(X)$ and no Cartier descent of the quotient polarization itself are required.

For the positive-geometric-genus canonical-image case, the original generic surface has $q=0$ and $p_g\ge30$. Beauville's canonical-image bound gives $d\le3$. Consequently, above $V\ge246^4$, this case has only the following possibilities:

* $R=F$, so the original complete generic canonical map is birational.
* $[F:R]=3$ and the extension is non-Galois.

Thus the remaining cubic field has $S_3$ normal closure. The theorem does not produce a finite model for that remaining extension.

## The finite model preserves the original polarization

The complete argument is recorded in [the polarized canonical-quotient note](polarized-canonical-quotient.md). Its finite polarized realization and jet descent do not require volume-form descent; that additional hypothesis is used only for the quasi-étale and canonical properties of the quotient. The essential form-independent ingredients are as follows.

Let $G=\operatorname{Gal}(F/R)$. Birational self-maps of the smooth $K$-trivial source are isomorphisms in codimension one. Choose a divisor $D_0=\operatorname{div}(a_0)$, so every section divisor is $D_a=D_0+\operatorname{div}(a/a_0)$. Since $A$ has no fixed prime divisor,

$$
D_0=-\min_{a\in A}\operatorname{div}(a/a_0)
$$

coefficientwise. All ratios on the right belong to $R$. Hence $G$ preserves $D_0$, every $D_a$, and the original full section ring of $H$.

The inherited [ample-model descent theorem](nef-model-hodge-transfer.md#descent-and-the-section-restriction) supplies

$$
f:X\longrightarrow Y,\qquad H=f^*L,
$$

with $L$ ample Cartier, $Y$ canonical Gorenstein, and $K_Y\sim0$. The action on the full section ring is regular on $Y$. Therefore the quotient is an actual finite morphism

$$
q:Y\longrightarrow Z=Y/G,\qquad \mathbf C(Z)=R.
\tag{3}
$$

The composite $X\to Z$ is a morphism, although it need not be finite. The same valuation and norm argument as in [finite-model divisor descent](canonical-field-descent.md#an-actual-finite-model-forces-divisor-descent) gives an ample integral Weil divisor $B$ on $Z$ such that

$$
\boxed{q^*B\sim L,\qquad dB\text{ is Cartier},\qquad B^3=V/d.}
\tag{4}
$$

The section space $A$, and hence $U$, descends to sections of the reflexive sheaf $\mathcal O_Z(B)$. The argument below uses this rational Cartier polarization; it never replaces $B$ by $dB$ when measuring volume.

If the canonical image has positive geometric genus, the inherited residue argument makes $G$ preserve $\Omega_X$. In that case $q$ is quasi-étale, $Z$ is Gorenstein canonical, and $K_Z\sim0$. These additional properties are not needed for the packing estimate.

## Choosing the points before the field is known

The choice of quotient cannot be treated as independent of the jets without justification. Here the original polarization supplies that justification.

For fixed $(X,H)$, the group $\Gamma=\operatorname{Aut}(Y,L)$ is finite. It is a linear algebraic group via a sufficiently high very ample power of $L$; a positive-dimensional faithful linear group action would make the nonuniruled $Y$ uniruled. Every possible deck group above is a subgroup of this fixed finite group.

For each such subgroup, the possible linearisations of $L$ form a torsor under its finite character group. Thus only finitely many quotient models and descended polarization classes occur. Choose $Q$ outside the simultaneous exceptional sets for all these possibilities. In particular:

* Its points lie in the isomorphism locus of $f$ and in free $\Gamma$-orbits.
* Their images under every relevant quotient are distinct very general smooth points.
* All single-point and multipoint positivity statements below hold for the corresponding quotient polarizations.

These requirements are compatible with the original very-general jet construction. This resolves the varying-group issue for the Galois branch; it asserts no analogous finiteness for arbitrary non-Galois subfields.

## Quotient positivity

The inherited [minimum-selector local positivity](minimum-degree-production.md#the-jet-map-comparison) gives

$$
\epsilon(H;x)\ge V^{1/3}/3
\tag{5}
$$

at a very general point. Let $z\in Z$ be very general, and choose $x\in X$ above it, where $f$ is an isomorphism and $q$ is étale. For any integral curve $C$ through $z$, take the effective cycle of strict transforms in $X$ of its finite pullback to $Y$. Its total $H$-degree is $d(B\cdot C)$, and its multiplicity at $x$ is $\operatorname{mult}_z C$. Applying (5) componentwise gives

$$
\boxed{\epsilon(B;z)\ge\frac{V^{1/3}}{3d}.}
\tag{6}
$$

This uses no finiteness of $X\to Z$ over its exceptional locus. Curves contained in that locus do not pass through the chosen $z$.

Write $W=B^3=V/d$. [Küchle, Theorem 1.1](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf#page=4) applies to nef-big polarizations on projective varieties. For rational Cartier $B$, apply it to a Cartier multiple and divide by that multiple. Equivalently one may pull back to a projective resolution, which preserves the constants at the chosen smooth points. It gives

$$
\epsilon(B;z_1,\ldots,z_N)\ge
\min\left\{
\frac{V^{1/3}}{3d},\
\frac{W^{1/3}}2,\
\frac{W^{1/3}(N-1)^{2/3}}N
\right\}.
\tag{7}
$$

If $N\ge27d^2$, the last term is no larger than the first, since its cube is at most $V/(dN)$. It is also no larger than the middle term in the present range $N\ge108$. Thus, putting

$$
t^3=W\frac{(N-1)^2}{N^3},
$$

the divisor $\beta^*B-t\sum E_i$ is nef on the blowup of the chosen smooth points, or on the same blowup after resolution.

## The descended jets contradict large volume

Choose a nonzero section of $U$. It descends to an effective Weil divisor linearly equivalent to $B$, with multiplicity at least $m$ at every $z_i$: the quotient is étale there and the section is invariant under its selected linearisation. On a resolution followed by the point blowups, the class

$$
\beta^*B-m\sum E_i
$$

is represented by an effective rational divisor. Intersecting it with the square of the nef divisor in (7) gives

$$
0\le W-Nmt^2.
$$

Substituting $t$ yields the necessary condition

$$
\boxed{\frac Vd=W\ge Nm^3\left(1-\frac1N\right)^4.}
\tag{8}
$$

It remains to check that the actual original point count violates (8). For $m\ge20$,

$$
(m-3)m(m+1)(m+2)=m^4-7m^2-6m\le V-186,
$$

so $N\ge m-3$. Since $V<(m+1)^4$,

$$
\frac{Nm^3}{V}>
\frac{(m-3)m^3}{(m+1)^4}\ge1-\frac7m.
$$

For $m\ge128$, Bernoulli's inequality gives

$$
\frac{Nm^3}{V}\left(1-\frac1N\right)^4
>
\left(1-\frac7m\right)\left(1-\frac4{m-3}\right)
\ge\frac{121}{128}\frac{121}{125}
=\frac{14641}{16000}>\frac12.
\tag{9}
$$

If also $m\ge27d^2+3$, the hypothesis for (7) holds. Equation (9) then contradicts (8), because $1/d\le1/2$. This proves (1).

The bound is therefore obtained on the original source, using the original full jet system. It is not a recursive volume decrease on a possibly singular quotient, and the Cartier index of $B$ does not obstruct the argument.

## The remaining positive-genus cubic surface

For completeness, [Beauville, Proposition 4.1 and its proof](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=12) gives $d\le3$ once $\chi(\mathcal O_Y)\ge14$ in the positive-geometric-genus image case. Here the inherited adjoint construction gives $p=p_g(Y)\ge30$ and (1) of [the canonical-core note](low-degree-canonical-core.md) gives $q(Y)=0$, so that threshold is satisfied.

In the remaining non-Galois cubic case, let $Y_{\min}$ be the smooth minimal generic surface and let $P$ be the generated moving divisor after resolving its complete canonical system. The canonically embedded image $\Sigma$ has degree at least $3p-7$. Hence

$$
P^2=3\deg\Sigma\ge9p-21,\qquad
v=K_{Y_{\min}}^2\le9(p+1),
$$

and therefore

$$
\boxed{0\le9\chi(\mathcal O_Y)-v\le30,\qquad
0\le v-P^2\le30.}
\tag{10}
$$

These bound the numerical defect from the surface Miyaoka–Yau line and the total canonical moving-square loss. They do not bound $\chi$, $v$, or the number of curves of zero canonical intersection, and do not justify discarding fixed or exceptional support.

## Remaining gap

The Galois quadratic and cyclic cubic positive-genus branches now have an absolute source-volume bound at every Picard rank. The proof depends on the actual H-preserving finite quotient model, the fixed finite polarized automorphism group, and the inherited source local-positivity estimate; none can be omitted.

For degree one, the original canonical map is birational and still retains source trace $H$. For the non-Galois cubic extension, volume-form descent and (10) do not produce the required finite polarized realization. Missing extension valuations exceptional over $X$ remain the obstruction. Neither remaining branch is bounded by this note.
