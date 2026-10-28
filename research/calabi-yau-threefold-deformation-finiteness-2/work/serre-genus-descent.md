# Genus descent for primitive Serre curves

Date: 2026-10-28. Status: complete arguments at the stated scope, awaiting independent review. No uniform genus bound or universal descent is proved.

## Result

Let \(X\) belong to the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X)=1\), and let \(H\) be an ample generator modulo torsion. Put \(d=H^3\). The [universal Serre construction](serre-curve-existence.md) gives stable rank-two bundles \(E_m\) with determinant \(H\), a unique section, and a primitive-subcanonical lci ribbon \(C_m\) satisfying

\[
c_2(E_m)=2m^2H^2,\qquad HC_m=2m^2d,\qquad p_a(C_m)=m^2d+1.
\tag{1}
\]

This note tests operations intended to decrease that genus. It obtains a genuine conditional descent through a suitable torsion-free boundary, but also gives obstructions to the immediate alternatives:

* Codimension-two kernel modifications increase the second Chern class, and cannot be inverted inside torsion-free extensions of a bundle.
* A determinant-restoring divisorial modification cannot transfer the original section to a stable target by multiplication. For \(E_m\), this excludes every such modification along an integral divisor in \(|2aH|\) when \(1\le a\le2m-2\).
* A proper complete-intersection link from \(C_m\) cannot lower its degree. The equality link preserves the ribbon family, so an entire chain with nonincreasing degree cannot escape to lower degree.
* A stable determinant-\(H\) bundle whose numerical K-class is an integral combination of line bundles has section genus at least \(1+d/2\).
* A smooth Picard-rank-one surface section admits no line-bundle quotient of the restriction of such a stable bundle.

An explicit family of the ribbons has dimension at least \(2(2m-1)m^2d-1\) at fixed Chern data. The symmetric Calabi–Yau obstruction theory therefore cannot be read as a finiteness theorem for these bundles.

## The low-degree ideal of the ribbon

Use the notation of the construction: \(Z=(s_0=s_1=0)\) is a smooth complete intersection of two members of \(|mH|\), and \(q_1,q_2\) are sections of \((3m-1)H\) without a common zero on \(Z\). The conormal quotient defining \(C_m\) is

\[
I_Z/I_Z^2\simeq\mathcal O_Z(-mH)^{\oplus2}
\xrightarrow{(q_1,q_2)}\mathcal O_Z((2m-1)H).
\]

Its kernel is \(\mathcal O_Z((1-4m)H)\), by determinants. Consequently

\[
0\longrightarrow I_Z^2\longrightarrow I_{C_m}
\longrightarrow\mathcal O_Z((1-4m)H)\longrightarrow0.
\tag{2}
\]

The square of a codimension-two complete-intersection ideal has resolution

\[
0\longrightarrow\mathcal O_X(-3mH)^{\oplus2}
\longrightarrow\mathcal O_X(-2mH)^{\oplus3}
\longrightarrow I_Z^2\longrightarrow0.
\tag{3}
\]

For any line bundle of nonzero numerical degree on this strict rank-one threefold, the first and second cohomology vanish by Kodaira vanishing and Serre duality. The same is true at degree zero for \(\mathcal O_X\). Equations (2)–(3), and negativity on the smooth curve \(Z\), give

\[
H^0(X,I_{C_m}(kH))=0\quad(k<2m),
\qquad
H^0(X,I_{C_m}(2mH))=
\langle s_0^2,s_0s_1,s_1^2\rangle.
\tag{4}
\]

For the second assertion the quotient in (2) has twist \((1-2m)H|_Z\), hence no sections, and (3) gives exactly three independent quadratic products. There is no polynomial relation between those three products: the ratio of two general members of the ample pencil is nonconstant.

The Serre sequence for the unique section \(s\) of \(E_m\) is

\[
0\longrightarrow\mathcal O_X\xrightarrow{s}E_m
\longrightarrow I_{C_m}(H)\longrightarrow0.
\]

Therefore

\[
H^0(X,E_m(aH))=H^0(X,aH)\,s
\quad(0\le a\le2m-2),
\tag{5}
\]

while

\[
h^0(X,E_m((2m-1)H))=h^0(X,(2m-1)H)+3.
\tag{6}
\]

These are statements about actual section spaces, rather than only Euler characteristics.

## Complete-intersection linkage

Suppose \(C_m\) is properly linked to a residual locally Cohen–Macaulay curve \(R\) inside a complete intersection of divisors in \(|aH|\) and \(|bH|\). Equation (4) forces \(a,b\ge2m\), and the cycle relation gives

