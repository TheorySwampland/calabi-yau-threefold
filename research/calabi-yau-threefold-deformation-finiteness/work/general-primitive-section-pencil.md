# Primitive section and involution

Date: 2026-10-23. Status: new restrictions on the genuinely nonfree degree-two branch, including a bounded base-volume defect, a signed section-algebra formula, and bounded high-Chern-pairing cases. A separate base-point argument produces rational or elliptic curves of degree at most two. None of these statements constructs a bounded pencil in every remaining case.

The [moving-degree and surface-adjunction theorem](general-low-degree-pencil.md) gives the stronger image inequality \(a\ge2s-28\), bounds complete primitive maps of degree at least four, and bounds the base-volume defect in degree three. This note treats the degree-two branch using its actual deck involution. It permits a base locus and a nonnormal general primitive section.

Let \(X\) be a strict smooth projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be an ample generator of its integral numerical divisor lattice. Write

\[
d=H^3,\qquad c=c_2(X)H\ge0,\qquad
s=h^0(X,H),\qquad d=6s-\frac c2.
\tag{1}
\]

Suppose the complete rational map has degree two onto its three-dimensional image \(V\subset\mathbb P^{s-1}\). On a smooth resolution of its base ideal put

\[
P=p^*H=M+F,\qquad
M^3=2a=d-\ell,\qquad a=\deg V.
\tag{2}
\]

Here \(M\) is free, nef and big, \(F\ge0\) is exceptional, and \(\ell\ge0\). A genuinely nonfree system has \(\ell\ge1\).

## The regular involution

The quadratic function-field extension supplies a birational involution \(\sigma\) of \(X\). The established rank-one minimal-model argument makes it regular: a birational selfmap is an isomorphism in codimension one, and an ample divisor transforms to an ample divisor in the unique positive numerical ray; its section ring recovers the same projective model. Thus there is an actual finite quotient

\[
q:X\longrightarrow Y=X/\langle\sigma\rangle.
\tag{3}
\]

Each member of the complete system is preserved by \(\sigma\). In particular \(\sigma^*H\simeq H\), and its action on \(H^0(X,H)\) is scalar. Choose the linearization for which all sections are invariant.

