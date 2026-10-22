# Quasi-étale complete map and its section algebra

Date: 2026-10-22. Status: new general restrictions on complete quasi-étale polarization maps, exact double-cover identities, and a bounded equality branch. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: the [quadratic-deficit and Ulrich-sheaf argument](general-quasietale-deficit.md) proves \(H^3\le54\) when \(c_2H=36\), and \(H^3\le56\) when \(c_2H=32\), for primitive rank-one complete quasi-étale double maps. The [uniform small-degree hull theorem](general-small-degree-hull.md) adds \(H^3\le112\) when \(c_2H=28\), leaving \(c_2H\le24\) in an unbounded sequence. The anti-invariant degree-two system induces a birational map on the crepant quotient resolution. Its positivity also gives a [bounded-genus pencil transfer](general-ulrich-volume-selection.md) without an exceptional-verticality hypothesis; uniform pencil existence and volume remain unproved.

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(H\) be ample and globally generated, and factor its complete morphism through the normalization of its image:

\[
X\xrightarrow{f}Y\longrightarrow V\subset\mathbb P^{s-1},
\qquad H=f^*A,
\qquad s=h^0(X,H)\ge4.
\tag{1}
\]

The first map is finite. Assume it is quasi-étale, meaning étale outside a closed subset of codimension at least two, and has degree \(\delta>1\). Pullback identifies

\[
H^0(Y,A)=H^0(X,H).
\tag{2}
\]

Unless explicitly stated in the equality branch below, neither Picard number one nor primitivity is assumed. Put \(d=H^3\) and \(c=c_2(X)H\).

## Canonical class and branch curve

**Theorem.** In (1), \(Y\) is Gorenstein canonical and

\[
\omega_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{3}
\]

The branch locus has a curve component. More precisely, a nontrivial complete quasi-étale map as in (1) cannot be étale outside a finite set. This statement does not exclude additional isolated branch components when \(\delta>2\).

**Proof.** Take the normalized Galois closure, writing

\[
Y=Z/G,
\qquad X=Z/K
\]

for a subgroup \(K\subset G\). Its map to \(X\) is quasi-étale and hence étale by [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB). Thus \(Z\) is smooth and \(K_Z\simeq\mathcal O_Z\). The map \(Z\to Y\) is quasi-étale, so no nonidentity element of \(G\) fixes a divisor.

Let \(\chi:G\to\mathbb C^*\) be the character on the one-dimensional space \(H^0(Z,K_Z)\), and put \(G_0=\ker\chi\). Since its volume form is pulled back from \(X\), \(K\subset G_0\). Let \(Y_0=Z/G_0\), with quotient group \(\Gamma=G/G_0\), and let \(A_0\) be the pullback of \(A\). Then \(Y_0\) is Gorenstein canonical with trivial canonical bundle. Trace from \(X\to Y_0\) makes its first and second structure-sheaf cohomology vanish. Completeness gives

\[
H^0(Y,A)=H^0(Y_0,A_0)=H^0(X,H),
\tag{4}
\]

so \(\Gamma\) acts trivially on this space.

Write \(P=(Z\to Y)^*A\), with its pullback linearization, and

\[
F_g(m)=\sum_i(-1)^i\operatorname{Tr}\bigl(g\mid H^i(Z,mP)\bigr).
\]

