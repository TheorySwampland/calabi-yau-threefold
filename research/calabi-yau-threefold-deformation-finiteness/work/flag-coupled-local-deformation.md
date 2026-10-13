# The complete local deformation image of the integrated flag fiber

Date: 2026-10-14. Status: exact characteristic-zero first-order calculation for the projective fiber at \(t=1\). Every degree-zero global tangent has zero image in the entire local \(T^1\) module of the specified moving germ. This strengthens the previous constant and selected-linear tests, but is not an all-order nonsmoothability result.

## Statement and germ

Let \(Z_1\) be the \(t=1\) fiber of the [closed projective family](flag-coupled-rational-integration.md). At the moving point \(b=1,u=1\), its [exact local chart](flag-coupled-integrated-chart.md) is the localization at the origin of

\[
R=\mathbf Q[z,W,E,v,X]/(f,g),\qquad
f=zW,\qquad g=E(W+vX).
\tag{1}
\]

Here \(z\) is the coordinate denoted \(\zeta\) in that chart. The inverted functions there are \(L=1+z^2vX^2\), \(L+1-v\), and \(1-v\), all units at the point.

**Result.** The restriction of the full degree-zero global deformation tangent of \(Z_1\) to \(T^1_R\), localized or completed at this point, is zero. The calculation allows all quadratic companion corrections to all global equations. No fixed subsystem or prescribed local opening is imposed.

The result concerns the first-order map at this specified fiber. In particular, it is not a statement about all nearby projective strata or about the higher-order map of deformation bases.

## The entire local module

Let \(S=\mathbf Q[z,W,E,v,X]\), and write \(a,b\) for the two conormal-dual generators corresponding to \(f,g\); these letters in this section are module generators, not the original homogeneous coordinates. The complete-intersection formula gives

\[
T^1_R=\operatorname{coker}\left[
\begin{pmatrix}
W&z&0&0&0\\
0&E&W+vX&EX&Ev
\end{pmatrix}:R^5\longrightarrow R^2
\right].
\tag{2}
\]

Put \(B=\mathbf Q[z,E,v,X]\). As a \(B\)-module, the same module \(M\) has generators \(a,b\) and relations

\[
za+Eb=0,\quad EXb=Evb=zvXb=EvXa=0.
\tag{3}
\]

The remaining variable acts by

\[
Wa=0,\qquad Wb=-vXb.
\tag{4}
\]

To derive (3), use the two \(W\)-relations in (2), then use \(f b=0\) to get \(zvXb=0\), and \(g a=0\) to get \(EvXa=0\). Conversely (3)–(4) annihilate both defining equations and every Jacobian column, so they recover (2) exactly.

A useful vector-space normal form is

\[
M\cong
\frac{\mathbf Q[E,v,X]}{(EvX)}a
\oplus_{\mathbf Q}
\frac{\mathbf Q[z,E,v,X]}{(Ev,EX,zvX)}b.
\tag{5}
\]

The direct sum in (5) is not a \(B\)-module splitting: multiplication by \(z\) on the first summand uses \(za=-Eb\). To reduce a monomial with a positive \(z\)-power multiplying \(a\), replace one \(z\) by \(-E\) and move it to the \(b\)-summand; then apply the displayed monomial ideals. The unreduced \(a\)-terms are exactly those without \(z\). This is the normal-form rule used by the global certificate.

The individual annihilators are

\[
\operatorname{Ann}_B(a)=(zv,zX,EvX),\qquad
\operatorname{Ann}_B(b)=(Ev,EX,zvX).
\tag{6}
\]

For example, multiplying \(za=-Eb\) by \(v\) or \(X\) gives the first two generators of the first ideal. The exact sequence

\[
0\longrightarrow B/(zv,zX,EvX)
\xrightarrow{1\mapsto a}M
\longrightarrow B/(E,zvX)\longrightarrow0
\tag{7}
\]

also records the extension between the two supports.

There is a minimal graded resolution

\[
0\longrightarrow B(-3)\oplus B(-4)^2
\longrightarrow B(-1)\oplus B(-2)^2\oplus B(-3)^2
\longrightarrow B^2\longrightarrow M\longrightarrow0.
\tag{8}
\]

Indeed, order the five relation columns as

\[
(z,E),\quad(0,EX),\quad(0,Ev),\quad(0,zvX),\quad(EvX,0).
\]

A free basis of their syzygies is

\[
(0,v,-X,0,0),\quad
(EvX,-Ev,0,0,-z),\quad
(0,-zv,0,E,0).
\]

