# Tautological contraction and the base correction

Date: 2026-10-27. Status: an exact moving-intersection formula for a smooth reduced tautological base, an elementary-transform extension to ordinary powers of smooth curve ideals, and a conditional exclusion of degree four. These deductions await independent review. The actual base has not been proved to satisfy either resolution hypothesis.

## Setting and result

Use the actual rank-two bundle of [the corrected Serre construction](general-finite-image-volume-selection.md) and [the evaluation-volume theorem](general-quotient-evaluation-volume.md):

\[
0\longrightarrow\mathcal O_Z(L-B)
\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)
\longrightarrow0,
\qquad N=\det G=2L-B.
\tag{1}
\]

The smooth threefold \(Z\) has trivial canonical bundle, and \(L,N\) are nef and big. Put

\[
\pi:P=\mathbf P_Z(G)\longrightarrow Z,
\qquad \xi=\mathcal O_P(1),
\qquad V=H^0(Z,G),
\qquad \mathcal F=\operatorname{im}(V\otimes\mathcal O_Z\to G).
\]

Assume the persistent all-elliptic branch and \(d>8208\). The actual tautological image \(T\) has dimension four. Write \(e=\deg T\), \(k=\deg(P\dashrightarrow T)\), and retain

\[
K_P=-2\xi+\pi^*N,
\qquad
\xi^4=\frac{2(d-c-12)}3,
\qquad
3e\ge4s-29,
\qquad d=6s-c/2.
\tag{2}
\]

The main new observation is a conditional replacement for nefness. If the complete tautological base is a disjoint reduced union of smooth curves and points, its resolution gives

\[
\boxed{
ke=\xi^4+
\sum_i\bigl(2g(\gamma_i)-2-(\pi^*N)\gamma_i-2\xi\gamma_i\bigr)
-\#\{\text{base points}\}.
}
\tag{3}
\]

A smooth base curve with \(\xi\gamma_i\ge0\) contributes at most zero. A rational base curve with \(\xi\gamma_i=-1\) also contributes at most zero. Consequently, if every negative base curve has the latter form, then

\[
\boxed{ke\le\xi^4,
\qquad k\le3,
\qquad k=3\Longrightarrow c\le20.}
\tag{4}
\]

The same conclusion holds when the entire evaluation image is obtained by elementary transformations along disjoint smooth curves with ordinary power ideals, provided every negative quotient has genus zero and degree minus one. Arbitrary nonreduced ideals are not covered by that statement.

## The natural boundary has the wrong sign

The Serre section in (1) gives an effective divisor

\[
D\in|\xi-\pi^*(L-B)|.
\]

For \(0\le a\le1\), direct substitution gives

\[
K_P+aD
=(a-2)\xi+a\pi^*L+(1-a)\pi^*N.
\tag{5}
\]

Thus every curve \(\gamma\) with \(\xi\gamma<0\) satisfies

\[
(K_P+aD)\gamma>0.
\tag{6}
\]

In particular, neither the ordinary canonical cone nor this natural boundary supplies a negative extremal ray containing a \(\xi\)-negative curve. This is a numerical obstruction; no claim that an arbitrary other klt boundary is impossible is needed.

## A smooth tautological base curve

Let \(\gamma\subset P\) be a smooth complete curve, and suppose that the base ideal of \(|\xi|\) equals \(\mathcal I_\gamma\) on a neighborhood of the whole curve. In particular, no other base component meets it. Define

\[
g=g(\gamma),\qquad q=\xi\gamma,
\qquad n_C=(\pi^*N)\gamma\ge0.
\]

The first-order terms of the actual sections give a surjection

\[
V\otimes\mathcal O_\gamma
\longrightarrow
\mathcal N_{\gamma/P}^*\otimes\xi|_\gamma.
\tag{7}
\]

The target is a globally generated vector bundle of rank three. Adjunction and (2) give

\[
\deg\mathcal N_{\gamma/P}=2g-2+2q-n_C.
\]

Taking the degree of the determinant in (7) yields

\[
\boxed{2g-2\le n_C+q.}
\tag{8}
\]

Now blow up \(\gamma\), with exceptional divisor \(E_\gamma\), and subtract that divisor once from the pullback of \(\xi\). The change in the fourth self-intersection is

