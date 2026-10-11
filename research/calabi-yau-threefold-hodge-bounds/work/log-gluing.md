# Gluing the Bini–Favale log Calabi–Yau pair

Date: 2026-10-12. Status: a derived obstruction to a concrete construction route, using the cited normal-bundle identity and weak Fano volume theorem. No unrestricted CY₃ boundedness result follows. The result is stated for two smooth projective components meeting along one smooth anticanonical K3 surface; it does not address arbitrary multicomponent degenerations.

## Result

The Bini–Favale family cannot give an unbounded sequence of projective Calabi–Yau threefolds by leaving its component unchanged, attaching a smooth projective anticanonical complement along its K3 boundary, and applying a two-component semistable smoothing:

* Two members of the Bini–Favale family cannot be doubled in this way, under any K3 identification, because both boundary normal bundles are antiample.
* Any complementary projective component with the required inverse normal bundle must be weak Fano, of anticanonical volume \(4n+2\).
* The bound \((-K)^3\leq72\) for canonical weak Fano threefolds therefore forces \(n\leq17\). In particular, no such complement exists when \(n\geq18\).

The key point is the sign and size of the boundary normal bundle. The unbounded Euler characteristic of the original log pair cannot be transferred to a smooth projective CY₃ by this gluing route.

## Input geometry