For completeness, the first component of a general relation forces its first and fifth coefficients to be \(EvXc,-zc\). The second component modulo \(E\) then forces the fourth coefficient to be \(Ed\). Dividing by \(E\), the remaining equation gives the second and third coefficients as \(-Ev c-zv d+v h,-Xh\). This proves spanning and freeness of the three stated syzygies.

Thus \(M\) is Cohen–Macaulay of dimension two and multiplicity seven. Its graded Hilbert series is

\[
2+\frac{7s}{(1-s)^2}.
\tag{9}
\]

The successive graded dimensions are \(2,7,14,21,\ldots\). The maximal-ideal filtration of the local \(S\)-module is the same as its \(B\)-filtration, because (4) sends \(M\) into the square of the \(B\)-maximal ideal. In particular, the constant-and-linear quotient has dimension nine, while the quadratic layer has dimension fourteen.

The full \(S\)-annihilator is

\[
(W,zv,zX,EvX)\cap(W+vX,Ev,EX,zvX).
\tag{10}
\]

It is radical, with precisely the seven singular surfaces of the preceding chart note as support. This local geometry has many deformation directions; the vanishing below is imposed by global compatibility.

## Exact conormal restriction

Retain the original homogeneous names \(p,c,x,y,A,u,T,E,v,b\), and put \(b=1\). For the moment allow any \(t\ne0,-1\), and set

\[
h=(1+t)^{-1},\quad r=t/(1+t),\quad
k=pc+t,\quad \delta=k+1-v,\quad \delta_g=u+1-hv.
\]

Use the following actual global equations on this chart:

\[
\begin{aligned}
G_{cp}&=pc-u+t-rv,\\
G_{cy}&=cy-\delta_gT,\\
G_{cA}&=cA-tcx+r\delta_gT,\\
G_{vx}&=(v-t)x-hpT+A,\\
G_{yE}&=yE.
\end{aligned}
\tag{11}
\]

With \(W=A-tx+ry\), their exact polynomial identities are

\[
cW=G_{cA}+rG_{cy},
\tag{12}
\]

\[
E(\delta W+\delta vx+rvy)
=kG_{yE}+\delta E G_{vx}
+hpE(TG_{cp}-G_{cy}).
\tag{13}
\]

The chart coordinates are \(z=c/k\), \(X=x+ry/\delta\). Thus the left sides of (12) and (13) are respectively \(kf\) and \(\delta g\). If \(\phi\) is a global infinitesimal correction, its intrinsic local class is therefore represented by

\[
\frac{\phi(G_{cA})+r\phi(G_{cy})}{k}\,a
+
\left[
\frac{k}{\delta}\phi(G_{yE})+E\phi(G_{vx})
+\frac{hpE}{\delta}\bigl(T\phi(G_{cp})-\phi(G_{cy})\bigr)
\right]b.
\tag{14}
\]

In particular the eliminated gamma equation \(G_{vx}\) contributes \(E\phi(G_{vx})b\). Omitting this term would give the wrong restriction map already in the linear quotient.

At \(t=1\), the relations of \(M\) make \(L-1=z^2vX^2\), \(p\), and \(T\) act by zero; \(k=L\) acts as one. Multiplying the whole class by the unit \(\delta\), equation (14) reduces exactly to

\[
\boxed{
(2-v)\bigl(\phi(G_{cA})+\tfrac12\phi(G_{cy})\bigr)a
+\bigl(\phi(G_{yE})+(2-v)E\phi(G_{vx})\bigr)b.
}
\tag{15}
\]

This is a full-module identity, with no Taylor truncation. Coefficients in (15) act differently on \(a\) and \(b\). The required substitutions are

| Original coordinate | Action on \(a\) | Action on \(b\) |
| --- | --- | --- |
| \(b\) | \(1\) | \(1\) |
| \(u\) | \(1-v/2\) | \(1-v/2\) |
| \(c\) | \(z\) | \(z\) |
| \(v,d,E\) | \(v,v-v^2,E\) | \(v,v-v^2,E\) |
| \(q\) | \(0\) | \(zv\) |
| \(y\) | \((2-v)vX\) | \(0\) |
| \(x\) | \((1-v/2)X\) | \(X\) |
| \(A\) | \((1-v)(1-v/2)X\) | \((1-v)X\) |

All omitted homogeneous coordinates act by zero. These formulas follow from the inverse coordinate maps in the chart note and (3)–(4), so the finite polynomial normal form (5) computes the exact localized image.

## Exhaustive global calculation