For \(g\ne1\), the fixed locus has dimension at most one. Moreover, stabilizers act trivially on the fibers of \(P\). The holomorphic Lefschetz formula therefore makes \(F_g(m)\) affine in the integer \(m\): its dependence on \(m\) is the exponential of the first Chern class restricted to a curve or a point. The precise input is [Atiyah–Singer, *The Index of Elliptic Operators III*, Theorem (4.6), printed p. 566](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf#page=22).

If \(\gamma\ne1\) in \(\Gamma\), average over its coset in \(G\). Every element of that coset is nonidentity, so

\[
\overline F_\gamma(m)
=\frac1{|G_0|}\sum_{h\in G_0}F_{gh}(m)
=\sum_i(-1)^i\operatorname{Tr}\bigl(\gamma\mid H^i(Y_0,mA_0)\bigr)
\]

is affine. Set \(\lambda=\chi(g)\ne1\). Vanishing in positive degree, (4), and equivariant Serre duality give

\[
\overline F_\gamma(1)=s,
\qquad
\overline F_\gamma(0)=1-\lambda^{-1},
\qquad
\overline F_\gamma(-1)=-\lambda^{-1}s.
\tag{5}
\]

The positive-degree vanishing also follows by taking invariant summands of Kodaira vanishing on \(Z\). Affineness at \(-1,0,1\) implies

\[
(s-2)(1-\lambda^{-1})=0,
\]

contradicting \(s\ge4\). Thus \(G=G_0\), which proves the canonical assertion in (3). The two cohomology vanishings follow by trace from \(X\). Notice that \(Z\) itself need not be strict; only the relevant invariant cohomology was used.

Suppose now that the branch locus were finite. Every nonidentity \(g\) would have zero-dimensional fixed locus, so \(F_g(m)\) would be constant. Averaging over \(G\), and using multiplicativity of Euler characteristic under the étale cover \(Z\to X\), gives

\[
\chi(Y,mA)=\frac1\delta\chi(X,mH)+b
\]

with \(b\) independent of \(m\). At \(m=0\), both Euler characteristics vanish by (3) and strictness, so \(b=0\). At \(m=1\), vanishing and (2) give \(s=s/\delta\), a contradiction. \(\square\)

## Double-cover trace

Assume \(\delta=2\), and let \(g\) be the regular deck involution. The preceding theorem makes it symplectic. Its fixed locus is a nonempty disjoint union of smooth curves \(C_i\): linearization at a fixed point has determinant one, while an isolated fixed point of an involution on a threefold would have tangent action \(-I_3\). Along a fixed curve its normal action is \(-I_2\). This also agrees with [Favale, *Calabi–Yau quotients with terminal singularities*, Propositions 2.1–2.2](https://arxiv.org/pdf/1306.3555#page=8).

Choose a general smooth \(D\in|H|\), transverse to all \(C_i\). All sections are invariant by (2), so \(D\) is invariant. Adjunction gives \(K_D=H|_D\), \(q(D)=0\), and \(p_g(D)=s-1\), with trivial action on \(H^0(D,K_D)\). Each point of \(D\cap C_i\) has tangent action \(-I_2\). The isolated holomorphic Lefschetz formula, [Atiyah–Bott, Theorem 4.12, printed p. 458](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/abott2.pdf#page=9), gives

\[
s=L(g,\mathcal O_D)=\frac14\sum_i H\cdot C_i.
\]

Therefore

\[
\boxed{\sum_iH\cdot C_i=4s=\frac{2d+c}{3}.}
\tag{6}
\]

For \(m\ge2\), Kodaira vanishing on \(D\) applies to \(mH|_D=K_D+(m-1)H|_D\). Fixed fibers still have character one, so its Lefschetz trace is again \(s\). The equivariant restriction sequence then gives, starting from degree one,

\[
\operatorname{Tr}\bigl(g\mid H^0(X,mH)\bigr)=ms
\qquad(m\ge1).
\tag{7}
\]

Combining this with Riemann–Roch yields the exact eigenspace dimensions

\[
\boxed{h^0(X,mH)^-=\frac{d(m^3-m)}{12},}
\qquad
h^0(X,mH)^+=\frac{dm^3+(d+c)m}{12}.
\tag{8}
\]

In particular, \(d\) is even and \(h^0(X,2H)^-=d/2\). Fixed-curve genera cancel from these formulas.

## Algebra on the crepant resolution

Blow up the fixed curves and take the quotient:

\[
b:W=\operatorname{Bl}_{\coprod C_i}X\longrightarrow X,
\qquad
p:W\longrightarrow Y',
\qquad
q:Y'\longrightarrow Y.
\]

Locally the involution is \((z,x,y)\mapsto(z,-x,-y)\). In the blowup chart \(x=u,\ y=uv\), it acts by \((z,u,v)\mapsto(z,-u,v)\), and the quotient has smooth coordinates \((z,t=u^2,v)\). The volume form becomes

\[
dz\wedge dx\wedge dy
=u\,dz\wedge du\wedge dv
=\tfrac12dz\wedge dt\wedge dv.
\]

Thus \(q\) is a smooth crepant resolution, and \(p\) is a finite flat double cover branched along the exceptional ruled surfaces \(E_i\) of \(q\).

The eigensheaf decomposition supplies a Cartier divisor \(B\) such that

\[
p_*\mathcal O_W=\mathcal O_{Y'}\oplus\mathcal O_{Y'}(-B),
\qquad
2B\sim\sum_iE_i.
\tag{9}
\]

The literal fractional divisor \(\tfrac12\sum_iE_i\) is not asserted to be Cartier. Locally the anti-invariant generator is \(u\), whose square is the branch equation \(t\). Thus multiplication of two anti-invariant factors uses the branch section of \(2B\). This is the double-cover case of [Alexeev–Pardini, *Non-normal abelian covers*, equation (1.1), Lemma 1.1 and §1.2](https://arxiv.org/pdf/1102.4184#page=3).

Put \(L=q^*A\). Since \(p^*L=b^*H\), the identity \(Rb_*\mathcal O_W=\mathcal O_X\) and finite pushforward give

\[
H^i(Y',mL)=H^i(X,mH)^+,
\qquad
H^i(Y',mL-B)=H^i(X,mH)^-.
\tag{10}
\]

For every \(m>0\), both groups vanish when \(i>0\), while (8) gives their dimensions when \(i=0\). In particular,

\[
H^i(Y',L-B)=0\quad\text{for every }i,
\qquad
h^0(Y',2L-B)=d/2.
\tag{11}
\]

The anti-invariant summand in degree zero is also acyclic, because all structure-sheaf cohomology of \(X\) is invariant. Equations (9)–(10) identify the full section algebra with

\[
R(X,H)=
\bigoplus_{m\ge0}H^0(Y',mL)
\ \oplus\
\bigoplus_{m\ge0}H^0(Y',mL-B),
\tag{12}
\]

with the second summand anti-invariant and its product determined by the branch section.

Comparing the invariant Hilbert polynomial (8) with Riemann–Roch on \(Y'\) gives

\[
L^3=d/2,
\qquad c_2(Y')L=d+c.
\tag{13}
\]

For \(h_i=H\cdot C_i\) and \(g_i=g(C_i)\), the ordinary blowup intersections and adjunction on \(E_i\) also give

\[
L^2E_i=0,
\qquad LE_i^2=-2h_i,
\qquad E_i^3=8(1-g_i),
\qquad c_2(Y')E_i=4(g_i-1).
\tag{14}
\]

Indeed, if \(F_i\subset W\) is the exceptional divisor, then \(p^*E_i=2F_i\), \(F_i^3=-\deg N_{C_i/X}=2-2g_i\), and \(b^*H\cdot F_i^2=-h_i\). These give the first three identities by degree-two pullback. The last follows from \(\chi(\mathcal O_{E_i})=1-g_i=E_i^3/6+c_2(Y')E_i/12\).

The sum of the \(h_i\) is fixed by (6), but (14) still contains their genera. These identities alone do not supply a nef divisor of zero cube or a volume bound.

## Equality branch of the curve bound

**Proposition.** Assume now \(\rho(X)=1\), \(H\) is numerically primitive, and \(c_2(X)H=40\). Then a complete quasi-étale double cover as in (1) satisfies

\[
\boxed{H^3\le28.}
\tag{15}
\]

**Proof.** We have \(s\ge5\), since \(s=4\) would make \(Y=\mathbb P^3\), contradicting (3). Use the curve construction in [the quasi-étale restriction](general-primitive-map.md#quasi-étale-restriction). With \(r=s-3\), the image of two general hyperplanes is a nondegenerate integral curve \(\overline C\subset\mathbb P^r\), of degree

\[
a=d/2=3s-10=3r-1,
\]

whose normalization has genus \(a+1=3r\). Castelnuovo's bound is exactly \(\pi(a,r)=3r\). Hence both genus inequalities are equalities. The image curve is smooth and projectively normal, and its quadrics cut out a surface of minimal degree. These are the equality conclusions in [Harris, *A bound on the geometric genus of projective varieties*, §1, pp. 40–41](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=6). The plane-curve case has the same conclusion, with the plane itself as the quadric hull.

Here the required lifting is available, rather than assumed. Trace from \(X\), Kodaira vanishing and Serre duality give

\[
H^1(Y,kA)=H^2(Y,kA)=0\qquad(k\in\mathbb Z).
\tag{16}
\]

For a general hyperplane surface \(T\in|A|\), its restriction sequence gives \(H^1(T,kA|_T)=0\) for every integer \(k\). Thus sections restrict surjectively from \(Y\) to \(T\), and from \(T\) to the smooth curve \(C\). Normal generation lifts successively from \(C\) to \(T\) and to \(Y\): express a restricted degree-\(k\) section as a polynomial in linear sections, lift the linear sections, and divide the difference by the cutting hyperplane section, reducing to degree \(k-1\). Therefore the full section ring of \((Y,A)\) is generated in degree one. Since \(A\) is ample and \(Y\) normal, the original normalization map is an embedding and its image is projectively normal.

All quadrics through \(C\) lift to quadrics through \(Y\). Explicitly, for the two cutting linear forms \(\ell_1,\ell_2\), the Koszul sequence and \(H^1(Y,\mathcal O_Y)=0\) show that every section of \(2A\) vanishing on \(C\) is \(\ell_1u_1+\ell_2u_2\), with \(u_i\in H^0(Y,A)\). Subtract these products from an ambient lift of a curve quadric.

Let \(W\) be the common zero locus of the quadrics through \(Y\). Its intersection with a general codimension-two linear space is consequently the integral minimal-degree surface just obtained. Thus \(W\) has a unique four-dimensional component \(W_0\), of degree equal to codimension plus one. This component contains \(Y\): otherwise a general curve section of \(Y\) would contribute a component outside the integral surface section of \(W\). Therefore \(Y\) lies in a fourfold of minimal degree in \(\mathbb P^{s-1}\).

One primitive restriction bounds the ambient dimension without classifying Calabi–Yau constructions. If \(W_0\) is a rational normal scroll \(S(e_1,e_2,e_3,e_4)\), with \(e_i\ge0\), its rational ruling restricts nonconstantly to \(Y\); otherwise the nondegenerate \(Y\) would lie in one linear fiber. Pull it back to \(X\), and let the closure of a general fiber divisor have numerical class \(mH\), where \(m\) is a positive integer. A coordinate block of degree \(e_i>0\) contains a hyperplane section vanishing on \(e_i\) general ruling fibers. Pullback supplies a nonzero section of \(H\) whose divisor contains their closures. Hence

\[
1\ge e_i m,
\]

so every \(e_i\le1\). This also covers scrolls with a vertex: the ruling is used on its open domain, and the fiber closures are effective divisors on \(X\). The ambient dimension is therefore \(\sum e_i+3\le7\).

The remaining possibilities in the minimal-degree structure theorem also have ambient dimension at most seven: a linear fourfold, a quadric fourfold, or the four-dimensional cone over the Veronese surface. See [Harris, §3](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=13). Thus \(s\le8\), and Riemann–Roch gives \(d=6s-20\le28\). \(\square\)

This is an equality argument. For \(c<40\), the curve's deficit from Castelnuovo's maximum is bounded but need not vanish. Since \(d\) is even and \(2d+c\) is divisible by 12, \(c\) is divisible by four; the unbounded residual therefore has \(c\le36\). Neither projective normality nor a minimal-degree quadric hull follows from bounded deficit alone. Equations (3), (6), and (8)–(14) remain valid in that residual branch, but no primitive-volume bound for all its remaining Chern pairings is proved here.