If \(\sigma\) has a fixed divisor, the ramification divisor of (3) is nonzero and hence ample. The [finite ramified-cover theorem](general-primitive-map.md#finite-cover-theorem) then bounds the original sources. The new issue is the case with no fixed divisor.

**Proposition.** If the degree-two complete map has three-dimensional image and its deck involution has no fixed divisor, then \(\sigma\) preserves the holomorphic three-form. Its fixed locus is a nonempty disjoint union of smooth curves.

Suppose instead that \(\sigma\) acts by \(-1\) on the three-form. At each fixed point the tangent determinant is \(-1\). With no fixed divisor, the only possible local involution is \(-I_3\), so every fixed point is isolated. Holomorphic Lefschetz for \(\mathcal O_X\) gives

\[
\frac{\#\operatorname{Fix}(\sigma)}8
=1-(-1)=2,
\]

and there are 16 fixed points. Kodaira vanishing and Lefschetz for \(H\) then give

\[
s=\sum_{x\in\operatorname{Fix}(\sigma)}\frac{\varepsilon_x}{8}
\le2,
\qquad \varepsilon_x\in\{1,-1\},
\tag{4}
\]

contrary to \(s\ge4\). This is also consistent with [Favale, *Calabi–Yau quotients with terminal singularities*, Theorem 1.5 and §2](https://arxiv.org/pdf/1306.3555#page=7). In the symplectic case an isolated fixed point is impossible, and the normal action along a fixed curve is \(-I_2\). Finally, a fixed-point-free involution would have zero Lefschetz trace on \(H\), contradicting \(s>0\).

## Canonical image and bounded defect

Resolve (2) equivariantly, and take a smooth general \(D'\in|M|\). The [primitive-section calculation](general-conductor-volume-selection.md#regularity-of-the-resolved-section) gives

\[
q(D')=0,\qquad p_g(D')=s-1,\qquad
|K_{D'}|=E_p|_{D'}+|M|_{D'}.
\tag{5}
\]

This is the full canonical system; its fixed part is allowed. If \(\Omega_X\) is the invariant three-form and \(u\) defines the general member, the adjunction representatives are residues of \(\Omega_Xv/u\), with \(v\in H^0(X,H)\). Consequently \(\sigma\) acts trivially on all canonical sections in (5).

Let \(T\) be a smooth resolution of a general hyperplane section of \(V\). Since the original degree is two, \(T\) is birational to \(D'/\sigma\). Invariant canonical forms descend to a resolution of this quotient, so

\[
p_g(T)=p_g(D')=s-1.
\tag{6}
\]

Beauville's canonical-image theorem now says that the map from \(T\) onto that image is itself its birational canonical map. The theorem concerns the moving part of a complete canonical system and does not require its fixed part to vanish; see [Ciliberto–Pardini–Tovena, Theorem 2.2 and the preceding notation](https://www.numdam.org/item/ASNSP_2000_4_29_4_905_0.pdf#page=5), recalling Beauville's Theorem 3.4. The image-degree version of Castelnuovo's inequality is

\[
a\ge3p_g(T)-7=3s-10.
\tag{7}
\]

The distinction between image degree and the square of a canonical divisor is essential here: [Beauville, *L'application canonique pour les surfaces de type général*, Remark 5.6(1)](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=18) states precisely this image-degree inequality for a birational canonical map.

Equations (1), (2) and (7) prove

\[
\boxed{c+2\ell\le40.}
\tag{8}
\]

In particular \(\ell\le20\). Also

\[
c+2\ell=12s-4a\in4\mathbb Z.
\tag{9}
\]

This extends the earlier free double-cover numerical bound to genuinely rational complete maps. It bounds the failure of freeness, rather than replacing the rational map by a finite Calabi–Yau cover of the same image.

The [general base-volume identities](general-rational-base-volume.md#exact-base-curve-contribution) therefore give finite geometric budgets in this branch. If the system is nonfree, the total weighted base-curve degree is at most \(\ell-1\le19\), and the sum of all Rees base orders is at most \(\ell\le20\). For a nonnormal general section, its conductor satisfies

\[
H\cdot C\le\left\lfloor\frac{\ell-1}{4}\right\rfloor\le4,
\qquad e=2H\cdot C\le8.
\tag{10}
\]

The arithmetic conductor bounds from the [conductor theorem](general-conductor-volume-selection.md#arithmetic-conductor) apply as well. These budgets do not bound the entire embedded base ideal at special points on a curve.

## Signed fixed curve and section algebra

Let \(C_i\) be the fixed curves of \(\sigma\), let \(\varepsilon_i\in\{1,-1\}\) be its character on \(H|_{C_i}\), and put

\[
t=\sum_{\varepsilon_i=-1}H\cdot C_i.
\tag{11}
\]

Every negative-character curve is contained in \(\operatorname{Bs}|H|\). The normal bundle satisfies \(\det N_{C_i/X}=K_{C_i}\). The fixed-curve term in holomorphic Lefschetz for \(mH\) is

\[
\varepsilon_i^m
\left(\frac{mH\cdot C_i}{4}
+\frac{1-g(C_i)}4
+\frac{\deg N_{C_i/X}}8\right)
=\varepsilon_i^m\frac{mH\cdot C_i}{4}.
\tag{12}
\]

This is the codimension-two specialization of [Atiyah–Singer, *The Index of Elliptic Operators III*, Theorem (4.6)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf#page=22). At \(m=1\), all sections are invariant, so

\[
\sum_i\varepsilon_i H\cdot C_i=4s.
\]

For every positive integer \(m\), Kodaira vanishing then gives the exact trace

\[
\operatorname{tr}\bigl(\sigma\mid H^0(X,mH)\bigr)
=
\begin{cases}
ms,&m\text{ odd},\\
m(s+t/2),&m\text{ even}.
\end{cases}
\tag{13}
\]

The degree-two eigenspaces consequently satisfy

\[
h^0(X,2H)^-=\frac{d-t}{2},
\qquad
h^0(X,2H)^+=5s-\frac c4+\frac t2.
\tag{14}
\]

In particular \(d\equiv t\pmod2\), so

\[
c-2t\in4\mathbb Z.
\tag{15}
\]

Let \(u=PFM\) be the weighted base-curve degree. Each negative-character fixed curve contributes at least its ordinary \(H\)-degree, and hence

\[
0\le t\le u\le\ell-1
\quad\text{if the system is nonfree}.
\tag{16}
\]

For a free system \(t=\ell=0\). The sign correction in (14) is why the earlier free section-algebra formulas cannot simply be reused for a rational complete map.

## A bounded high-Chern-pairing branch

**Proposition.** In the symplectic degree-two setting, if

\[
c-2t\ge28,
\tag{17}
\]

then \(s\le21\) and \(d\le126-c/2\).

Put \(r=s-4\) and

\[
k=10-\frac{c+2\ell}{4}\ge0,
\qquad k'=10-\frac{c-2t}{4}\in\{0,1,2,3\}.
\]

The lower endpoint for \(k'\) follows from (8) and \(t\ge0\). Products of degree-one sections are invariant, so (14) bounds the rank of ambient quadrics on \(V\). Thus

\[
a=3r+k+2,
\qquad
a_2(V)\ge\binom r2-k'.
\tag{18}
\]

Suppose \(s>21\). Then \(r>17\), and the elementary quadric bound gives \(a_2(V)\le\binom r2\). Write \(a_2(V)=\binom r2-j\), where \(0\le j\le k'\le3\). The degree and codimension hypotheses of [Park, Theorem 1.4](https://arxiv.org/pdf/1909.04859v1#page=3) hold, since \(a\ge3r+2\ge2r+2j+3\). It produces an integral fourfold containing \(V\) with the same quadrics. Its degree is at most \(r+j\). The [uniform hull theorem](general-small-degree-hull.md#uniform-hull-theorem), which already permits rational complete maps, gives

\[
s\le4j+9\le21,
\]

a contradiction. This proves the proposition.

For a nonfree system with \(c\ge32\), equations (8) and (16) give \(c-2t\ge2c-38\ge26\). Divisibility (15) improves this to \(c-2t\ge28\), so the proposition applies. Therefore an unbounded sequence in the nonfree symplectic degree-two branch would have

\[
\boxed{c\le30,\qquad c+2\ell\le40,\qquad c-2t\le24.}
\tag{19}
\]

The free branch has the already established stronger restriction \(c\le24\). Formula (19) is a restriction on a hypothetical unbounded sequence, not a constructed family.

## Rational or elliptic curve through a base point

There is a separate all-degree refinement of the earlier low-degree-curve obstruction.

**Proposition.** If \(d>27\), every \(x\in\operatorname{Bs}|H|\) lies on an integral curve \(C\) that is smooth at \(x\), satisfies \(H\cdot C\le2\), and whose normalization has genus at most one.

Choose a rational number \(3/d^{1/3}<\tau<1\). The multiplicity construction in [Kawamata, Proposition 2.1 and Theorem 3.1, Step 0](https://arxiv.org/html/alg-geom/9510004#S3) supplies an effective \(G\sim_{\mathbb Q}\tau H\) of multiplicity three at \(x\). Let \(\lambda=\operatorname{lct}_x(G)\le1\). Every prime coefficient of \(\lambda G\) is less than one: each prime has a positive integral numerical multiple of \(H\), while their total weighted class is \(\lambda\tau H\), with \(\lambda\tau<1\).

The minimal lc center through \(x\) is therefore not a divisor. It cannot be the point \(x\), since Kawamata's Proposition 2.3 would then generate \(H\) at \(x\). It is an integral curve \(C\), normal and hence smooth near \(x\) by his Theorem 1.6. The curve-cutting argument in Step 1 of Theorem 3.1 would give a point center if \(H\cdot C\ge3\), again contradicting the base point. Thus \(H\cdot C\le2\).

The pair is lc at the generic point of \(C\); no divisorial lc center contains that point. The generic-lc form of subadjunction in [Hacon–McKernan–Xu, *Boundedness of varieties of log general type*, Theorem 2.2.3](https://mathweb.ucsd.edu/~jmckerna/Papers/moduli-survey.pdf#page=28) applies to the normalization and gives

\[
(\lambda G)|_{C^\nu}\sim_{\mathbb Q}K_{C^\nu}+B+J,
\qquad B\ge0,\qquad J\text{ pseudoeffective}.
\]

Consequently

\[
2g(C^\nu)-2\le\lambda\tau H\cdot C<2,
\]

and \(g(C^\nu)\le1\). This use of subadjunction does not require the pair to be lc everywhere on \(X\).

The curve need not be a component of the base locus, nor need it move inside a general primitive member. Thus neither this curve proposition nor the bounded defect in (8) presently supplies the missing pencil. The remaining degree-two problem is an actual divisor-selection question on sources with the finite numerical budgets (19).