The global quadratic heads, full linear syzygies, degree-zero character groups, and ambient derivations are retained by [flag-coupled-global-stratum-calculation.py](flag-coupled-global-stratum-calculation.py). Specialize the [closed family source](flag-coupled-rational-integration-calculation.py) at \(t=1\). The following procedure computes the restriction without requiring an exploratory presentation.

1. Enumerate every global character for which a degree-zero correction can occur on at least one of the four heads \(cA,cy,vx,yE\) in (15). There are exactly 343 such characters. Every other character has zero image directly from (15).
2. For each character, impose the complete global syzygies to compute \(\operatorname{Hom}(I,R)_0\) in that character, including every companion equation.
3. Apply (15) to a basis and reduce by (5). Ambient derivations have zero image, as the intrinsic conormal formula requires.
4. Record the resulting image rank in the entire module.

Every one of the 343 image ranks is zero. Across these characters, the global Hom dimensions sum to 749, and the quotient tangent dimensions sum to 175; the latter are nonzero in 82 characters. These are totals for the relevant character set, not an asserted dimension for the entire global deformation space. Seven already computed character bases were reused in the successful calculation; the new systems together had 14,010 unknown coefficients.

The [portable certificate](flag-coupled-local-global-image.py) reconstructs the specialized equations and their monomial weights directly from retained source, computes (15), and asserts the zero-image result. Its initialization was compared exactly with the successful computation. When explicitly run, it recomputes all 343 characters, including the seven reused during exploration:

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-local-global-image.py
```

The successful computation was not rerun merely for repackaging. The separate [Macaulay2 certificate](flag-coupled-local-deformation-calculation.m2) was run successfully after correcting a reserved variable name and the coefficient ring of its constant matrices. It checks the complete module presentation, annihilators, Hilbert values, exact conormal identities, and the two additional local smoothings below:

```sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-local-deformation-calculation.m2
```

## Local smoothing and the higher-order gap

Local smoothability persists. Besides the earlier smoothing, for any nonzero parameters \(a_0,b_0\), each of

\[
zW=a_0E,\qquad E(W+vX)=b_0X,
\tag{16}
\]

\[
zW=a_0X,\qquad E(W+vX)=b_0z
\tag{17}
\]

has a smooth integral generic fiber. Eliminating \(E\) in (16), respectively \(X\) in (17), leaves

\[
X(zWv-a_0b_0)+zW^2=0,
\qquad
z(EWv-a_0b_0)+a_0EW=0.
\]

Each polynomial is primitive and linear in the displayed leading variable, with coprime coefficients, hence irreducible. In the first case a critical point would force \(zWv=a_0b_0\), so \(z,W,v\) are units; the \(v\)-derivative then gives \(X=0\), contradicting the equation. The second case has the same argument with \(E,W,v\) units and \(z=0\). Flatness near the central fiber follows from the complete-intersection local flatness criterion: the special equations form a regular sequence. None of these local directions globalizes to first order at \(Z_1\), by the result above.

Zero first-order image alone still cannot exclude smoothing. The local family

\[
zW+\varepsilon^2=0,\qquad
E(W+vX)+\varepsilon^2=0
\tag{18}
\]

is flat near the origin, has zero Kodaira–Spencer class, and has smooth integral fibers for \(\varepsilon\ne0\). Indeed \(z,W\) are units, the second equation makes \(W+vX\) a unit, and elimination gives an open subset of \(\mathbf G_m\times\mathbf A^2\). Even a nonzero quadratic first-order class is compatible with smoothing:

\[
zW+\varepsilon X^2+\varepsilon^2=0,\qquad
E(W+vX)+\varepsilon^2=0.
\tag{19}
\]

For \(\varepsilon\ne0\), eliminate \(E\). The gradient of the remaining hypersurface in \((z,W,v,X)\) is \((W,z,0,2\varepsilon X)\); its vanishing contradicts the constant term \(\varepsilon^2\). Its defining quadratic is irreducible, so the generic fiber is integral as well.

These are local comparisons, not global deformations of \(Z_1\). They explain the logical boundary of the tangent calculation. An all-order condition such as both actual equations belonging to the square of the spatial coordinate ideal after one compatible base-preserving coordinate change would retain a singular section and obstruct smoothing. Membership only to first parameter order, or in the square of an ideal also containing the deformation parameter, does not give that condition. No such all-order global invariant is proved here.

## Secondary continuation

The [secondary local calculation](flag-coupled-secondary-local.md) now controls all second-order global companions whose first tangent lies in the complete four-dimensional zero-character tangent quotient: every such lift is locally trivial at this germ. This uses the four pure squares, six mixed terms and the full first-order restriction already proved here. It does not control other first-order characters or orders three and higher.
