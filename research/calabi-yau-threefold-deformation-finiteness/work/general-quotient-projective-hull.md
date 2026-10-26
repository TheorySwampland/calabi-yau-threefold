# The quotient projective-bundle hull

Date: 2026-10-27. Status: a new four-dimensional hull and a uniform bound of four for the generic degree of its actual tautological map. The proof uses a volume bound valid without nefness or global generation of the corrected rank-two bundle. These deductions await independent review. Primitive volume remains unbounded by the argument.

## Setting and result

Use the actual bundle from [the corrected Serre construction](general-finite-image-volume-selection.md):

\[
0\longrightarrow\mathcal O_Z(L-B)
\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)
\longrightarrow0,
\]

\[
\det G=N=2L-B,\qquad
V=H^0(Z,G),\qquad n=\dim V=s-2.
\tag{1}
\]

The source \(X\) is smooth strict Calabi–Yau, of Picard number one, with primitive ample free \(H\), \(d=H^3\), \(c=c_2(X)H\ge0\), and \(s=d/6+c/12\). The quotient resolution \(Z\) is smooth strict Calabi–Yau. In the persistent all-elliptic branch,

\[
L^3=\frac d2,\quad L^2B=0,\quad
LB^2=-\frac{2d+c}{6},\quad B^3=0,\quad
N^3=2d-c>0.
\tag{2}
\]

Both \(L,N\) are nef and big. Also \(2B\) is effective. No positivity of \(G\) is assumed.

Let

\[
\pi:P=\mathbb P_Z(G)\longrightarrow Z,\qquad
\xi=\mathcal O_P(1),
\]

in the quotient convention. Its complete tautological map has image

\[
\phi_\xi:P\dashrightarrow T\subset\mathbb P(V^*).
\tag{3}
\]

**Theorem.** If \(d>8208\), then

\[
\boxed{
\dim T=4,\qquad
\operatorname{vol}_P(\xi)\le\frac{55}{54}d,\qquad
\deg(\phi_\xi)\le4.
}
\tag{4}
\]

Write \(r=\deg(Z\dashrightarrow\Sigma)\le4\) for the existing determinant map, and let \(\mu\) be the generic number of its distinct evaluation lines through a general point of \(T\). Then

\[
\boxed{r\mu=\deg(\phi_\xi)\le4.}
\tag{5}
\]

In particular, \(r=3\) or \(4\) forces \(\mu=1\). The incidence fourfold is then birational to \(T\).

## The primitive projected image

The quotient in (1) gives a rational section of \(P\to Z\). Its image under (3) is the image

\[
V'\subset\mathbb P(V^*)
\tag{6}
\]

of the primitive subsystem \(H^0(X,\mathcal I_\Gamma(H))\subset H^0(X,H)\). Equivalently, it is the projection of the complete \(H\)-image from the line which is the image of \(\Gamma\). It is nondegenerate.