\[
HR=(ab-2m^2)d\ge2m^2d=HC_m.
\tag{7}
\]

Equality requires \(a=b=2m\). In this case the two linking equations are constant binary quadratic forms in \(s_0,s_1\). Properness means that these quadratic forms have no common factor.

Here the equality link stays within the same ribbon construction. Locally along \(Z\), write its normal coordinates as \(x,y\). The normal algebra of the linking complete intersection is

\[
A=\mathbf C[x,y]/(P,Q),
\]

with Hilbert function \((1,2,1)\). Multiplication \(A_1\otimes A_1\to A_2\) is a nondegenerate symmetric pairing, because this length-four complete intersection is Gorenstein. The original ribbon quotient has length two and kills one linear direction \(\ell\subset A_1\), together with the socle. Its residual kills the line orthogonal to \(\ell\) under this pairing, together with the same socle. The orthogonal-line operation is an invertible projective linear transformation of the normal direction.

The quadratic forms \(P,Q\) have constant coefficients globally, and both normal coordinates are sections of the same line bundle. Thus this transformation changes \((q_1,q_2)|_Z\) by a fixed invertible linear transformation. The transformed pair still has no common zero. Its residual is another ribbon of the form (2), with the same \(m,Z\), and conormal \(\mathcal O_Z((2m-1)H)\).

It follows inductively that a chain of proper complete-intersection links whose \(H\)-degree never increases, starting from \(C_m\), cannot reach lower degree: every step must be an equality step of this form. This does not rule out a chain that first raises degree and later lowers it, or a liaison that does not use these complete intersections.

There is a separate restriction on a direct link between two primitive-subcanonical curves. If \(C,R\) are linked in type \((aH,bH)\), liaison duality gives

\[
p_a(R)-p_a(C)=\frac{a+b}{2}(HR-HC).
\tag{8}
\]

For completeness, use \(I_{C/Y}\simeq\omega_R\otimes\omega_Y^{-1}\), where \(Y\) is the linking curve and \(\omega_Y=(a+b)H|_Y\), in the sequence \(0\to I_{C/Y}\to\mathcal O_Y\to\mathcal O_C\to0\). Riemann–Roch and Serre duality on the Gorenstein curves give (8). If both dualizing bundles are the restriction of \(H\), then \(p_a(R)-p_a(C)=(HR-HC)/2\). Since \(a+b\ge2\), equation (8) forces

\[
HR=HC,\qquad p_a(R)=p_a(C).
\tag{9}
\]

Thus a direct complete-intersection link preserving the primitive dualizing identity cannot lower genus even away from the ribbon family.

## Codimension-two modification

Let \(E\) be locally free of rank two with \(\det E=H\), and take a quotient \(E\twoheadrightarrow Q\) supported in dimension at most one. Put \(F=\ker(E\to Q)\), \(q=\operatorname{ch}_2(Q)\), and \(\chi=\chi(Q)\). Since \(K_X=0\), \(\int_X\operatorname{ch}_3(Q)=\chi(Q)\). Additivity of the Chern character gives

\[
c_1(F)=H,\qquad
c_2(F)=c_2(E)+q,\qquad
c_3(F)=Hq-2\chi.
\tag{10}
\]

The one-cycle \(q\) is effective. Hence a kernel modification increases the second-Chern degree when the quotient has one-dimensional support. Also \(F^{**}=E\), since the two sheaves agree away from codimension two.

There is no nontrivial inverse modification inside torsion-free sheaves: an exact sequence

\[
0\longrightarrow E\longrightarrow F'\longrightarrow Q\longrightarrow0
\tag{11}
\]

with \(F'\) torsion-free and \(\dim\operatorname{Supp}Q\le1\) would identify \((F')^{**}\) with \(E\) through the common codimension-one restriction. The inclusions \(E\subset F'\subset(F')^{**}=E\) then force \(Q=0\).

## A genuine boundary descent criterion

The preceding obstruction leaves a possible operation through degeneration and reflexive hull.

**Proposition.** Suppose a flat family of rank-two torsion-free sheaves on \(X\) has general members that are stable locally free bundles with determinant \(H\), second-Chern degree \(\delta\), and at least one section. Suppose its special member \(F\) is Gieseker semistable, and \(E_0=F^{**}\) is locally free with \(F\ne E_0\). Then \(E_0\) is stable, has a section defining a primitive-subcanonical lci curve, and has strictly smaller second-Chern degree.