\[
\begin{aligned}
(b^*\xi-E_\gamma)^4-\xi^4
&=-4q+\deg\mathcal N_{\gamma/P}\\
&=2g-2-n_C-2q.
\end{aligned}
\tag{9}
\]

For clarity, the nonzero terms used here are

\[
b^*\xi\,E_\gamma^3=q,
\qquad E_\gamma^4=\deg\mathcal N_{\gamma/P}.
\]

These follow from \(E_\gamma=\mathbf P_\gamma(\mathcal N_{\gamma/P}^*)\) and \(\mathcal O(E_\gamma)|_{E_\gamma}=\mathcal O_{E_\gamma}(-1)\). This exceptional-divisor convention is [Stacks, Lemma 37.17.3](https://stacks.math.columbia.edu/tag/0FUT).

Denote the correction in (9) by \(\delta_\gamma\). Equation (8) gives

\[
\boxed{\delta_\gamma\le-q.}
\tag{10}
\]

Hence \(q\ge0\) implies \(\delta_\gamma\le0\). If instead \(g=0\) and \(q=-1\), the exact formula gives

\[
\boxed{\delta_\gamma=-n_C\le0.}
\tag{11}
\]

A negative tautological degree alone therefore does not imply that resolving this base curve raises the moving intersection.

Suppose now that the full base scheme is a disjoint reduced union of such smooth curves and finitely many reduced points. Blow up every component. The divisor obtained by subtracting each exceptional divisor once is free, because the pullback of the full base ideal is its invertible exceptional ideal. A reduced point on a fourfold contributes minus one to the fourth power. The corrections add, and the free divisor gives the same map of generic degree \(k\) onto \(T\). This proves (3).

If unresolved base remains, (9) is only the correction from the specified component. No inequality for the final moving degree follows without controlling the other components and subsequent centers.

## The local crepant contraction

The preceding model has a concrete interpretation on the base threefold. Suppose \(C\subset Z\) is smooth and that, near all of \(C\),

\[
0\longrightarrow\mathcal F
\longrightarrow G
\longrightarrow i_*Q
\longrightarrow0,
\tag{12}
\]

where \(Q\) is a line bundle on \(C\). This means that the evaluation image has the local form \(\mathcal O\oplus\mathcal I_C\), including its scheme structure. Let \(A=\ker(G|_C\to Q)\). The tautological base curve is the section

\[
\gamma=\mathbf P_C(Q)\subset\mathbf P_C(G|_C),
\qquad \xi|_\gamma=Q.
\]

Locally choose generators \(x,y\) for \(\mathcal I_C\) and frames for which evaluation generates

\[
e_1,\qquad xe_2,\qquad ye_2.
\]

The projectivization \(W=\mathbf P_Z(\mathcal F)\) is locally the hypersurface

\[
yA-xB=0
\quad\text{in}\quad Z\times\mathbf P^2_{[U:A:B]}.
\tag{13}
\]

Its singular locus is \(x=y=A=B=0\), a copy of \(C\). Transverse to \(C\), this is an ordinary threefold double point. The following two constructions resolve it by small morphisms:

* Blow up the base section \(\gamma\subset P\). The strict transform of \(\mathbf P_C(G|_C)\) contracts to the singular curve of \(W\).
* Blow up \(C\subset Z\), writing \(f:Z'\to Z\) and \(E\) for its exceptional divisor, and replace \(f^*G\) by the locally free image \(G'=\operatorname{im}(f^*\mathcal F\to f^*G)\). Locally \(G'=\mathcal O\oplus\mathcal O(-E)\). Then \(\mathbf P_{Z'}(G')\to W\) contracts the other ruling.

The local equation (13) gives the two usual small resolutions directly. Their exceptional loci have dimension two and map onto \(C\), so they are small. On the first resolution, with \(M=b^*\xi-E_\gamma\),

\[
K_{\operatorname{Bl}_\gamma P}=-2M+(\pi b)^*N.
\tag{14}
\]

On the second, \(K_{Z'}=E\) and \(c_1(G')=f^*N-E\), so

\[
K_{\mathbf P_{Z'}(G')}=-2\xi'+(f\pi')^*N.
\tag{15}
\]

The hypersurface is normal and Gorenstein, and these identities show that both small resolutions are crepant over \(W\). If (12) describes the full evaluation image, then \(\mathcal O_W(1)\), \(M\), and \(\xi'\) are generated by the original sections and define the same tautological image. This construction supplies an actual contraction after modifying the base. It does not contract a \(K_P\)-negative ray on the original \(P\).

## An ordinary power thickening

There is a useful extension beyond the reduced case. Let \(C\subset Z\) be a smooth curve, and write \(mC\) for the scheme defined by \(\mathcal I_C^m\), where \(m\ge1\). Assume that the complete evaluation image fits globally into

\[
0\longrightarrow\mathcal F
\longrightarrow G
\longrightarrow i_*Q_m
\longrightarrow0,
\tag{16}
\]

where \(Q_m\) is invertible on \(mC\). Put

\[
Q=Q_m|_C,
\qquad q=\deg Q,
\qquad n_C=NC,
\qquad g=g(C).
\]

The same argument applies simultaneously to finitely many pairwise disjoint curves and their power thickenings, by replacing the final term of (16) with their direct sum.

Blow up the reduced curve, \(f:Z'\to Z\), with exceptional divisor \(E\). The actual image

\[
G'=\operatorname{im}(f^*\mathcal F\to f^*G)
\]

is a vector bundle: locally the surjection in (16) has a unit coefficient, so its kernel is \(\mathcal O\oplus\mathcal I_C^m\), and the image after pullback is \(\mathcal O\oplus\mathcal O(-mE)\). Since \(\mathcal F\) is generated by \(V\), so is \(G'\). Moreover \(H^0(Z',G')=V\): the inclusion into \(f^*G\) gives one inclusion, and every element of \(V\) factors through \(G'\). Thus \(\xi'=\mathcal O_{\mathbf P(G')}(1)\) is nef and gives the same map degree \(k\).

The Chern and intersection calculation yields

\[
\boxed{
(\xi')^4-\xi^4
=m^3(2g-2)-m^2(n_C+2q).
}
\tag{17}
\]

Here is a calculation that does not require extending \(Q\) to a line bundle on \(Z\). Write \(j:E\hookrightarrow Z'\) and \(\rho:E\to C\). Filtering the elementary-transform quotient along \(E\) gives

\[
c_1(G')=f^*N-mE,
\]

\[
c_2(G')=f^*c_2(G)-m f^*N\,E
+mj_*\rho^*c_1(Q).
\tag{18}
\]

The required products are

\[
f^*N\,E^2=-n_C,
\quad E^3=-(2g-2),
\quad E\,j_*\rho^*c_1(Q)=-q.
\]

Products of \(E\) with a pulled-back codimension-two class vanish, as does \(f^*N\,j_*\rho^*c_1(Q)\). Substitution into \((\xi')^4=c_1(G')^3-2c_1(G')c_2(G')\) proves (17).

There is also an intrinsic generation bound. Let \(A=\ker(G|_C\to Q)\), of degree \(n_C-q\). Tensoring (16) with \(\mathcal O_C\) gives

\[
0\longrightarrow Q\otimes\operatorname{Sym}^m\mathcal N_{C/Z}^*
\longrightarrow\mathcal F|_C
\longrightarrow A
\longrightarrow0.
\tag{19}
\]

Indeed, \(\operatorname{Tor}_1(\mathcal O_{mC},\mathcal O_C)=\mathcal I_C^m/\mathcal I_C^{m+1}=\operatorname{Sym}^m\mathcal N_{C/Z}^*\). Thus \(\mathcal F|_C\) is a globally generated vector bundle of rank \(m+2\). Its determinant has nonnegative degree:

\[
\boxed{
\frac{m(m+1)}2(2g-2)\le n_C+mq.
}
\tag{20}
\]

Combining (17) and (20) bounds the correction \(\delta_{m,C}\) by

\[
\boxed{
\delta_{m,C}
\le-\frac{m^2}{m+1}\bigl((m-1)n_C+2q\bigr).
}
\tag{21}
\]

Every component with \(q\ge0\) therefore has nonpositive correction. If \(C\simeq\mathbf P^1\) and \(q=-1\), the exact value is

\[
\boxed{
\delta_{m,C}=-m^2n_C-2m^2(m-1)\le0.
}
\tag{22}
\]

In particular, ordinary powers of a smooth curve ideal do not change the sign conclusion for the rational degree-minus-one quotient.

For disjoint curves, formulas (17) and (21) add. If they describe the entire evaluation image and each negative quotient is rational of degree minus one, the globally generated transform satisfies

\[
ke=(\xi')^4\le\xi^4.
\tag{23}
\]

For a local component in the presence of unresolved base elsewhere, only its local modification and numerical correction are asserted. Global generation of the resulting transform, and hence (23), requires control of the full evaluation image.

For \(m>1\), the canonical formula is

\[
K_{\mathbf P(G')}=-2\xi'+(f\pi')^*N
+(1-m)(\pi')^*E.
\tag{24}
\]

The crepant description (14)–(15) is the case \(m=1\). The power calculation does not assert a klt boundary with the coefficient needed to cancel the last term for general \(m\).

## Consequence for the largest map degree

Under either global hypothesis leading to \(ke\le\xi^4\), equation (2) gives

\[
k(4s-29)\le2(d-c-12)=12s-3c-24,
\]

\[
(4k-12)s+3c+24\le29k.
\tag{25}
\]

As in the nef calculation of [the evaluation-volume theorem](general-quotient-evaluation-volume.md#nefness-would-exclude-the-largest-degree), \(d>8208\) excludes \(k=4\), while \(k=3\) forces \(c\le21\), hence \(c\le20\) using the divisibility by four in this branch. This proves (4) without assuming that the original \(G\) is nef.

The companion [branch and quotient calculation](general-determinant-base-branch-control.md) proves that every non-nef horizontal curve with \(l=LC<d/8\) has rational normalization and negative quotient exactly \(\mathcal O_{\mathbf P^1}(-1)\). Here horizontal means that the curve is not contained in the exceptional divisor. This includes both the disjoint branch alternative, with split \(\mathcal O(l)\oplus\mathcal O(-1)\), and the projection-base contact alternative, with split \(\mathcal O(NC+1)\oplus\mathcal O(-1)\) and \(1\le l\le6\).

For a smooth reduced component of either kind, the correction is \(-NC\le0\). Under the ordinary-power hypothesis it is \(-m^2NC-2m^2(m-1)\le0\). Thus neither low-degree horizontal alternative can account for a positive moving-volume correction in the models treated here.

The same companion proves that \(G(L)\) is globally generated. Consequently every curve quotient of the pulled-back \(G\) satisfies

\[
q\ge-l,\qquad l=(\pi^*L)\gamma.
\tag{26}
\]

In the reduced smooth full-base model, (10) therefore gives \(\delta_\gamma\le l\). If \(k=4\), let \(J\) index the components with positive correction. Equations (2)–(3) force

\[
\boxed{
\sum_{i\in J} (\pi^*L)\gamma_i
\ge\frac{4s+3c-92}{3}
=\frac{2d+10c-276}{9}.
}
\tag{27}
\]

Thus a degree-four map in this model needs a total positive-correction curve degree growing linearly with \(d\). This is a necessary degree budget, not a uniform bound. Combining the complete horizontal curve alternative with either full-base model above, a degree-four map requires a non-nef horizontal curve with \(LC\ge d/8\), a non-nef curve contained in the exceptional divisor, or a failure of the stated base-ideal hypotheses. The selected-line projection base does not provide a separate escape from this conclusion.

## Remaining requirement

The original base has not been shown to be a disjoint smooth curve scheme, or an elementary transform by an invertible quotient on ordinary power thickenings. Rank-zero strata, base surfaces, singular or intersecting curves, and general transverse ideals can lead to additional centers and corrections. Those corrections are not bounded by the selected-line projection budget.

The remaining alternatives for a degree-four tautological map are therefore a horizontal non-nef curve of degree \(LC\ge d/8\), a non-nef curve in the exceptional divisor, or a failure of the stated global base-resolution hypotheses. Controlling the last alternative requires information about the actual evaluation ideal. No primitive-volume bound follows until these remaining contributions are controlled.

Continuation on 2026-10-27, thirty-seventh batch: The [full-resolution identity](general-determinant-evaluation-segre.md) removes the reduced/disjoint/ordinary-power restrictions from the bookkeeping and identifies exactly the remaining negative-quotient curve terms. The [transverse Segre note](general-determinant-segre-correction.md) gives additional actual HN and monomial comparisons without claiming a general specialization inequality.