At the present volumes, \(V'\) has dimension three. A curve image would have degree at least \(n-1\). Pulling back a general hyperplane produces that many effective fiber divisors, whereas every member of the primitive system is integral. Thus a curve image would have degree at most one.

Suppose instead that \(V'\) is a surface, of degree \(a'\ge n-2=s-4\). Intersecting two general subsystem members gives an effective curve cycle of class \(H^2\). After Stein factorization, each general integral fiber closure \(C\) satisfies

\[
a'\,HC\le d,\qquad
HC\le\frac d{s-4}\le\frac{6d}{d-24}.
\tag{7}
\]

For \(d>168\), the last quantity is less than seven, so \(HC\le6\). The [symbolic-fiber theorem](general-symbolic-fiber-bound.md#rational-fibration-bound), with \(m=9\), then gives

\[
d\le2\cdot6\cdot9\cdot10=1080.
\]

This contradicts \(d>8208\). Hence \(\dim V'=3\).

A rational primitive subsystem cannot have a covering family of planes in its three-dimensional image when \(n\ge5\). Indeed, choose a general such plane meeting the finite open locus of the rational map. Its inverse image has a prime divisorial closure \(D\subset X\). At least two independent ambient hyperplanes contain the plane, so their pullbacks give two independent \(H\)-sections whose divisors contain \(D\). Both divisors are integral, hence equal \(D\), a contradiction.

The qualification about the finite open locus is necessary. A special plane lying entirely in an exceptional image of the base resolution is not excluded by this argument.

## The hull has dimension four

On the open subset where \(V\otimes\mathcal O_Z\to G\) has rank two, each point of \(Z\) supplies a line in \(\mathbb P(V^*)\). These lines are parametrized by the determinant Grassmannian image \(\Sigma\), which has dimension three for \(d>8208\). Their union is dense in \(T\).

Since \(P\) has dimension four and contains the rational section (6),

\[
3\le\dim T\le4.
\]

If \(\dim T=3\), then \(T=V'\). It is an integral threefold covered by a family of lines of dimension at least three. Segre's theorem, in the form recalled in [Mezzetti–Portelli, Introduction, p. 2](https://arxiv.org/pdf/math/0003213#page=2), says that such a threefold is a linear \(\mathbb P^3\), a quadric, or a scroll in planes over a curve. The quoted statement does not impose normality or smoothness.

The linear and quadric cases span at most \(\mathbb P^4\), while \(n=s-2\) is much larger than five. The scroll case contradicts the primitive-plane argument above. Thus \(\dim T=4\), proving that (3) is generically finite.

This proof uses a covering family of lines, rather than treating a finite cover of a uniruled image as itself uniruled.

## Section growth without bundle nefness

The regular section underlying (1) yields, for every \(m\ge1\),

\[
0\longrightarrow
\mathcal O_Z(L-B)\otimes\operatorname{Sym}^{m-1}G
\longrightarrow\operatorname{Sym}^mG
\longrightarrow\mathcal I_\Delta^m(mL)
\longrightarrow0.
\tag{8}
\]

Locally, the section is a regular sequence \((a,b)\). The symmetric-algebra quotient is the Rees algebra of the two-generated complete-intersection ideal \((a,b)\), so (8) is exact even at the four nodes of \(\Delta\).

Iterating (8), with the appropriate twists, and then dropping the ideal factors gives

\[
h^0(P,m\xi)=h^0(Z,\operatorname{Sym}^mG)
\le\sum_{i=0}^m h^0(Z,mL-iB).
\tag{9}
\]

Consequently

\[
\boxed{
\operatorname{vol}_P(\xi)
\le4\int_0^1\operatorname{vol}_Z(L-tB)\,dt.
}
\tag{10}
\]

Here the factor is \(4!/3!=4\). For completeness, the upper Riemann-sum passage requires no uniform vanishing theorem. Fix a rational partition of \([0,1]\). Since \(2B\) is effective, within each parity class of \(i\), the section spaces in (9) decrease as \(i\) increases. Bound the terms of each partition interval by its left-endpoint section space. Rounding introduces only finitely many fixed twists. For a fixed rational divisor \(D\) and a fixed twist, the leading \(m^3\)-coefficient of its section growth is \(\operatorname{vol}(D)/6\). The upper sums therefore bound the limsup in the definition of \(\operatorname{vol}_P(\xi)\). Refining the partition and using continuity of divisor volume proves (10).

## A bound for every divisor in the integral

Put \(D_t=L-tB\). For \(0\le t\le1/2\),

\[
D_t=(1-2t)L+tN
\]

is nef and big, so

\[
\operatorname{vol}(D_t)=D_t^3
=\frac d2-\frac{2d+c}{2}t^2
\le d\left(\frac12-t^2\right).
\tag{11}
\]

For \(1/2\le t\le1\), use the following general bound for a big divisor \(D\) and a nef big divisor \(A\) on a smooth threefold:

\[
\operatorname{vol}(D)\le
\frac{(DA^2)^3}{(A^3)^2}.
\tag{12}
\]

Indeed, on a model carrying a nef Fujita approximation \(M\le p^*D\), effectivity gives \(M(p^*A)^2\le DA^2\). The nef Khovanskii–Teissier inequality gives \(M^3(A^3)^2\le(M(p^*A)^2)^3\). Taking approximations proves (12). The approximation and intersection inputs are [Boucksom–Favre–Jonsson, Theorems 2.15 and 3.1](https://arxiv.org/pdf/math/0608260). If \(DA^2\le0\), \(D\) is not big and its volume is zero.

Take \(A=N\). The exact mixed intersection is

\[
D_tN^2=\frac{10d-c-(8d+4c)t}{6}.
\tag{13}
\]

Because \(N^3>0\), \(x=c/d\) lies in \([0,2)\). On the region where (13) is positive, the right side of (12), divided by \(d\), equals

\[
F_t(x)=
\frac{[10-x-(8+4x)t]^3}{216(2-x)^2}.
\]

It decreases as \(x\) increases: the numerator controlling the derivative of its logarithm is

\[
14-40t+x(1+4t)\le16-32t\le0.
\]

Beyond the positive region the divisor has zero volume. Hence throughout \(1/2\le t\le1\),

\[
\operatorname{vol}(D_t)
\le dF_t(0)
=\frac d{108}(5-4t)^3.
\tag{14}
\]

Combining (10), (11), and (14) gives the actual upper bound

\[
\begin{aligned}
\operatorname{vol}_P(\xi)
&\le4d\left[
\int_0^{1/2}\left(\frac12-t^2\right)dt
+\int_{1/2}^1\frac{(5-4t)^3}{108}\,dt
\right]\\
&=4d\left(\frac5{24}+\frac5{108}\right)
=\frac{55}{54}d.
\end{aligned}
\tag{15}
\]

The raw self-intersection is instead

\[
\xi^4=N^3-2Nc_2(G)=\frac{2(d-c-12)}3.
\tag{16}
\]

It is not used as an upper bound for the moving degree. Formula (15) retains the possible contribution from the non-nef region \(t>1/2\).

## Primitive restriction on a small-degree hull

Write

\[
a'=\deg V',\qquad e=\deg T.
\]

The following two inequalities apply here:

\[
\boxed{3a'\ge4n-17,\qquad 3e\ge4n-21.}
\tag{17}
\]

For the first, repeat the normalized curve-section argument of [small-degree image selection](general-small-degree-image.md#normalization-and-sectional-genus), using the actual primitive subsystem of dimension \(n\). If \(3a'<4n-17\), write \(a'=n-3+\varepsilon\). The general image curve has geometric genus at most \(\varepsilon\), while its self-intersection on the normalized surface section exceeds \(4\varepsilon+5\). Hartshorne's theorem and irregularity zero make that curve rational. Completing the polarization then identifies the normalized threefold with a variety of minimal degree.

Since \(n\) is large, the only possibility is a rational normal scroll. Its general ruling plane has at least two independent complete hyperplanes through it. These sections pull back to sections of \(H\) on the normal source, extending over its codimension-two base locus. Their divisors contain the same prime source divisor, contradicting primitivity. Completeness of the original subsystem is not required.

For the fourfold, suppose \(3e<4n-21\), and write

\[
e=n-4+\epsilon.
\]

The same curve-section calculation now has ambient curve space \(\mathbb P^{n-4}\). It gives geometric genus at most \(\epsilon\) and self-intersection greater than \(4\epsilon+5\).

A resolution of \(T\) has irregularity zero: it is dominated generically finitely by a resolution of \(P\), whose irregularity is \(q(Z)=0\). Thus the normalized complete polarization is again a variety of minimal degree, now a fourfold. This is the normalization and ladder argument in [the uniform hull theorem](general-small-degree-hull.md#curve-section-and-normalization).

One must also lift the source through the hull normalization. The divisorial normalization defect has total degree at most \(\epsilon\), by the delta invariant of the general curve section. Since \(a'\ge n-3>\epsilon\), \(V'\) is not a divisorial component of that defect. Its generic point therefore has a unique lift. Moreover, the first inequality of (17) gives

\[
a'\ge\frac{4n-17}{3}>e.
\tag{18}
\]

Consequently every section of the completed hull polarization restricts injectively to \(V'\): a nonzero hyperplane divisor on the normalization has degree \(e\), so it cannot contain a threefold of degree \(a'>e\). Pullback and extension give independent sections of \(H\) on \(X\).

At large \(n\), the completed minimal-degree fourfold is a rational normal scroll with ruling \(\mathbb P^3\). The lift of \(V'\) dominates its ruling base; otherwise its original image would span at most a \(\mathbb P^3\). Hyperplanes through a general ruling \(\mathbb P^3\) form a vector space of dimension \(e\). Their restrictions vanish on the same moving source prime divisor. Since \(e\ge n-4>1\), primitivity is contradicted. This proves the second inequality of (17).

Thus (17) uses actual sections on the rank-one source. It does not assume normality, projective normality, or an initially complete hull embedding.

## Uniform degree and incidence consequence

Let \(k=\deg(\phi_\xi)\). Resolve its base ideal, with moving free divisor \(M\). Then

\[
ke=M^4\le\operatorname{vol}_P(\xi).
\tag{19}
\]

The inequality follows from the effective fixed part and monotonicity of volume; it does not require \(\xi\) to be nef. Equations (15) and (17), with \(n=s-2\), give

\[
\frac{k(4s-29)}3\le\frac{55}{54}d.
\tag{20}
\]

Using \(d=6s-c/2\) gives

\[
(12k-55)s+\frac{55}{12}c\le87k.
\tag{21}
\]

For \(k\ge5\), this implies

\[
s\le\frac{87k}{12k-55}\le87,\qquad d\le522.
\]

Hence \(d>8208\) forces \(k\le4\), as asserted.

The universal incidence fourfold

\[
I_\Sigma=\mathbb P_\Sigma(Q|_\Sigma)
\]

is defined using the tautological rank-two quotient on the Grassmannian. Its map to \(T\) is generically finite of degree \(\mu\). On the rank-two evaluation open subset, \(P\) maps to \(I_\Sigma\) by base change from \(Z\dashrightarrow\Sigma\), so that map has generic degree \(r\). Degrees therefore multiply to \(k=r\mu\). This uses the tautological bundle only on the actual evaluation open set, with no global descent assertion.

## The non-uniruled determinant image

There is a further restriction when a smooth projective model of \(\Sigma\) is non-uniruled:

\[
\boxed{
\operatorname{Aut}_{\mathbb C(T)}\mathbb C(I_\Sigma)=1,
\qquad \mu\ne2.
}
\tag{22}
\]

Indeed, choose a smooth projective resolution \(\nu:S\to\Sigma\), and let

\[
J=\mathbb P_S(\nu^*Q),\qquad p:J\longrightarrow S.
\]

The incidence morphism \(g:J\to T\) has generic degree \(\mu\). Each fiber of \(p\) maps isomorphically to the projective line represented by its image in \(\Sigma\). Since \(S\) is non-uniruled and the fibers of \(p\) are rationally connected, \(p\) is a maximal rationally connected quotient. Consequently every \(\sigma\in\operatorname{Bir}(J)\) descends to \(\tau\in\operatorname{Bir}(S)\); the precise descent statement is also [Bandman–Zarhin, Corollary 5.5](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10093&wshow=paper).

If \(g\sigma=g\), then the lines represented by general \(s\) and \(\tau(s)\) agree. Distinct general points of \(S\) represent distinct lines because \(S\to\Sigma\) is birational. Thus \(\tau=1\). The restriction of \(g\) to a general \(p\)-fiber is an isomorphism onto its line, so \(\sigma=1\) as well. This proves the first statement of (22). A degree-two extension of function fields in characteristic zero is Galois with a nontrivial automorphism, proving the second. More generally, an incidence extension of degree greater than one cannot be Galois under this hypothesis.

For \(r=1\), the determinant image is birational to the strict Calabi–Yau threefold \(Z\), hence is non-uniruled. Therefore

\[
r=1\quad\Longrightarrow\quad k=\mu\in\{1,3,4\}.
\tag{23}
\]

Likewise, the remaining configuration \((r,\mu)=(2,2)\) can occur only when \(\Sigma\) is uniruled. This restriction uses the actual family of distinct Grassmannian lines; it is not a claim about arbitrary generically finite maps from a ruled fourfold.

## Remaining requirement

The theorem bounds the degree of another actual generically finite map and gives a numerical bound for its tautological volume relative to \(d\). It does not bound \(d\) itself or the degree \(e\) of the hull. In the remaining cases \(k\le4\), inequality (21) permits unbounded \(s\).

The case \(\mu=1\) makes the hull birational to the incidence \(\mathbb P^1\)-bundle over \(\Sigma\). It does not make \(\Sigma\) smooth, remove the determinant base scheme, or turn the original rational map from \(X\) into a finite morphism. No curve of uniformly bounded \(H\)-degree or fibration of the original source has yet been extracted from this fourfold hull.
