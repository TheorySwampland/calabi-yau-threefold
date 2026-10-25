# Boundary equivariance and failure of asymptotic convexity

Date: 2026-10-25. Status: two constraints on proposed symplectic boundedness arguments. Independent mathematical review remains pending. No bound on primitive volume or its prime divisors is proved.

Continuation: [fixed-divisor volume](general-fixed-divisor-volume.md) gives a uniform volume bound when a nonidentity finite-order automorphism fixes a nef and big prime divisor pointwise; an ample fixed divisor also yields deformation finiteness for that symmetry locus. This provides a geometric bounded subbranch without resolving the boundary-equivariant obstruction below. The general nonsymmetric primitive-volume problem remains open.

## Result

Retain an actual factorial primitive chart

\[
U=X\setminus S,\qquad \operatorname{Pic}(X)=\mathbf Z[S],
\qquad d=S^3,
\tag{1}
\]

where \(X\) is a smooth strict projective Calabi–Yau threefold and \(S\) is smooth irreducible and ample. Let \(Y\to S\) be its normal circle bundle, with the contact orientation induced by the complement. The preceding [integral BV formula](general-integral-bv-volume.md) identifies primitive volume with a BV saturation defect of order \(d\).

Two additional geometric facts limit possible estimates of that defect.

* In the ordinary Borel spectral sequence of the actual circle action on \(Y\), nonzero higher differentials absorb the defect. Its final torsion-free cohomology and its fixed length do not force the BV image to be saturated, or bound the valuation of \(d\).
* The contact boundary is not asymptotically dynamically convex (ADC). A bounded-action strengthening extracted from McLean's proof, followed by passage to a finite simply connected contact cover, supplies a short negative-index contractible orbit along every decreasing sequence of contact forms. Thus the usual ADC filling-rigidity framework is unavailable for these actual primitive charts.

The first statement concerns the boundary orbit family. No transfer of all its higher differentials to the equivariant symplectic cohomology of \(U\) is asserted. The non-ADC statement is a derived consequence of the action estimate in the cited proof, rather than the assertion of McLean's stated highest-index theorem alone.

## Higher circle operations absorb the torsion

Put

\[
L=H^2(S;\mathbf Z),\qquad h=c_1(K_S),\qquad
V=h^\perp,\qquad Q=L/\mathbf Zh.
\tag{2}
\]

As established in the integral BV note, \(L\) is free and unimodular, \(h\) is primitive, \(h^2=d\), and

\[
H^*(Y;\mathbf Z):\quad
H^0=H^5=\mathbf Z,\quad H^2=Q,\quad H^3=V,
\quad H^1=H^4=0.
\tag{3}
\]

Fiber rotation has cohomological circle operator \(B:V\to Q\), the inclusion followed by quotient, with cokernel \(\mathbf Z/d\). Consider the genuine Borel fibration

\[
Y\longrightarrow Y_{hS^1}\simeq S\longrightarrow BS^1,
\qquad H^*(BS^1;\mathbf Z)=\mathbf Z[u],\quad |u|=2.
\tag{4}
\]

