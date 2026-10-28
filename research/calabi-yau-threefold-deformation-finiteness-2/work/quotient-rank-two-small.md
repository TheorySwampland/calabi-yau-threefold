# Rank-two quotient escape through a small wall

Date: 2026-10-28.

Status: a geometric reduction, a quantitative Chern-degree corridor, and negative discriminant escape on the immediately adjacent flop. A companion theorem gives a positive boundedness result when the lifted exceptional curves have bounded degree in the original bounded family and the nontrivial reduced fibers are irreducible. The original sources and their later flop models are kept separate. Arbitrary rank-two quotient boundedness remains open. Independent mathematical review remains pending.

## Scope

Let \(X=Y/G\) be a smooth free quotient of a member \(Y\) of a bounded collection of strict Calabi–Yau threefolds. Write \(\Lambda_X=\operatorname{NS}(X)/\operatorname{tors}\), \(F_X(D)=D^3\), and \(c_X(D)=c_2(X)D\). The retained results supply:

* A uniform bound on \(|G|\), from [finite-cover descent](finite-cover-descent.md).
* Finitely many integral isomorphism types of \((\Lambda_X,F_X,c_X)\), from [quotient numerical data](quotient-numerical-data.md).
* An actual ample integral norm bundle \(L\) with \(0<c_X(L)\le K\), outside the already controlled flat sector, from [quotient cone selection](quotient-cone-selection.md).
* Boundedness for rank-two members having any divisorial contraction, no birational contraction at all, or a small wall with the controlled integral fold, from [contraction wall transport](contraction-wall-transport.md).

Here \(\eta(X)\) is the minimum cube of an integral nef and big line bundle. A uniform bound on \(\eta\) gives algebraic boundedness by the retained Martinelli–Schreieder–Tasin input. None of the preceding statements bounds the cubic types of every smooth flop model of \(X\) or of \(Y\).

The remaining sequence, if it exists, can therefore be chosen with \(\rho(X_i)=2\), one fixed marked integral datum \((\Lambda,F,c)\), and \(\eta(X_i)\to\infty\), with no divisorial wall on \(X_i\). Passing to a subsequence, choose an integral basis \((u,v)\) with \(v\) primitive in \(\ker c\) and \(c(u)=c_0>0\). The norm bundles have the form

\[
L_i=k u+t_i v,\qquad k\in\mathbf Z_{>0},\qquad kc_0\le K,\qquad t_i\longrightarrow+\infty.
\tag{1}
\]

The orientation of \(v\) and the integer \(k\) are fixed after taking a subsequence. Since \(F(L_i)\to\infty\), the fixed polynomial

\[
f(t)=F(ku+tv)
\tag{2}
\]

is positive for all sufficiently large \(t\). This is a statement about the fixed source cubic. It does not assert that \(v\) is nef or movable on any particular \(X_i\).

## A Chern-zero movable class

The following elementary consequence of the retained Chern budget is useful precisely because it detects that missing cone membership.

**Lemma 1.** On a smooth projective threefold \(X\) with \(K_X\simeq\mathcal O_X\), the second-Chern functional is nonnegative on \(\overline{\operatorname{Mov}}(X)\). Moreover,

\[
\overline{\operatorname{Mov}}(X)\cap\ker c_X
=\operatorname{Nef}(X)\cap\ker c_X.
\tag{3}
\]

**Proof.** For a rational big movable divisor \(D\), run \(D\)-directed smooth flops to a nef model. The flop formula and nef Chern nonnegativity give \(c_X(D)\ge0\). Approximation gives this inequality on the closed movable cone.

Suppose \(v\) lies in that cone, \(c_X(v)=0\), and \(v\) is not nef. Choose an ample integral \(H\). Every \(H+tv\), \(t\ge0\), is big and movable, and this line eventually leaves the nef cone. Local rational polyhedrality in the big cone supplies a contracted extremal ray at the first boundary that is negative just after the crossing. The corresponding step is small: a negative divisorial step would give a fixed divisorial component of a nearby big movable class. Its primitive contracted-ray functional \(\ell\) is positive on \(H\) and satisfies \(\ell(v)<0\). If \(S>0\) is the positive integral local first moment, the transported Chern functional satisfies

\[
c_{X^+}(v^+)=c_X(v)+2S\ell(v)<0.
\]