In [Bini–Favale, *An unbounded family of log Calabi–Yau pairs*](https://arxiv.org/html/1608.08804), equation (9), Lemma 8, and Theorem 11 give smooth projective pairs \((Y_n,D_n)\), for all sufficiently large \(n\), with

\[
K_{Y_n}+D_n=0,\qquad
e(Y_n)=-48n-46,\qquad
h^{q,0}(Y_n)=0\quad(q>0).
\]

The construction has a double cover \(\beta:Y_n\to X_2\). Its boundary is \(D_n=\beta^*E\), where \(E\simeq\mathbb F_1\) is the exceptional divisor of the second blowup. If \(r\) and \(f\) denote the negative section and fiber on \(\mathbb F_1\), the crucial source identity is

\[
E|_E=-r-(n+1)f.
\]

The restriction \(\rho:D_n\to E\) is a double cover branched in \(4r+6f=-2K_{\mathbb F_1}\), so \(D_n\) is a K3 surface. The source has occasional sign and notation inconsistencies in its prose; the calculation here uses its explicit equation (9) and the pullback identity \(D_n=\beta^*E\).

## Normal bundle calculation

Restriction of the divisor line bundle gives

\[
N_{D_n/Y_n}
=\mathcal O_{D_n}(D_n)
=\rho^*\mathcal O_{\mathbb F_1}(-r-(n+1)f)
=L_n^{-1},
\]

where

\[
L_n=\rho^*\mathcal O_{\mathbb F_1}(r+(n+1)f).
\]

For \(n\geq1\), \(r+(n+1)f\) is ample on \(\mathbb F_1\), and finite pullback preserves ampleness. Thus \(N_{D_n/Y_n}\) is antiample.

Put \(R=\rho^*r\) and \(F=\rho^*f\). The intersection matrix on the K3 is

\[
R^2=-2,\qquad R\cdot F=2,\qquad F^2=0.
\]

Consequently,

\[
L_n=R+(n+1)F,\qquad
L_n^2=4n+2,\qquad
L_n\cdot R=2n,\qquad
L_n\cdot F=2.
\]

The genus of this polarization is \(2n+2\). In particular, the normal-bundle degree is not bounded merely because the abstract K3 surface has bounded Betti numbers. A further calculation of \(|L_n|\), showing its hyperelliptic map to the scroll \(S(n,n+1)\), is recorded in [the normal-bundle note](log-gluing-normal.md).

## Semistability and polarization

Suppose \(X_0=Y_1\cup_\varphi Y_2\), where \(D_i\subset Y_i\) are smooth divisors and \(\varphi:D_1\to D_2\) identifies them. A smoothing with smooth total space requires

\[
N_{D_1/Y_1}\otimes\varphi^*N_{D_2/Y_2}
\simeq\mathcal O_{D_1}.
\]

This is the two-component form of \(d\)-semistability. In addition, projectivity of the glued central fiber requires ample line bundles \(A_i\) on \(Y_i\) whose boundary restrictions match:

\[
A_1|_{D_1}\simeq\varphi^*(A_2|_{D_2}).
\]

[Hashimoto–Sano, Remark 2.3, Remark 2.5, and Theorem 2.6](https://arxiv.org/html/1902.01027v2) state these distinctions and the relevant Kawamata–Namikawa smoothing criterion. Smooth projective components alone do not make their gluing projective.

For the intended two-component anticanonical gluing, the structure-sheaf vanishings are comparatively straightforward. If both \(Y_i\) have \(H^1(\mathcal O)=H^2(\mathcal O)=0\), and their connected common boundary \(D\) is K3, then

\[
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\mathcal O_{Y_1}\oplus\mathcal O_{Y_2}
\longrightarrow\mathcal O_D
\longrightarrow0
\]

gives \(H^1(X_0,\mathcal O)=H^2(X_0,\mathcal O)=0\). The residue description of the dualizing sheaf identifies \(\omega_{X_0}\) with \(\mathcal O_{X_0}\) when \(K_{Y_i}+D_i=0\). These conditions would be useful only after normal-bundle matching; they do not compensate for its failure.

## Same-family doubling

For \(Y_n\cup_\varphi Y_m\), the tensor of normal bundles is

\[
L_n^{-1}\otimes\varphi^*L_m^{-1}.
\]

It is antiample for every isomorphism of the K3 boundaries and cannot be trivial. This obstruction is independent of whether the restrictions of ample divisors from the two components can be matched. Changing the gluing automorphism cannot reverse ampleness.

Formally, doubling the Euler characteristic would have produced

\[
e(X_t)=2e(Y_n)-2e(D_n)=-96n-140,
\]

if a semistable smoothing existed. That equation illustrates the potential appeal of the construction, but no such smoothing is supplied by the failed gluing.

### Boundary curve blowup

The usual repair in a Tyurin construction is to blow up a smooth curve \(C\subset D\). The strict transform of \(D\) is isomorphic to \(D\), and

\[
K_{\operatorname{Bl}_C Y}+D'=0,\qquad
N_{D'/\operatorname{Bl}_C Y}
=N_{D/Y}\otimes\mathcal O_D(-C).
\]

Therefore, after any sequence of such blowups on two Bini–Favale components, the candidate normal tensor has class

\[
-L_n-\varphi^*L_m-C_1-\varphi^*C_2,
\]

with \(C_i\) effective. Its intersection with every ample class is strictly negative, so it remains nontrivial. Ordinary boundary curve blowups on the two components cannot repair the doubling obstruction. This statement does not classify blowdowns, flops, or other modifications changing the boundary geometry.

## A complementary component must be weak Fano

**Proposition.** Let \(Z\) be a smooth projective threefold and \(D\subset Z\) a smooth anticanonical K3 divisor. If \(N_{D/Z}\) is ample, then \(Z\) is weak Fano and

\[
(-K_Z)^3=c_1(N_{D/Z})^2.
\]

**Proof.** Since \(D=-K_Z\) is effective, its intersection with a curve not contained in \(D\) is nonnegative. For a curve \(C\subset D\),

\[
D\cdot C=c_1(N_{D/Z})\cdot C>0.
\]

Hence \(D\) is nef. Its cube is the square of its ample restriction to \(D\), so \(D^3>0\). A nef divisor with positive top self-intersection is big. Thus \(-K_Z\) is nef and big. ∎

Apply the proposition to a complementary component for \((Y_n,D_n)\). After transporting line bundles through the gluing isomorphism, \(d\)-semistability requires

\[
N_{D/Z}\simeq L_n.
\]

It follows that

\[
(-K_Z)^3=L_n^2=4n+2.
\]

[Jiang–Zhang–Zou, *A canonical Fano threefold has degree at most 72*, Theorem 1.1(1)](https://arxiv.org/html/2510.06856v1) proves directly that every canonical weak Fano threefold has anticanonical volume at most \(72\). Smooth \(Z\) is a special case. Therefore

\[
4n+2\leq72,\qquad n\leq17.
\]

The argument rules out an unchanged Bini–Favale component with \(n\geq18\) in the stated two-component projective semistable construction. It requires no assumption that a putative complement belongs to a known Fano list. The Fano property needed for the bound is forced by the inverse normal bundle itself. The same argument works for a canonical normal complement when the boundary is Cartier and linearly equivalent to \(-K_Z\).

This is a necessary condition, not an existence claim for any \(n\leq17\). Matching the K3, matching the polarization, and satisfying a smoothing theorem would still be required in each surviving case.

## Why a projective bundle does not provide a cap

There is an obvious projective neighborhood with the desired positive normal:

\[
W=\mathbb P_{D_n}(\mathcal O\oplus L_n).
\]

Its two disjoint sections \(D_-\) and \(D_+\) have normal bundles \(L_n^{-1}\) and \(L_n\). But the projective-bundle canonical formula gives

\[
K_W+D_-+D_+=0.
\]

Gluing \(Y_n\) to the positive section leaves the negative section as a second boundary. This construction transfers the need for a cap to the other end; it does not produce a one-boundary anticanonical complement. Repeating the same insertion does not close that boundary.

This example also explains the precise limitation of the weak Fano argument. In a more complicated degeneration a complementary component can have extra boundary \(E\), so that \(-K_Z=D+E\) rather than \(D\). The above proof no longer establishes that \(-K_Z\) is nef. No bound for arbitrary multicomponent degenerations is claimed here.

## Next possibility

The tested two-component gluing route is obstructed for the unbounded tail of the Bini–Favale family. A remaining construction would have to change at least one substantive feature: change the normal class by a birational operation beyond the usual boundary blowups, construct a genuinely different multicomponent degeneration, or treat a degeneration with singular total space and prove that its eventual smooth fiber is projective.

Projectivity remains an essential target in any such continuation. Hashimoto–Sano construct actual non-Kähler Calabi–Yau threefolds with unbounded topology by twisted K3 gluing, and prove that their smoothings are nonprojective; this is a concrete example of why semistable smoothability alone is insufficient. Their mechanism should be compared through its line-bundle restriction maps, rather than counted as evidence for a projective counterexample.
