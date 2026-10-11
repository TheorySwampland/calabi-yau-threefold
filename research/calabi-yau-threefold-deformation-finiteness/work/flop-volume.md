# A complete flop orbit with an ample-volume bound

Date: 2026-10-12. Status: an explicit test case and a bounded class of variants are solved by the calculations below; the unrestricted research question remains open. The cone and volume calculations are deductions from the projective-bundle construction. No cone conjecture is assumed.

## Result

For the 16-curve example in [Fibered boundary](fibered-boundary.md#explicit-flop-obstruction), the complete collection of smooth projective Calabi–Yau threefolds birational to the chosen general threefold consists of exactly two isomorphism classes, represented by \(X\) and its transpose resolution \(X'\). Their smallest ample cubes are

\[
\delta(X)=17,\qquad \delta(X')=341.
\]

Both models have a big movable integral divisor of volume \(5\), and no such divisor has smaller positive volume. Thus the distinction between bounded movable volume and bounded ample volume is already substantial in this elementary example, but its entire flop orbit is finite.

More generally, consider the same two-column construction over a smooth Picard-number-one Fano fourfold \(V\), with primitive ample generator \(H\), index \(r\), and column degrees \(aH,bH\), where \(1\leq a\leq b\) and \(a+b=r\). Under the smoothness and transversality conditions specified below, its entire absolute smooth projective birational saturation has

\[
\boxed{\delta\leq341.}
\]

The bound is attained by the original \(V=\mathbb P^4,(a,b)=(1,4)\) transpose model. Consequently this mechanism cannot generate an unbounded sequence of minimum ample cubes. Its entire admissible subclass, including all smooth projective birational models, has finitely many of the deformation classes in the input problem, by the [bounded-volume lemma](numerical-route.md#bounded-volume-lemma).

## Projective-bundle geometry

Write \(h=H_1\) and \(H=H_2\) for the integral generators on

\[
X=\{s_0\ell_0+s_1\ell_1=s_0q_0+s_1q_1=0\}
\subset\mathbb P^1\times\mathbb P^4.
\]

The transpose resolution is the zero locus of two sections of the tautological bundle on

\[
P=\mathbb P_{\mathbb P^4}\bigl(\mathcal O(1)\oplus\mathcal O(4)\bigr),
\]

using the convention that \(\mathbb P(E)\) parametrizes one-dimensional quotients of \(E\). Set \(\xi=c_1(\mathcal O_P(1))\). Its equations are

\[
u\ell_0+vq_0=u\ell_1+vq_1=0,
\qquad [u]=\xi-H,\quad[v]=\xi-4H.
\]

Here and below the same letter \(H\) denotes its restriction to \(X'\); write \(h'\) for the strict transform of \(h\). The divisor

\[
E=\{v=0\}\cap X'\simeq\{\ell_0=\ell_1=0\}\simeq\mathbb P^2
\]

maps to the indicated plane in \(\mathbb P^4\) and has class \(\xi-4H\). The rational pencil \([\ell_0:\ell_1]\) on \(X'\) has fixed divisor \(E\) and, after removing it, gives the original \(\mathbb P^1\) pencil. Therefore

\[
h'=H-E=5H-\xi,
\qquad R:=\xi-H=4H-h'.
\]

Twisting the bundle by \(\mathcal O(-1)\) identifies \(R\) with the tautological class on \(\mathbb P(\mathcal O\oplus\mathcal O(3))\). It is globally generated: its sections include \(u\) and \(v\) times all cubic monomials in the base coordinates. The associated contraction recovers the base point from its cubic Veronese coordinates whenever \(v\ne0\); it contracts precisely the section \(v=0\) of \(P\) to the cone vertex. Its restriction to \(X'\) therefore contracts \(E\simeq\mathbb P^2\) to a point and is an isomorphism off \(E\). In particular, this is a divisorial contraction, not another flop. On \(E\), one has \(\xi|_E=H|_E\), so

\[
N_{E/X'}\simeq\mathcal O_{\mathbb P^2}(-3).
\]

This projective-bundle description is the Type 1 construction of [Brodie–Constantin–Lukas–Ruehle, Theorem 4.4](https://arxiv.org/html/2112.12106v2#S4.SS2); the cone and minimum-volume deductions here are worked out directly.

## Cone and full orbit

On \(X\), both \(h,H\) are nef. The first defines the K3 fibration and the second contracts the 16 curves to the nodal quintic. They are distinct boundary rays of the two-dimensional nef cone, hence

\[
\operatorname{Nef}(X)=\mathbb R_{\geq0}h+\mathbb R_{\geq0}H.
\]

On \(X'\), \(H\) contracts the 16 flopped curves, while \(R\) contracts \(E\). Both are nef and not ample, and are independent. Consequently

\[
\operatorname{Nef}(X')=\mathbb R_{\geq0}H+\mathbb R_{\geq0}R.
\]

In each model, the only extremal small contraction is the one defined by \(H\). The other contraction is fiber type on \(X\), and divisorial on \(X'\). Flopping the \(H\)-contraction exchanges the two models. The 16 exceptional curves are numerically proportional, so a projective extremal contraction cannot select an arbitrary proper subset of them. Analytic choices of small resolutions at individual nodes do not supply additional projective models.

Any birational map between projective terminal minimal models factors into projective extremal flops; see [Kawamata, *Flops connect minimal models*, Theorem 1](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-16.pdf). Starting from \(X\), every step in such a factorization is therefore forced to alternate between \(X\) and \(X'\), up to isomorphism. Thus there are at most two smooth projective birational models. They are distinct, either by the rational-isotropy obstruction already proved in the fibered-boundary note or by the unequal minimum ample cubes computed below. This proves the asserted exact count.

Under strict transform, the closed movable cone is the union of the two nef chambers:

\[
\overline{\operatorname{Mov}}(X)
=\operatorname{Cone}(h,H)\cup\operatorname{Cone}(H,4H-h)
=\operatorname{Cone}(h,4H-h).
\]

For the inclusion needed here, a big movable divisor admits a directed flop sequence making it nef; the preceding orbit calculation restricts the resulting chamber to these two. The non-big boundary follows by closure.

## Exact ample minimum

The original cubic and its flop transform are

\[
F_X(x,y)=12xy^2+5y^3,
\qquad
F_{X'}(x,y)=-16x^3+12xy^2+5y^3.
\]

An integral ample class on \(X\) is \(xh+yH\) with integers \(x,y\geq1\). All coefficients in \(F_X\) are positive on that region, so the unique minimum occurs at \(h+H\), with cube \(17\).

The classes \(H,R\) are also an integral basis, because \(R=4H-h'\). Hence every integral ample class on \(X'\) is uniquely \(pH+qR\), with integers \(p,q\geq1\). Substituting \((x,y)=(-q,p+4q)\) gives

\[
(pH+qR)^3
=5p^3+48p^2q+144pq^2+144q^3.
\]

This polynomial is strictly increasing in each positive variable. Its minimum is attained at \(H+R=-h'+5H\), and equals \(341\). The calculation also gives \(R^3=144>0\), consistent with its divisorial contraction.

The integral divisor \(H\) is nef and big on both models, with volume \(5\). On the \(X\) chamber, every big integral nef class has \(y\geq1\) and cube at least \(5\). On the \(X'\) chamber, an integral nef class has \(p,q\geq0\); when \(p\geq1\) its cube is at least \(5\), and when \(p=0,q\geq1\) its cube is at least \(144\). Since every big movable integral class is nef on one of these two models and section spaces are invariant under strict transform, the minimum positive big-movable volume is exactly \(5\).

There are two useful quantitative gaps:

\[
\frac{\delta(X')}{\delta(X)}=\frac{341}{17},
\qquad
\frac{\delta(X')}{\min\operatorname{vol}(\text{big movable integral divisor})}
=\frac{341}{5}.
\]

One must also distinguish the volume of a non-nef divisor from its intersection cube. The strict transform \(D'=h'+H\) of the minimum ample class on \(X\) is big and movable. Its section-theoretic volume remains \(17\), whereas

\[
(D')^3=-16+12+5=1.
\]

There is no contradiction: the equality of volume and top intersection for nef divisors does not apply to \(D'\), which has negative degree on the flopped curves.

## Fano-fourfold variant

Let \(V\) be a smooth Fano fourfold with \(\operatorname{Pic}(V)=\mathbb ZH\), \(H\) ample, \(-K_V=rH\), and \(d=H^4\). Let \(1\leq a\leq b\) satisfy \(a+b=r\), and set

\[
X=\{s_0f_0+s_1f_1=s_0g_0+s_1g_1=0\}\subset\mathbb P^1\times V,
\]

where \(f_i\in H^0(V,aH)\) and \(g_i\in H^0(V,bH)\). Impose the following admissibility conditions: the successive complete intersections used for Lefschetz are smooth, \(X\) is smooth, and the common zero set of \(f_0,f_1,g_0,g_1\) is finite and transverse. These conditions ensure the usual projective ordinary flop construction. They are not asserted automatically for every fundamental Fano polarization.

Adjunction and Lefschetz give the strict Calabi–Yau conditions and the integral Picard basis \(h,H\); in particular \(\rho(X)=\rho(X')=2\), since the flop identifies the Picard groups. The number of ordinary nodes is

\[
N=a^2b^2d.
\]

The transpose model lies in \(\mathbb P_V(\mathcal O(aH)\oplus\mathcal O(bH))\), is cut by two tautological divisors \(\xi\), and is smooth by the local ordinary-node model and its identification with \(X\) off the exceptional curves. The same fixed-divisor argument gives

\[
\xi=rH-h',\qquad J=\xi-aH=bH-h'.
\]

The two nef cones are

\[
\operatorname{Nef}(X)=\operatorname{Cone}(h,H),
\qquad
\operatorname{Nef}(X')=\operatorname{Cone}(H,J).
\]

Indeed \(J\) is the nef tautological class of \(\mathbb P(\mathcal O\oplus\mathcal O((b-a)H))\), and is trivial on the surface \(\{v=0,f_0=f_1=0\}\subset X'\). No global-generation assertion for \(H\) is needed: when \(b>a\), a sufficiently high multiple of \(J\) is globally generated, using \(u^m\) and \(v^m H^0(V,m(b-a)H)\). Its cube is positive, and its contraction collapses that surface, so the boundary is divisorial. When \(a=b\), the bundle is a product and \(J\) gives the second K3 fibration. Thus the same full-orbit argument again leaves at most the two models \(X,X'\).

The cubics, with \(h,h'\) identified by strict transform, are

\[
F_X(x,y)=d(3abxy^2+ry^3),
\qquad
F_{X'}(x,y)=d(-a^2b^2x^3+3abxy^2+ry^3).
\]

In the ample basis \(pH+qJ\), the latter becomes

\[
d\bigl(rp^3+3b^2p^2q+3b^2(b-a)pq^2+b^2(b-a)^2q^3\bigr).
\]

Every integral ample class has \(p,q\geq1\), so

\[
\delta(X)=d(r+3ab),
\qquad
\boxed{\delta(X')=d\left[r+b^2\bigl((b-a)^2+3(b-a)+3\bigr)\right].}
\]

Both minima are realized by the sum of the displayed primitive nef generators. If \(a<b\), their difference is

\[
\delta(X')-\delta(X)
=db(b-a)\bigl[b(b-a)+3b+3\bigr]>0,
\]

so the full orbit has exactly two isomorphism classes in this case. If \(a=b\), no assertion that the two models are isomorphic is needed; they have the same complete-intersection type and belong to the same deformation family.

The minimum positive big-movable volume is \(rd\). To see the only additional case in the second chamber, when \(p=0,q>0\) and \(b>a\), its cube is at least \(db^2(b-a)^2\geq dr\): here \(b^2(b-a)^2\geq b^2\geq2b-1\geq a+b\). In the balanced case \(J^3=0\), so those classes are not big.

## Uniform bound

The index satisfies \(r\leq5\). One direct proof uses the degree-four Hilbert polynomial \(\chi(V,\mathcal O_V(tH))\). For \(t=-1,\ldots,-(r-1)\), Kodaira vanishing applies because \(tH=K_V+(r+t)H\), and the negative ample line bundle has no global sections. These \(r-1\) distinct integers are roots of a nonzero degree-four polynomial, proving the bound.

For a smooth Picard-number-one Fano fourfold, Hwang's degree theorem gives

\[
(-K_V)^4=r^4d\leq625.
\]

The original result is [Hwang, *On the degrees of Fano four-folds of Picard number 1*, J. reine angew. Math. 556 (2003), 225–235](https://doi.org/10.1515/crll.2003.023). Its exact scope is also stated by the author on p. 599 of [*On the multiplicities of pluri-anti-canonical divisors and the degrees of Fano manifolds*](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2003/0007/0004/AJM-2003-0007-0004-a009.pdf): after formulating the degree inequality for Fano manifolds of Picard number one, he states that it was proved in dimension four in the first paper. The nearby tangent-bundle semistability condition concerns a separate multiplicity conjecture and is not a hypothesis of this fourfold degree bound.

There are only six unordered positive pairs \(a+b\leq5\). The preceding formulas give:

| \((a,b)\) | \(r\) | \(d\leq\lfloor625/r^4\rfloor\) | \(\delta(X)/d\) | \(\delta(X')/d\) | Bound on \(\delta(X')\) |
|---|---:|---:|---:|---:|---:|
| \((1,1)\) | 2 | 39 | 5 | 5 | 195 |
| \((1,2)\) | 3 | 7 | 9 | 31 | 217 |
| \((1,3)\) | 4 | 2 | 13 | 121 | 242 |
| \((2,2)\) | 4 | 2 | 16 | 16 | 32 |
| \((1,4)\) | 5 | 1 | 17 | 341 | **341** |
| \((2,3)\) | 5 | 1 | 23 | 68 | 68 |

Some numerical bounds in the table need not be attained by a Fano fourfold; this only makes them more conservative. Since \(\delta(X)\leq\delta(X')\), the uniform \(341\) bound covers every model in every admissible full flop orbit. It also bounds the ratios \(\delta(X')/\delta(X)\leq341/17\) and \(\delta(X')/(rd)\leq341/5\), as the six formulas show.

In particular, the second \(\mathbb P^4\) example \((a,b)=(2,3)\) flops 36 curves, has minimum ample cubes \(23\) and \(68\), and has no third smooth projective model. Increasing the number of ordinary curves from 16 to 36 therefore does not increase the minimum ample cube in this pair of examples.

## Consequence for the next step

The 16-curve example proves that absolute flops can leave the deformation saturation of the fibered locus, but its complete absolute flop orbit and this natural Fano variant are explicitly bounded. This eliminates the proposed two-column Picard-rank-two construction as a source of an unbounded sequence. A mechanism for unbounded ample minima would have to leave this template, for example by introducing additional movable chambers, higher Picard rank, a non-Fano ambient base, or singular ambient data; none of those possibilities is settled here.

The cubic substitutions and the six volume formulas were checked with symbolic expansion using uv and SymPy. The cone argument, the orbit count, and the minima rely on the geometric proofs above rather than on a bounded numerical search.
