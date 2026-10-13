# Parabolic pairing and Hodge profile of the ten puncture family

Date: 2026-10-14. The [new MUM-content counterfamily](period-mum-content-counterfamily.md) has rational parabolic pairing of signature \((2,2)\) for every integer \(n\ge1\). Combining this calculation with its monodromy kernel leaves exactly one possible Hodge-degree profile for a polarized real weight-three realization of type \((1,1,1,1)\):

\[
\boxed{(a,b)=(\deg E^{3,0},\deg E^{2,1})=(1,3).}
\tag{1}
\]

This profile is realizable by real polarized variations with the prescribed local Jordan types. Equality of their monodromy with the specified integral representation remains unproved. Neither the pairing calculation nor the construction bounds \(n\).

Continuation, 2026-10-14: the [filtered tangent calculation](period-new-filtered-tangent.md) gives tangent dimension zero or one and exactly two possible canonical Deligne-bundle splitting types. The [common-zero integrability argument](period-common-zero-integrability.md) proves local isolation of every hypothetical prescribed realization, including the one-dimensional but obstructed tangent case. The [identity-tail neck argument](period-identity-tail-neck.md) excludes pinching the specified four-factor identity-tail curve along an unbounded sequence of \(n\), including further degeneration on either side. These results do not exclude boundary degeneration along curves crossing that separating curve, and do not yet bound \(n\) or establish any prescribed realization.

## Tuple

Let \(J=\left(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\right)\), \(S=-J\), and \(\tau_v=I+vv^tJ\). Define

\[
\begin{gathered}
a_n=e_1+ne_2,\quad b_n=e_1-ne_2,\quad
w=e_2+3f_1,\quad d=f_2,\\
r=f_1,\qquad s=-3e_1+e_2.
\end{gathered}
\]

The nine conifold vectors, in order, are

\[
(a_n,w,b_n+w,2b_n+w,d,r,s,r+s,2r+s).
\tag{2}
\]

Their transvection product is \(P_n=\tau_{a_n}\tau_{b_n}^{-1}\tau_d\). Prepending \(T_{0,n}=P_n^{-1}\) gives the product-one ten-puncture tuple. In particular,

\[
\tau_w\tau_{b_n+w}\tau_{2b_n+w}=\tau_{b_n}^{-1},
\qquad
\tau_r\tau_s\tau_{r+s}\tau_{2r+s}=I.
\tag{3}
\]

The vectors \(a_n,w,d,r\) form a basis of determinant \(-1\). Their nonzero pairings include

\[
a_n^tJw=3,\qquad w^tJd=1,\qquad a_n^tJr=1.
\]

They form a connected pairing graph, so their transvections act irreducibly: any nonzero invariant subspace pairs nontrivially with one spanning vector, hence contains that vector, and the connected graph propagates containment to all four. This also proves that the full tuple has no common invariant vector for every \(n\ge1\).

## Exact pairing