**Proof.** Gieseker semistability implies slope semistability. A rank-one subsheaf cannot have the same slope as a rank-two sheaf of first numerical Chern class \(H\): equality would require an integer coefficient \(a=1/2\). Thus \(F\) is slope-stable. Its hull is also slope-stable, since intersecting any subsheaf of the hull with \(F\) leaves its rank and first Chern class unchanged.

Upper semicontinuity supplies a nonzero section of \(F\), and hence of \(E_0\). Stability excludes a divisorial zero. The section cannot be nowhere zero: such a section would give an extension of \(H\) by \(\mathcal O_X\), which splits by \(H^1(X,-H)=0\), contrary to stability. Its zero scheme is therefore a nonempty regular codimension-two zero scheme, and its dualizing bundle is \(H\) by adjunction.

Put \(Q=E_0/F\) and \(q=\operatorname{ch}_2(Q)\). Flatness and local freeness of the general members give \(c_3(F)=0\). Local freeness of \(E_0\) gives \(c_3(E_0)=0\), so (10) forces

\[
\chi(Q)=\frac{Hq}{2},\qquad
Hc_2(E_0)=\delta-Hq.
\tag{12}
\]

If \(q=0\), the nonzero quotient \(Q\) would be zero dimensional and would have positive Euler characteristic, contradicting (12). Thus \(Hq>0\). The genus decrease is exactly \(Hq/2\). ∎

This criterion can be applied to a suitable boundary in a Gieseker compactification of a Brill–Noether locus. It does not assert that such a boundary exists. Properness does not force a component to leave the locally free locus, and a nonlocally-free boundary may have a singular reflexive hull instead. The balance in (12) is necessary, not a sufficient smoothability criterion.

There is also a line-bundle compatibility beyond this numerical balance. In an extension-type local smoothing along a smooth connected lci curve \(\Gamma\), with quotient \(E|_\Gamma\twoheadrightarrow L\), the smoothing parameter transforms in

\[
M=\det N_{\Gamma/X}\otimes\det E|_\Gamma\otimes L^{-2}
=\omega_\Gamma\otimes H|_\Gamma\otimes L^{-2}.
\tag{13}
\]

This follows from the local splitting \(F\simeq K\oplus I_\Gamma L\), with \(K=\det E|_\Gamma\otimes L^{-1}\): the extension smoothing term is \(\mathcal E\!xt^1(I_\Gamma L,K)=\det N_{\Gamma/X}\otimes K\otimes L^{-1}\). When (12) holds, \(\deg M=0\); a nowhere-zero parameter of this type requires \(L^2\simeq\omega_\Gamma\otimes H|_\Gamma\). Global lifting and higher obstructions remain.