Its first differential is \(d_2=uB\). The distinction between this first circle operation and the full equivariant structure is also made explicitly in [Bourgeois–Oancea, Section 2.4](https://arxiv.org/pdf/1212.3731#page=17). Here the remaining differentials can be determined from (3) and convergence, without a Floer-theoretic comparison theorem.

After \(d_2\), the only nonzero rows are

\[
\begin{array}{c|c}
q & E_3^{*,q}\\ \hline
5 & \mathbf Z[u]\,[Y]\\
2 & Q\text{ in column }0;\quad \mathbf Z/d\text{ in every positive even column}\\
0 & \mathbf Z[u].
\end{array}
\tag{5}
\]

All odd columns vanish. The term \(E_3^{4,2}=\mathbf Z/d\) has total degree six, whereas the abutment \(H^*(S;\mathbf Z)\) vanishes above degree four. Its only possible remaining differential is incoming from \(E_4^{0,5}\). Therefore

\[
\boxed{d_4:\mathbf Z[Y]\twoheadrightarrow u^2(\mathbf Z/d).}
\tag{6}
\]

Its kernel is \(d\mathbf Z[Y]\). By \(u\)-linearity, the same differential removes every row-two term in columns at least four. The remaining row-five group in column zero is now \(d\mathbf Z[Y]\). Its only possible differential is

\[
d_6:d\mathbf Z[Y]\longrightarrow \mathbf Z u^3.
\tag{7}
\]

Both the source and target must disappear at convergence, and no other differential can remove either. Hence

\[
\boxed{d_6(d[Y])=\pm u^3.}
\tag{8}
\]

The surviving \(\mathbf Z/d\) in bidegree \((2,2)\) does not make \(H^4(S)\) torsion. The classifying map sends \(u\) to \(\pm h\), so \(u^2\) maps to \(d[\mathrm{pt}]\). The abutment realizes the nonsplit filtration

\[
0\longrightarrow d\mathbf Z\longrightarrow
H^4(S;\mathbf Z)\simeq\mathbf Z
\longrightarrow\mathbf Z/d\longrightarrow0.
\tag{9}
\]

Thus a torsion-free equivariant target is compatible with precisely the finite BV index being investigated. The differential in (8) acts on the subgroup \(d\mathbf Z\), so the fixed spectral-sequence length imposes no bound on \(v_p(d)\).

## What happens at a prime dividing the cube

Let \(p\mid d\). In \(L\otimes\mathbf F_p\), the nonzero vector \(h\) is isotropic. The additional kernel of \(B\bmod p\) is represented by a class \(a\in H^3(Y;\mathbf F_p)\) with

\[
\pi_*a=h.
\tag{10}
\]

On the fourth page of the Borel sequence, \(a\) cannot remain a permanent cycle. The class \(u^2\) maps to \(h^2=0\) in \(H^4(S;\mathbf F_p)\), and its only possible incoming differential is from \(a\). Therefore

\[
\boxed{d_4(a)=\lambda u^2,\qquad \lambda\in\mathbf F_p^\times.}
\tag{11}
\]

Choose \(v\in L\otimes\mathbf F_p\) with \((h,v)=1\), and let \(b\) denote its class in the surviving positive-column cokernel. The top class satisfies \(a\,\pi^*v=\pm[Y]\), so multiplicativity also gives

\[
d_4([Y])=\pm\lambda u^2b.
\tag{12}
\]

The extra mod-\(p\) BV kernel therefore causes a nonzero higher circle differential. It does not contradict free-circle localization. This calculation uses the actual canonical boundary lattice and circle action; it is not an abstract replacement for the geometric input.

## The contact boundary cannot become globally index-positive

Adjunction identifies \(N_{S/X}\simeq K_S\). With the complement's boundary orientation, its contact boundary is the link of the full canonical cone

\[
C=\operatorname{Spec}\bigoplus_{m\ge0}H^0(S,mK_S).
\tag{13}
\]

The standard resolution contracts the zero section \(E\) of \(\operatorname{Tot}(K_S^{-1})\). The canonical ring is Gorenstein, and the canonical-bundle formula on the total space gives

\[
K_{\operatorname{Tot}(K_S^{-1})}
=\pi^*(K_S\otimes K_S)
=-2E.
\tag{14}
\]

Consequently the exceptional divisor has discrepancy \(-2\); the cone is not log canonical. Its punctured cone is smooth. Moreover \(H^1(Y;\mathbf Q)=0\) and \(c_1(\xi)=0\): the contact distribution is the pullback of \(TS\), and \(\pi^*h=0\).

[McLean, Theorem 1.1](https://arxiv.org/pdf/1404.1857#page=3) applies to this normal isolated Gorenstein singularity and yields

\[
\boxed{\operatorname{hmi}(Y,\xi)<0.}
\tag{15}
\]

Here \(\operatorname{hmi}\) is the supremum, over compatible contact forms, of the minimum lower SFT index of their closed Reeb orbits. In contact dimension five, a nondegenerate orbit's lower SFT index is its Conley–Zehnder index. Thus (15) excludes a contact form for which all closed Reeb orbits have nonnegative index. This obstruction persists under changing the defining contact form; it is stronger than a computation for the natural periodic circle flow alone.

## A bounded-action strengthening

The proof yields the following additional assertion for a fixed link with negative discrepancy: there are a reference contact form \(\alpha_0\) and a constant \(C_Y>0\) such that

\[
0<\beta\le B\alpha_0
\quad\Longrightarrow\quad
\exists\gamma:\quad
\operatorname{lSFT}(\gamma)<0,\qquad
\int_\gamma\beta\le C_YB.
\tag{16}
\]

Here is the uniformity argument. Fix the cap and its reference hypersurface \(C_2\) from McLean's proof of Theorem 7.1. Write \(\beta=f\alpha_0\), with \(f\le B\), and choose \(a=1/(2B)\). [Lemma 2.17](https://arxiv.org/pdf/1404.1857#page=15) embeds \(a\beta\) after stretching the inner collar: the scale needs only \(af<1\); a smaller \(\inf f\) changes the required stretching length. In [Step 4 of Theorem 7.1](https://arxiv.org/pdf/1404.1857#page=54), this stretching leaves the outer cap and its primitive fixed. In particular, the wrapping number \(w<0\) around the cap divisor is independent of \(\beta\). [Lemma 6.8](https://arxiv.org/pdf/1404.1857#page=48) therefore gives a negative-index orbit of \(a\beta\) with action at most \(-w\). Rescaling gives (16) with \(C_Y=-2w\). No uniformity of the auxiliary almost complex structures or stretching lengths is needed.

The constant depends on the fixed contact link. It is not a universal constant across different Calabi–Yau threefolds.

## Failure of asymptotic dynamical convexity

For a simply connected link, (16) already rules out ADC. Indeed, an ADC sequence consists of decreasing forms \(\beta_i\) and thresholds \(D_i\to\infty\), with every contractible orbit below \(D_i\) nondegenerate and of positive degree; see [Zhou, Definition 3.5](https://arxiv.org/pdf/1907.09510#page=18). All \(\beta_i\) are bounded above by \(\beta_1\le B\alpha_0\), whereas (16) supplies a negative-degree orbit below the fixed action \(C_YB\).

The same conclusion holds for the full class (1), without assuming \(X\) simply connected. Picard rank one implies finite \(\pi_1(X)\), by the Oguiso–Sakurai result already used in [order-zero cover rigidity](general-zero-order-affine-selection.md). Lefschetz identifies \(\pi_1(S)\) with this finite group. On the simply connected finite cover \(\widetilde S\to S\), write

\[
K_{\widetilde S}=mL
\tag{17}
\]

with \(L\) primitive in \(H^2(\widetilde S;\mathbf Z)\). The integral root is a line bundle by Lefschetz \((1,1)\), and is ample because its positive power is ample. The circle bundle of \(L^{-1}\) is simply connected: the homotopy boundary map \(\pi_2(\widetilde S)\to\pi_1(S^1)\) is onto by primitivity and unimodularity. It is a finite contact cover

\[
\widetilde Y_L\longrightarrow Y
\tag{18}
\]

obtained by pulling back to \(\widetilde S\) and then taking the fiberwise \(m\)-th power. It is also the link of the cone associated to \((\widetilde S,L)\). On its line-bundle resolution the exceptional discrepancy is \(-(m+1)<0\), so (16) applies to \(\widetilde Y_L\).

If \(Y\) had an ADC sequence, its pullbacks to \(\widetilde Y_L\) would remain decreasing and uniformly bounded above. The resulting short negative-index orbit upstairs projects to a contractible orbit downstairs, with the same action and index. For large \(i\) it contradicts the ADC requirement below \(D_i\). Hence

\[
\boxed{(Y,\xi)\text{ is not ADC}.}
\tag{19}
\]

## Remaining gap

Ordinary circle localization accommodates the BV defect through higher operations, and the actual contact boundary lies outside the ADC class. A uniform bound would need additional information from the filling or relative compactification that controls the integral higher-operation data, or a filling theorem applicable to these non-ADC boundaries. No such control, prime bound, saturation bound, or infinite primitive Calabi–Yau family is obtained here.
