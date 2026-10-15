# Elliptic fiber degree and compact Brauer torsion

Date: 2026-10-16. Status: integral cup-product calculation for the retained closed ALE elliptic model, with a necessary torsion condition for actual compact approximants.

Let

\[
M=(Y_{A_{m-1}}\times E)/\mu_m,\qquad
m\in\{2,3,4,6\},
\tag{1}
\]

be the model in the [closed quotient classification](primitive-closed-ale-quotient.md). Write \(B=Y/\mu_m\), let \(p:M\to B\) be the elliptic bundle, and use the fixed origin of the elliptic rotation to define its zero section \(i:B\to M\). The action on \(Y\) is free, and the product holomorphic volume form descends. All cohomology below has integral coefficients unless another coefficient group is displayed.

Suppose this model is the smooth pointed limit, on an exhaustion and including complex structures and Kähler forms, of the actual integral-polarization metrics on strict Calabi–Yau threefolds \((X_j,H_j)\), with

\[
b_2(X_j)=1,\qquad H_j\text{ primitive modulo torsion},
\qquad c_2(X_j)H_j=12.
\tag{2}
\]

Put \(h=\int_E\omega_E\in\mathbf Z_{>0}\). For all sufficiently large \(j\), the transported fiber has \(H_j\)-degree \(h\). The following necessary condition supplements the [boundary Chern budget](primitive-elliptic-integral-budget.md):

* If \(m=2\) or \(6\) and \(h\) is odd, then \(\operatorname{Br}(X_j)\) has nonzero \(2\)-primary torsion.
* If \(m=4\) and \(h\) is odd, then \(\operatorname{Br}(X_j)\) contains an element of order divisible by \(4\). A \(2\)-primary subgroup of exponent \(2\) cannot account for this case.
* If \(\operatorname{Br}(X_j)\) has no \(2\)-primary torsion for all sufficiently large \(j\), then \(h\) is even whenever \(m\) is even.

These statements retain the possibility of odd \(h\) with the required torsion. No vanishing theorem for the relevant Brauer groups is asserted.

## Base topology

In the invariant complex structure of the classified model, the transverse surface is an affine \(A_{m-1}\) smoothing

\[
Y\cong
\left\{(z_1,z_2,z_3)\in\mathbf C^3:
z_1z_2=\prod_{\nu=1}^{m}(z_3-a_\nu)\right\},
\qquad a_\nu\ne a_{\nu'}\quad(\nu\ne\nu').
\tag{3}
\]

Here the monopoles have distinct projections to the plane perpendicular to the invariant axis, so there are no exceptional curves in this complex structure. This is the \(A\)-type description used in the retained classification and its [explicit smoothing construction](primitive-elliptic-persistence-obstruction.md). In particular \(Y\) is Stein. Averaging a strictly plurisubharmonic exhaustion over the finite free group gives such an exhaustion on \(B\), so \(B\) is also Stein.