Equation (13) is only used for this specified local extension smoothing. [Perrin, arXiv:math/0112199v1, Theorem 0.1 and Definition 1.2](https://arxiv.org/pdf/math/0112199v1) gives a stronger quotient-duality condition for determinant-zero **reduced limits**. That theorem is not applied here to arbitrary degenerations or to odd determinant without additional argument.

## Divisorial modification and section transfer

Let \(a>0\), let \(S\in|2aH|\) be an integral effective Cartier divisor, and suppose \(E|_S\twoheadrightarrow L\) is a line-bundle quotient. Set

\[
F=\ker(E\to i_*L),\qquad E'=F(aH).
\]

The kernel is locally free, and \(\det E'=H\). If \(u=H|_S\,c_1(L)\) and \(\delta=Hc_2(E)\), Grothendieck–Riemann–Roch for the divisor gives

\[
Hc_2(E')=\delta+u-a(a+1)d.
\tag{14}
\]

Indeed \(c_2(F)=c_2(E)+i_*c_1(L)-H[S]\); twisting by \(aH\), with \([S]=2aH\), gives (14). Thus the numerical expression can decrease.

Let \(s\) be the original Serre section. If its image in \(L\) is zero, then \(\mathcal O_X\subset F\), so \(\mathcal O_X(aH)\subset E'\). This destabilizes \(E'\). If its image is nonzero, no nonzero multiple \(ts\), \(t\in H^0(X,aH)\), lies in \(H^0(X,E')\): on the integral divisor \(S\), the product of two nonzero sections is nonzero, while \(t|_S=0\) would require a section of \(-aH\). Integrality of \(S\) is essential to this argument.

Consequently (5) gives a uniform obstruction on the actual monad:

\[
\boxed{1\le a\le2m-2\Longrightarrow
E_m\text{ has no such transform that is both stable and section-bearing}.}
\tag{15}
\]

One must use a new section of \(E_m(aH)\), and those first appear at \(a=2m-1\). No claim is made that the new directions in (6) give a quotient or a genus-decreasing transform.

There is a further restriction if \(S\) is smooth and has Picard number one. The integral Lefschetz theorem makes \(H|_S\) primitive in its free numerical divisor lattice. Write \(c_1(L)=bH|_S\), \(b\in\mathbf Z\). The kernel line bundle of \(E|_S\to L\) has first Chern class \((1-b)H|_S\), so

\[
\int_Sc_2(E|_S)=b(1-b)(H|_S)^2\le0.
\tag{16}
\]

This contradicts \([S]c_2(E)>0\), which follows from the ordinary Bogomolov–Gieseker inequality \(Hc_2(E)\ge d/4>0\). Thus a smooth Picard-rank-one surface section admits no such line quotient. A singular rank-one quotient on the surface can avoid (16), but then local freeness of the threefold elementary kernel is an additional issue.

## The integral line-bundle K-class restriction

Suppose a rank-two bundle with determinant \(H\) has numerical K-class

\[
[E]=\sum_j n_j[\mathcal O_X(k_jH)\otimes T_j],
\qquad n_j,k_j\in\mathbf Z,
\]

where the \(T_j\) are torsion. Rank and determinant give \(\sum n_j=2\) and \(\sum n_jk_j=1\). Hence

\[
c_2(E)=aH^2\text{ numerically},\qquad
a=\frac{1-\sum_j n_jk_j^2}{2}\in\mathbf Z,
\tag{17}
\]

because \(k_j^2\equiv k_j\pmod2\). If \(E\) is stable, Bogomolov–Gieseker gives \(4a-1\ge0\), so \(a\ge1\). Any regular section therefore has

\[
p_a(C)=1+\frac{ad}{2}\ge1+\frac d2.
\tag{18}
\]

This applies to monads with line-bundle terms. It is not a restriction on all integral K-classes of rank-two bundles; rational generation of even cohomology by \(H\) does not imply this integral K-theory hypothesis. It explains why line-bundle constructions can continue to produce actual selectors whose genus scales with \(d\).

## A large family at fixed Chern data

Fix the smooth curve \(Z\), and let

\[
V=H^0(Z,(3m-1)H|_Z).
\]

Adjunction gives \(K_Z=2mH|_Z\). Since \(m\ge2\), Serre duality and negativity give \(H^1(Z,(3m-1)H)=0\), and Riemann–Roch gives

\[
\dim V=(2m-1)m^2d.
\tag{19}
\]

The restriction map from \(H^0(X,(3m-1)H)\) to \(V\) is surjective, by the complete-intersection resolution of \(I_Z\) and the line-bundle cohomology vanishings. Pairs in \(V^{\oplus2}\) without a common zero form a nonempty open subset. Two such pairs have the same conormal kernel exactly when they differ by a common nonzero scalar, since the target is a line bundle on the connected smooth projective curve \(Z\).

The resulting family of distinct ribbons therefore has dimension

\[
2\dim V-1=2(2m-1)m^2d-1.
\tag{20}
\]

It is a flat family: the ribbon sequence has constant flat end terms \(\mathcal O_Z((2m-1)H)\) and \(\mathcal O_Z\). Choose a linear lift of the sections to \(X\) and use the monad to obtain an algebraic family of stable bundles. Distinct ribbons give distinct bundles, since each bundle has only one section up to scalar. Thus the stable-bundle moduli problem has an actual family of at least the dimension (20), at fixed Chern data.

On a Calabi–Yau threefold Serre duality pairs \(\operatorname{Ext}^1(E,E)\) and \(\operatorname{Ext}^2(E,E)\); the trace-free deformation theory has virtual dimension zero. Equation (20) shows directly why this virtual dimension cannot be substituted for the actual dimension or for finiteness. It also does not force the special boundary in the descent proposition.

## Remaining target

The missing operation is now specific: produce, from the existing primitive Serre bundles, a degeneration with a nontrivial curve quotient and locally free stable hull, or another construction that lowers the second-Chern degree while retaining a genuine section and determinant \(H\). Numerical Chern balance, a flat smoothing of the ribbon, and properness of a sheaf moduli space do not supply this operation.

No such degeneration is constructed here. The results identify exact obstructions to direct modifications and degree-nonincreasing complete-intersection linkage, while leaving paths that first increase degree, leave the integral line-bundle K-class, or use new sections on more special divisors as genuine unclosed possibilities.