But a small modification preserves the closed movable cone, contradicting its Chern nonnegativity on \(X^+\). The reverse inclusion in (3) is immediate. This argument applies to real \(v\) as well, since the crossed big face has an integral contracted-ray covector. \(\square\)

The input and positivity calculation are retained from the predecessor's [Chern budget, §Flop calculation](../../calabi-yau-threefold-deformation-finiteness/work/general-polarization-reduction.md#flop-calculation), and from [Wilson, §1, equation (1)](https://arxiv.org/pdf/1706.01268v8). Local rational polyhedrality at the first big nef face is [Kawamata, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006). Only these local formulas and directed termination are used; the later withdrawn unrestricted boundedness extension in the predecessor note is not used.

Thus, in the unattained part of (1), the rational direction \(v\) is outside \(\overline{\operatorname{Mov}}(X_i)\), not merely outside the nef cone. When \(v\) is actually nef, the rational semiample/fibered or Chern-zero contraction alternatives are the retained alternatives in [quotient cone selection](quotient-cone-selection.md#rational-escape-in-rank-two). No such attainment is inferred from the marked convergence in (1).

## A finite movable corridor

Fix one \(X_i\), omit its subscript, and assume that \(t_i\) is large enough that \(f(t)>0\) for every \(t\ge t_i\). Assume also that \(v\) is not nef and that \(X\) has no divisorial contraction. Set

\[
D_t=ku+tv,\qquad h=c_X(D_t)=kc_0.
\tag{4}
\]

**Theorem 2.** There are rational numbers \(t_i<t_0<T<\infty\) with the following properties.

* \(D_{t_0}\) supports a small contraction of \(X\).
* The segment \(t_0<t<T\) crosses finitely many small-flop chambers.
* On a final smooth flop model, \(D_T\) is nef and big and supports a divisorial contraction. In particular, the movable boundary reached in this direction is rational and big.
* If the crossed walls occur at \(t_j\), with primitive integral contracted-ray covectors \(\ell_j\), and \(\ell_j(v)=-b_j\), then \(b_j\ge1\). Writing \(S_j>0\) for their integral local first moments gives

\[
0\le c_{X_t}(D_t)
=h-2\sum_{t_j<t}S_jb_j(t-t_j)
\qquad(t_0<t\le T),
\tag{5}
\]

where at a wall either adjacent model gives the same value. In particular,

\[
\boxed{T-t_0\le\frac{h}{2S_0b_0}\le\frac K2.}
\tag{6}
\]

**Proof.** Lemma 1 shows that \(v\) is outside the closed movable cone. Since that cone is closed and convex and contains \(D_{t_i}\) in its interior, the ray \(D_t\) exits it at a finite parameter \(T\).

For any rational big movable \(D\), directed flop transport gives

\[
\operatorname{vol}(D)\ge F_X(D).
\tag{7}
\]

The same inequality follows for every closed movable real class by approximation and continuity of volume. Thus \(D_T\) is big, since \(F_X(D_T)>0\). The segment from \(D_{t_i}\) to \(D_T\) lies in the big cone. Kawamata's local finiteness theorem and movable-boundary description give a finite sequence of rational nef chambers along it and a divisorial final boundary. More precisely, [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/alg-geom/9701006) say that the chamber decomposition is locally finite in the big cone and that big movable boundary faces are divisorial faces of marked minimal models. Smooth threefold flops preserve smoothness. The first boundary on \(X\) is therefore rational and big, and it is small because \(X\) has no divisorial contraction.

At a crossed wall, \(\ell_j(D_{t_j})=0\), and the affine line passes from its positive to its negative side. Consequently \(\ell_j(v)=-b_j<0\), with \(b_j\) an integer, and

\[
\ell_j(D_t)=-b_j(t-t_j).
\]

The local Chern formula is \(c_{j+1}=c_j+2S_j\ell_j\). Summing it proves the equality in (5), while the class is nef on the indicated chamber, giving the inequality. Retaining just the first positive term and taking \(t=T\) gives (6). \(\square\)

Theorem 2 is a bound on the affine length of the movable region after the first small wall. It does not bound the location \(t_0\), the number of walls uniformly over the sequence, the integers \(b_j\), or the primitive support cubes. The divisor class at the final wall is rational because the wall is big; no general rationality assertion about nef boundary rays is being used.

## The integral obstruction in the corridor

For the first wall, write

\[
\ell_0(u)=a,\qquad\ell_0(v)=-b,\qquad\gcd(a,b)=1,\qquad b>0.
\]

Its primitive positive support is

\[
P=bu+av,\qquad t_0=\frac{ka}{b},\qquad
c_X(P)=bc_0,\qquad P^3=\left(\frac bk\right)^3f(t_0).
\tag{8}
\]

Thus the bounded degree \(c_X(L_i)=kc_0\) does not bound the degree of the primitive wall support. Equation (6) becomes

\[
T-t_0\le\frac{kc_0}{2Sb}.
\tag{9}
\]

A thinner interval is compatible with a larger primitive denominator \(b\), larger local first moment \(S\), or both. This is why applying an integral directed-flop budget to arbitrary real points of the segment is invalid.

There is a useful conditional distinction. If an **actual integral big movable** class \(D\) of bounded source Chern degree crosses this wall in a directed program, then \(-\ell_0(D)\) is a positive integer. Hence the retained flop budget gives

\[
S\le\frac{c_X(D)}2,
\qquad
T_{\mathrm{loc}}=\sum_d n_d d^3\le S^3.
\tag{10}
\]

The norm bundle in (1) is ample before the wall. It does not supply that crossing class. A thin rational interval can miss every integral class in a prescribed finite collection of Chern-degree rows. Equation (9) gives an upper bound on its width and therefore does not supply the needed lattice point.

## Negative adjacent discriminant

The companion [rank-two flop arithmetic, Theorem A](rank-two-flop-arithmetic.md#result) proves a general selector: finite source integral binary cubic types and a bound on the absolute value of the **adjacent discriminant** already bound the primitive small-wall cube. No fold, Chern-cost bound, or finite list of marked adjacent polynomials is needed. Its proof uses integral binary covariants, their resultant, and finiteness of integral points on nonsingular Mordell equations. In particular, finite source and adjacent integral cubic types suffice.

In the particular Chern-null escape of (1), one can say more by an elementary asymptotic argument. The first adjacent discriminant tends to negative infinity, with a quadratic bound in the supporting cube.

**Theorem 3.** Under the escaping sequence (1) and the hypotheses of Theorem 2, let \(P_i\) support the first small contraction toward \(v\), and let \(X_i^+\) be its flop. Put \(p_i=F(P_i)\), and write \(F_i^+=F-T_i\ell_i^3\), with \(T_i\ge1\) the integral local cubic moment. For all sufficiently large \(i\),

\[
\boxed{\Delta(F_i^+)\le\Delta(F)-\frac12T_i^2p_i^2
\le\Delta(F)-\frac12\eta(X_i)^2.}
\tag{11}
\]

In particular, \(\Delta(F_i^+)\to-\infty\) on the immediately adjacent model.

**Proof.** In the basis \((u,v)\), write

\[
F(x,y)=A x^3+3B x^2y+3Cxy^2+D y^3,
\qquad g(s)=F(1,s).
\]

Let \(R_F\) be the integral cubic covariant normalized in [the arithmetic note, equations (4)–(9)](rank-two-flop-arithmetic.md#integral-binary-covariant). If \(P_i=b_i u+a_i v\) is as in (8), then \(b_i\ge1\), \(s_i=a_i/b_i\to+\infty\), and

\[
\frac{|R_F(P_i)|}{F(P_i)^2}
=\frac{|R_F(1,s_i)|}{b_i^3g(s_i)^2}.
\tag{12}
\]

The polynomial \(g\) has positive leading coefficient and degree at least one, since \(F(L_i)\to\infty\). If its degree is three or two, the numerator in (12) has degree at most three, so the quotient tends to zero uniformly in \(b_i\ge1\). If its degree is one, then \(D=C=0\), \(B\ne0\), and the displayed covariant is \(R_F(x,y)=2B^3x^3\). The quotient again tends to zero. Therefore

\[
|R_F(P_i)|\le\frac14p_i^2
\]

for large \(i\). In a unimodular basis starting with \(P_i\), the exact discriminant formula is

\[
\Delta(F_i^+)-\Delta(F)=2T_i r_i-T_i^2p_i^2,
\qquad r_i=\pm R_F(P_i).
\]

Since \(T_i\ge1\), this is at most \(-T_i^2p_i^2/2\). Finally \(P_i\) is an actual integral nef-big class on \(X_i\), so \(p_i\ge\eta(X_i)\). \(\square\)

This theorem rules out any uniformly bounded-discriminant return across the first wall in an unbounded Chern-null sequence. It does not say that such negative discriminants cannot occur on smooth Calabi–Yau flop models.

## The cover after the flop

The companion [free cover and small flop](free-cover-small-flop.md) follows the actual étale action. A small contraction downstairs lifts to a free étale cover of its target; the flop base-changes, giving a free cover \(Y^+\to X^+\) of the same degree \(n\). The local exceptional trees and flop germs are repeated \(n\) times. Thus passing to the cover does not remove the small-flop sector.

There is an exact numerical version. Let \(K=\Lambda_Y^G\) be the saturated rank-two invariant lattice and \(I=p^*\Lambda_X\). Then \(nK\subset I\subset K\). If \(d=[K:I]\), the two cubics satisfy

\[
F_K\circ p^*=nF_X,
\qquad
d^6\Delta(F_K)=n^4\Delta(F_X).
\tag{13}
\]

The same lattices, index and formula hold after the flop. The uniformly bounded covering degree bounds the index \(d\), so negative adjacent discriminant escape downstairs is equivalent to negative escape of the restricted integral cubic on the upstairs invariant plane. It is not a statement that the full cubic of \(Y^+\) is one of the original bounded source types.

The cover note also proves a positive criterion using the original bounded polarized family. Suppose every nontrivial reduced fiber of the selected small contraction is one smooth rational curve. A uniform bound on the lifted curves' degrees against the chosen bounded source polarizations gives finitely many simultaneous source-and-flop integral tensor pairs. For local lengths \(1,\ldots,6\), [Bryan–Katz–Leung, Definition 1.4, Proposition 2.3 and Lemma 2.8](https://arxiv.org/pdf/math/9911056v1) realize the local curve counts as multiplicities of canonical thickened curves in Hilbert schemes. Bounded degree puts these schemes in finitely many relative Hilbert schemes, whose isolated fiber lengths are uniformly bounded. Finite-type curve tuples retain finitely many joint curve-class data, and the exact cubic/Chern flop formulas give the adjacent tensors. Borel's finite-subgroup theorem and the integral norm sandwich then give finitely many adjacent quotient cubic types. The arithmetic selector bounds \(\eta(X)\) in this sector. No bounded family of all flop models or simultaneous flop construction is assumed.

Consequently an unbounded sequence whose first contractions have irreducible reduced fibers must have actual exceptional-curve degree tending to infinity on the **original bounded covers**. Equivalently, the norm bundle \(L_i\) must have unbounded degree on some exceptional curve downstairs, since its degree is the sum of the chosen \(H_i\)-degrees on all lifts. Neither bounded group order nor repeated local trees controls that degree. General reducible fibers remain outside this Hilbert-multiplicity argument.

This necessary degree escape concerns ordinary quotient models as well as fixed markings. One may first replace \(G\) by any conjugate under an **actual** automorphism of \(Y\), and then choose any small contraction of the resulting quotient with irreducible reduced fibers. The quotient is still isomorphic to \(X\), so a uniform degree bound for any such choices would invoke the same boundedness theorem. In an unbounded sequence, even the minimum degree over those choices must therefore escape. Arbitrary arithmetic changes of the invariant lattice are not included in that minimization.

## Remaining escape

An unbounded quotient sequence in the unattained sector must approach one fixed rational Chern-null direction while that direction lies outside the movable cone on every selected source. It must cross a small wall whose primitive supporting cube diverges; the immediately adjacent restricted cubic has discriminant tending to negative infinity by (11). It must then reach a divisorial wall on a later smooth model inside the short affine interval (6). For irreducible reduced fibers, this also forces unbounded curve degree in the original bounded source family.

The finite numerical-data theorem applies to the original quotients. It does not apply to all later models merely because their covers arose by flops. The current formulas supply neither a bound on the first exceptional-curve degree nor a reason that the adjacent discriminant must stay bounded. Those are concrete remaining geometric questions; no cone conjecture or automatic nef attainment has been substituted for them.