A Stein surface has the homotopy type of a CW complex of real dimension at most two: a strictly plurisubharmonic Morse exhaustion has no critical point of index above two. See [Milnor, *Morse Theory*, Theorem 7.2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnmors.pdf#page=22). Since \(Y\) is simply connected and \(\chi(Y)=m\), the free quotient has

\[
\pi_1(B)=\mathbf Z/m,\qquad
\chi(B)=1,\qquad
H_1(B;\mathbf Z)=\mathbf Z/m,\qquad
H_2(B;\mathbf Z)=0.
\tag{4}
\]

For the last equality, the dimension-two CW model makes \(H_2(B;\mathbf Z)\) free, and the Euler characteristic gives rank zero. The universal coefficient theorem therefore gives

\[
H^2(B;\mathbf Z)=\mathbf Z/m,\qquad
H^k(B;\mathcal F)=0\quad(k>2)
\tag{5}
\]

for any local coefficient system \(\mathcal F\) in the second statement.

Let \(t=c_1(K_B)\). The canonical line comes from the primitive order-\(m\) character on the parallel two-form of \(Y\). Since \(H^1(B;\mathbf R)=0\), the Bockstein map identifies finite unitary characters of \(\pi_1(B)\) with torsion in \(H^2(B;\mathbf Z)\). Thus \(t\) generates the group in (5). We also write \(t\) for \(p^*t\).

## Additive cohomology

Let \(A\) be the action of the elliptic rotation on \(\Lambda=H_1(E;\mathbf Z)\). The zero section splits the fundamental-group extension and kills the boundary map \(\pi_2(B)\to\pi_1(E)\). Hence

\[
\pi_1(M)=\Lambda\rtimes_A(\mathbf Z/m),\qquad
H_1(M;\mathbf Z)=D_m\oplus\mathbf Z/m,\qquad
D_m=\Lambda/(A-1)\Lambda.
\tag{6}
\]

The elementary lattice calculation gives

| \(m\) | \(D_m\) |
| --- | --- |
| \(2\) | \((\mathbf Z/2)^2\) |
| \(3\) | \(\mathbf Z/3\) |
| \(4\) | \(\mathbf Z/2\) |
| \(6\) | \(0\) |

The invariant divisor \(D_0=i(B)\) defines

\[
x=c_1(\mathcal O_M(D_0)),\qquad \int_{E_b}x=1.
\tag{7}
\]

Transfer to \(Y\times E\), together with \(H^2(Y;\mathbf R)^{\mu_m}=0\), gives \(b_2(M)=1\). By the universal coefficient theorem, the torsion in \(H^2(M)\) is the character dual of (6). Pullback from \(B\) and restriction along \(i\) split off the base character. Consequently

\[
H^2(M)=\mathbf Z x\oplus(\mathbf Z/m)t\oplus G_m,
\qquad
G_m:=\ker\!\left(i^*:\operatorname{Tor}H^2(M)\to H^2(B)\right),
\tag{8}
\]

where \(G_m\cong\operatorname{Hom}(D_m,\mathbf Q/\mathbf Z)\), with the abstract groups in the table.

For degree four, the Serre spectral sequence has only the position \((2,2)\): the base has cohomological dimension two, and the fiber has real dimension two. Elliptic rotations preserve its orientation. There is no differential into or out of this position. Fiber integration therefore gives an isomorphism

\[
p_!:H^4(M)\xrightarrow{\ \sim\ }H^2(B)=\mathbf Z/m.
\tag{9}
\]

The generator \(u=tx\) satisfies \(p_!u=t\). Thus \(H^4(M)=(\mathbf Z/m)u\). This is ordinary cohomology; no compact-support or relative class is substituted for it.

## Product of divisor and character classes

The normal line of every section arising from a fixed point of the elliptic rotation is \(K_B\). Indeed, the vertical tangent character is inverse to the canonical character of \(TB\), because the product volume form is invariant. This is the splitting \(T^{1,0}M=p^*(T^{1,0}B\oplus K_B)\) in the [integral-budget note](primitive-elliptic-integral-budget.md).

The divisor self-intersection formula, restriction to the zero section, and the projection formula give

\[
x^2=tx=u,\qquad t^2=0,\qquad
xs=0,\qquad ts=0\quad(s\in G_m).
\tag{10}
\]

For example \(xs=i_*i^*s=0\). Also \(p_!(ts)=t\,p_!s=0\), and (9) makes this imply \(ts=0\).

To compute the remaining product, let \(a\ne0\) be a fixed point of the elliptic rotation. Its section \(D_a\) is disjoint from \(D_0\); put \(x_a=c_1(\mathcal O_M(D_a))\). Then

\[
s_a:=x_a-x+t\in G_m,\qquad x_a=x-t+s_a.
\tag{11}
\]

These \(s_a\), together with \(s_0=0\), exhaust \(G_m\). Here it is necessary to identify the integral class, rather than only the holomorphic line bundle on a noncompact space. On the cover, \(\mathcal O(D_a-D_0)\) is the pullback of \(\mathcal O_E([a]-[0])\). Equip this degree-zero elliptic line with its unique unitary flat connection and normalize its rotation linearization to be the identity on the fiber at \(0\). Twisting the divisor linearization by \(K_B\) makes exactly this normalization: its restriction to \(D_0\) was \(K_B^{-1}\). The descended flat line thus has Chern class \(s_a\), trivial base character and the elliptic character corresponding to \([a]-[0]\).

Since \(H^1(M;\mathbf R)=0\), the Bockstein map injects these finite unitary characters into \(H^2(M)\). The fixed-point group of the rotation has respectively \(4,3,2,1\) elements for \(m=2,3,4,6\), equal to \(|G_m|\). The principal polarization identifies these fixed points with the invariant degree-zero elliptic lines. This proves the assertion following (11), including the distinctness of their integral classes.

Every \(D_a\) has normal line \(K_B\), so \(x_a^2=tx_a=u\). Substituting (11) into this identity and using (10) yields

\[
s_a^2=2u\qquad(a\ne0).
\tag{12}
\]

For distinct nonzero fixed points \(a,a'\), the disjointness \(D_a\cap D_{a'}=\varnothing\) gives \(s_as_{a'}=u\). Thus the full degree-two product is described by (10) and:

| \(m\) | Product within \(G_m\) |
| --- | --- |
| \(2\) | For a basis \(e,f\) of \((\mathbf Z/2)^2\), \(e^2=f^2=0\) and \(ef=u\). |
| \(3\) | For a generator \(e\), \(e^2=2u\). Both nonzero elements have square \(2u\). |
| \(4\) | For the nonzero element \(e\) of \(\mathbf Z/2\), \(e^2=2u\). |
| \(6\) | There is no \(G_m\) contribution. |

In particular every integral class of fiber degree \(h\) has the unique form

\[
\ell=hx+bt+s,\qquad b\in\mathbf Z/m,\quad s\in G_m,
\qquad
\ell^2=\bigl(h^2+2hb+q_m(s)\bigr)u,
\tag{13}
\]

where \(q_m(0)=0\) and \(q_m(s)=2\pmod m\) for \(s\ne0\). For \(m=2\), the latter value is zero. The model admits all positive \(h\); (13) records information that the fiber degree alone omits.

## Restriction from a compact threefold

Take a sufficiently large invariant truncation \(M_R\). The ALE collar lets it be chosen homotopy equivalent to \(M\), so its groups and products are those just computed. Fix this truncation and its embeddings \(\Phi_j:M_R\hookrightarrow X_j\). Smooth convergence of the complex structures makes the pulled-back complex tangent bundles homotopic to \(T^{1,0}M_R\) for all sufficiently large \(j\).

The integral-budget note proves \(c_2(T^{1,0}M)=0\) integrally, using the tangent splitting and \(H^4(B)=0\). It follows that

\[
\Phi_j^*c_2(X_j)=0\in H^4(M_R).
\tag{14}
\]

Suppress \(j\) temporarily and write \(d=H^3\). Primitivity in (2) and integral Poincaré duality on the free parts allow a class \(\beta\in H^4(X;\mathbf Z)\) normalized by

\[
\int_X H\beta=1.
\tag{15}
\]

Thus, with actual integral torsion classes \(\tau,\sigma\),

\[
H^2=d\beta+\tau,\qquad
c_2(X)=12\beta+\sigma,\qquad
\tau,\sigma\in\operatorname{Tor}H^4(X;\mathbf Z).
\tag{16}
\]

Here \(H^2\) means the cup square of the polarization class. Riemann–Roch gives

\[
\chi(X,\mathcal O_X(H))=\frac d6+1,
\qquad d\in6\mathbf Z.
\tag{17}
\]

Let \(\rho=\Phi_j^*\), identify \(H^4(M_R)\) with \((\mathbf Z/m)u\), and write

\[
\rho(H)=hx+bt+s,\qquad \rho(\beta)=a u.
\tag{18}
\]

Equations (13) and (16) give the exact torsion residue

\[
\boxed{\rho(\tau)=
\bigl(h^2+2hb+q_m(s)-da\bigr)u.}
\tag{19}
\]

Meanwhile (14), (16), and \(m\mid12\) give \(\rho(\sigma)=0\). The vanishing ordinary second Chern class therefore does not remove the residue in (19).

For even \(m\), both \(q_m(s)\) and \(d\) are even. If \(h\) is odd, the coefficient in (19) is odd. In \(\mathbf Z/2\) this has order two; in \(\mathbf Z/6\) it has order two or six; in \(\mathbf Z/4\) it has order four. A homomorphism cannot increase element order. Therefore

\[
\begin{array}{ll}
m=2,6,\quad h\text{ odd}
\ \Longrightarrow\
\operatorname{Tor}H^4(X;\mathbf Z)_{(2)}\ne0,\\[2mm]
m=4,\quad h\text{ odd}
\ \Longrightarrow\
\operatorname{Tor}H^4(X;\mathbf Z)
\text{ contains an element of order divisible by }4.
\end{array}
\tag{20}
\]

No stabilization of \(a,b,s\) is required: the parity argument holds for each sufficiently large approximant. It uses one fixed truncation carrying the topology of the model.

## Brauer interpretation

For a closed oriented six-manifold the cohomological torsion linking pairing is perfect:

\[
\operatorname{Tor}H^4(X;\mathbf Z)\times
\operatorname{Tor}H^3(X;\mathbf Z)
\longrightarrow\mathbf Q/\mathbf Z.
\tag{21}
\]

Thus these two finite groups are character duals; in particular their primary parts have the same exponent. This is a statement about \(H^4\) and \(H^3\), both cohomology groups.

For a smooth projective strict Calabi–Yau threefold, \(H^2(X,\mathcal O_X)=0\). The exponential sequence identifies the torsion in \(H^2(X,\mathcal O_X^*)\) with the torsion in \(H^3(X;\mathbf Z)\), giving

\[
\operatorname{Br}(X)=\operatorname{Tor}H^3(X;\mathbf Z).
\tag{22}
\]

See [Addington, *The Brauer group is not a derived invariant*, p. 2](https://arxiv.org/pdf/1306.6538#page=2) for this formulation of the cohomological Brauer group and the exponential-sequence identification. Equations (20)–(22) prove the assertions at the beginning. The argument uses a duality of finite groups, without asserting a canonical equality \(\operatorname{Tor}H^4=\operatorname{Br}\).

## Conditional torsion-free table

If the stronger condition \(\operatorname{Tor}H^4(X;\mathbf Z)=0\) holds, (19) reduces to

\[
C:=h^2+2hb+q_m(s)\in d(\mathbf Z/m).
\tag{23}
\]

The table lists exactly the solutions of this congruence, with \(d\in6\mathbf Z\). It describes compatibility with the cup-square relation; it does not assert the existence of a compact extension or of the embeddings.

| \(m\) | Necessary and sufficient condition for the congruence (23) |
| --- | --- |
| \(2\) | \(h\) even; \(b,s\) arbitrary. |
| \(3\), \(3\mid h\) | \(s=0\); \(b\) arbitrary. |
| \(3\), \(3\nmid h\), \(s=0\) | \(b\equiv h\pmod3\). |
| \(3\), \(3\nmid h\), \(s\ne0\) | \(b\equiv0\pmod3\). |
| \(4\), \(d\equiv6\pmod{12}\) | \(h\) even; \(b,s\) arbitrary. |
| \(4\), \(d\equiv0\pmod{12}\) | \(h\) even and \(s=0\); \(b\) arbitrary. |
| \(6\), \(3\mid h\) | \(h\) even; \(b\) arbitrary. |
| \(6\), \(3\nmid h\) | \(h\) even and \(b\equiv h\pmod3\). |

In particular \(m=3\) has no restriction on \(h\) alone from this calculation: choosing \(b\equiv h\pmod3\) and \(s=0\) satisfies (23) for every \(h\). Dropping the base character \(bt\) would give an incorrect restriction.

Under absence of \(2\)-primary Brauer torsion, the budget list of fifty-three pairs reduces to thirty-three: \(h=2,4,\ldots,16\) for \(m=2\), all \(1\le h\le13\) for \(m=3\), and \(h=2,4,\ldots,12\) for \(m=4,6\). Without that added hypothesis, the original degree ranges remain, supplemented by the forced torsion in (20).

The calculation isolates a global topological condition on any actual compact sequence. It supplies neither a Brauer-vanishing theorem in the primitive cost-twelve branch nor a construction of compact sequences realizing the remaining cases.