Use the right-row flat monodromy \(g_i=T_i^{-t}\), as in the [existing pairing convention](period-parabolic.md#tuple-and-convention). A parabolic cocycle is a tuple of rows \(v_i\in\operatorname{im}(g_i-I)\) satisfying \(\sum_i v_i g_{i+1}\cdots g_9=0\). Set \(w_{-1}=0\) and \(w_i=v_i+w_{i-1}g_i\). For a second cocycle \(z\), choose \(z'_i(g_i-I)=z_i\). The formula used is

\[
Q(v,z)=\sum_{i=0}^{9} S(w_i-w_{i-1},z'_i),
\tag{4}
\]

from [Dettweiler–Wewers, Theorem 2.5](https://arxiv.org/pdf/math/0411119). Local image dimensions are \(3,1,\ldots,1\), totaling twelve. The relation has rank four; the cocycle space has dimension eight and its coboundary subspace has dimension four.

The [symbolic certificate](period-new-parabolic.py) constructs these spaces over \(\mathbf Q(n)\), verifies that the radical of (4) is exactly the coboundary space, and obtains the following Gram matrix on a complement:

\[
G_n=
\begin{pmatrix}
0&0&-\frac1{6n}&-\frac92\\
0&0&-\frac{4n-1}{2n}&-\frac{63}2\\
-\frac1{6n}&-\frac{4n-1}{2n}&\frac{10n-3}{9n}&\frac{11n-6}{2n}\\
-\frac92&-\frac{63}2&\frac{11n-6}{2n}&18
\end{pmatrix}.
\tag{5}
\]

Write \(G_n=\left(\begin{smallmatrix}0&B\\B^t&C\end{smallmatrix}\right)\). Then

\[
\det B=-\frac{3(6n-5)}{2n},\qquad
\det G_n=\frac{9(6n-5)^2}{4n^2}.
\tag{6}
\]

For \(n\ge1\), both are nonzero. The explicit change of basis

\[
R=\begin{pmatrix}B^{-t}&-\frac12 B^{-t}C\\0&I_2\end{pmatrix}
\quad\text{satisfies}\quad
R^tG_nR=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix}.
\tag{7}
\]

Thus the rational form is the orthogonal sum of two hyperbolic planes and has signature \((2,2)\). The cocycle-basis denominators are among \(1,2,9,n,2n,3n,6n\). The basis therefore specializes at every positive integer \(n\); absence of common invariants gives the same dimensions there. The certificate also checks (3), the determinants of the spanning vector systems, and (7) exactly. It makes no claim about the natural integral parabolic lattice.

## Hodge restriction

Suppose the tuple underlies a polarized real VHS of weight three with Hodge numbers \((1,1,1,1)\). Its conifold and MUM local Hodge types are those of the [local polarized model](period-local-polarization.md). Since \(K_{\log}=\Omega^1_{\mathbf P^1}(\log\Sigma)=\mathcal O(8)\), its outer and middle arrows are

\[
\alpha:\mathcal O(a)\longrightarrow\mathcal O(b+8),
\qquad
\beta:\mathcal O(b)\longrightarrow\mathcal O(8-b).
\tag{8}
\]

The MUM residue makes both arrows nonzero. Curvature gives \(a\ge1\). The outer residue vanishes at each of the nine conifolds, whereas the middle residue is nonzero at every puncture. Consequently \(a+1\le b\le4\).

Specializing [Hollborn–Müller-Stach, Theorem 4.3](https://arxiv.org/pdf/1302.3047), with nine type-I points and one type-III point, gives

\[
(h^{4,0},h^{3,1},h^{2,2},h^{1,3},h^{0,4})
=(a-1,b-a-1,8-2b,b-a-1,a-1).
\tag{9}
\]

The two negative directions of (5) are the real part of types \((3,1)+(1,3)\), so \(b-a-1=1\). Before using the kernel, the possibilities are therefore

| \((a,b)\) | Parabolic Hodge tuple | \(\deg\operatorname{div}\alpha\) | \(\deg\operatorname{div}\beta\) |
| --- | --- | --- | --- |
| \((1,3)\) | \((0,1,2,1,0)\) | \(10\) | \(2\) |
| \((2,4)\) | \((1,1,0,1,1)\) | \(10\) | \(0\) |

Index the peripheral loops by \(\gamma_0,\ldots,\gamma_9\), with the MUM first. By (3),

\[
\kappa=\gamma_6\gamma_7\gamma_8\gamma_9
\quad\text{satisfies}\quad\rho_n(\kappa)=I.
\tag{10}
\]

Its homology class is nonzero in \(\mathbf Z^{10}/\mathbf Z(1,\ldots,1)\), so it is a nontrivial element of the fundamental group. If \((a,b)=(2,4)\), the nonzero middle arrow in (8) is an isomorphism. [Filip, Definition 2.1.9 and Theorem 2](https://arxiv.org/html/2110.07533v2#S1) then gives a singular-value gap growing with hyperbolic displacement. Applying that estimate to \(\kappa^m\) contradicts \(\rho_n(\kappa^m)=I\). This is precisely the [kernel obstruction](period-higgs-kernel.md#primary-theorem-and-a-kernel-consequence), applied to the new tuple. It proves (1).

Write the conifold points as \(p_1,\ldots,p_9\) and the MUM as \(p_0\). For the surviving profile,

\[
\operatorname{div}(\alpha)=p_1+\cdots+p_9+q,
\qquad q\ne p_0,
\qquad
\deg\operatorname{div}(\beta)=2.
\tag{11}
\]

The point \(q\) may be an interior point or one of the conifolds; in the latter case that conifold is a double outer zero. Both zeros of \(\beta\), counted with multiplicity, lie in the interior. The normalized Higgs energy from the [curvature identity](period-higgs-realization.md) is \(\mathcal E=3a+b=6\), with outer-arrow energy \(a=1\) and middle-arrow energy \(a+b=4\).

## Real feasibility of the profile

On any ten-punctured projective line, take \(L=\mathcal O(1)\), \(M=\mathcal O(3)\), and \(K_{\log}=\mathcal O(8)\). Choose an interior point \(q\) and an effective degree-two divisor \(Z\) supported in the interior. Sections

\[
\alpha\in H^0(\mathcal O(10)),\quad
\beta\in H^0(\mathcal O(2)),\qquad
\operatorname{div}(\alpha)=\sum_{i=1}^9p_i+q,\quad
\operatorname{div}(\beta)=Z
\]

define the chain

\[
E=L\oplus M\oplus M^{-1}\oplus L^{-1},\qquad
\theta=
\begin{pmatrix}
0&0&0&0\\
\alpha&0&0&0\\
0&\beta&0&0\\
0&0&\alpha&0
\end{pmatrix}.
\tag{12}
\]

Use zero parabolic weights. The generic Higgs operator is a single Jordan block, so its proper saturated invariant subbundles are the three terminal sums. Their degrees are \(-1,-4,-1\), all negative. Thus the degree-zero filtered Higgs bundle is stable.

The same alternating form, tame harmonic correspondence, and flat real involution used in [the real Higgs construction](period-higgs-realization.md#real-structure-and-polarization) apply to (12). They produce a global polarized real VHS of the desired type. At \(p_0\) all three residues survive; at every other puncture only the middle residue survives. Thus its local monodromy has one MUM and nine conifold Jordan types. This establishes real feasibility of the unique surviving profile, without identifying its monodromy with \(\rho_n\) or asserting an integral structure.

## Identity tail and the six puncture representation

Removing the four-factor identity tail from the algebraic tuple leaves

\[
(P_n^{-1},\tau_{a_n},\tau_w,\tau_{b_n+w},\tau_{2b_n+w},\tau_d).
\tag{13}
\]

This six-puncture representation is irreducible: the conifold vectors span \(\langle a_n,b_n,w,d\rangle=\mathbf Q^4\), whose determinant is \(-6n\), and their pairing graph is connected. Its parabolic dimension is \(3+5-8=0\). If (13) admitted a real polarized VHS of the same CY type on a six-punctured projective line, the analogue of (9) would force \((a,b)=(1,2)\). Its middle logarithmic arrow would then be an isomorphism.

There is again a kernel obstruction. After eliminating the MUM generator, the five conifold generators \(x_a,x_w,x_u,x_v,x_d\) freely generate this fundamental group. By (3), \((x_wx_ux_v)^{-1}\) maps to \(\tau_{b_n}\), which commutes with \(\tau_{a_n}\). Hence

\[
[x_a,(x_wx_ux_v)^{-1}]
=x_ax_v^{-1}x_u^{-1}x_w^{-1}x_a^{-1}x_wx_ux_v
\]

is a freely reduced nonempty word in the kernel. Filip's theorem excludes such a VHS realization of (13). This is an obstruction to that retained component if an admissible degeneration supplies it with the specified CY-type limit. It does not prove that every degeneration of the ten-puncture family has this component, or that such an admissible limit always exists.

## Verification and remaining question

Run the exact certificate from the repository root:

```sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-new-parabolic.py
```

It passes symbolically for all integers \(n\ge1\), giving (5)–(7) and the claimed cocycle dimensions. The central unresolved step is to construct the profile (1) with the specified integral monodromy tuple, or to obstruct that match uniformly in \(n\). The real feasibility statement does not settle this inverse-monodromy problem or the subsequent Calabi–Yau realization problem.
