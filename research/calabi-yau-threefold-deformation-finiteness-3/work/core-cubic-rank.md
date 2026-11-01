# Cubic arithmetic and the Picard rank of a canonical core

Date: 2026-11-01. Status: new deductions from the retained core construction, Hodge index, and the cited ordinary arithmetic literature; awaiting independent review. No ample-degree bound or deformation-finiteness theorem is claimed.

## Result

Let \(\pi:X\to Z\) be an accessible canonical core as in [nef-rank-reduction.md](nef-rank-reduction.md). Thus \(X\) is a smooth strict projective CY threefold, \(\pi\) is an actual projective crepant birational morphism, and every nonzero rational nef class on \(Z\) is ample. Put

\[
V=N^1(Z)_{\mathbf R},\qquad r=\rho(Z),\qquad
P(D)=D^3,\qquad C=\operatorname{Amp}(Z).
\]

The cubic is defined over the Cartier lattice and hence over \(\mathbf Q\). The following bounds do not require a cone conjecture:

\[
\boxed{\rho(Z)\le18.}
\tag{1}
\]

More precisely:

* \(C\) is a full connected component of \(\{P>0\}\), and \(P\) is Gårding-hyperbolic with respect to every ample class: each polynomial \(t\mapsto P(v+tH)\) has only real roots.
* If \(P\) is reducible over \(\mathbf Q\), then \(r\le4\). If it is irreducible over \(\mathbf Q\) but geometrically reducible, then \(r\le3\); at rank three it is a rational multiple of a totally real cubic field norm after a rational linear identification.
* If \(P\) is geometrically integral, let \(Y=\{P=0\}\subset\mathbf P^{r-1}_{\mathbf Q}\). Then \(Y\) is normal, is not a cone, has no rational singular point, and
  \[
  r-3\le h_{\mathbf Q}(P)\le15.
  \tag{2}
  \]
  Here \(h_{\mathbf Q}(P)\) is the smallest \(h\) for which \(P=\sum_{j=1}^h L_jQ_j\) with rational linear forms \(L_j\) and rational quadratic forms \(Q_j\).
* If this geometrically integral cubic is smooth, then \(r\le9\). More generally, with projective singular-locus dimension \(s\), a core with \(r\ge10\) must satisfy
  \[
  \boxed{s\ge r-10,\qquad
  \operatorname{codim}_Y\operatorname{Sing}Y\le8.}
  \tag{3}
  \]

The arithmetic argument produces rational points in a specified smooth real patch of the actual nef boundary. A rational zero elsewhere on the cubic would not suffice. The rank-four quadratic example below shows why low-rank arithmetic exceptions cannot be discarded from the cubic and Hodge conditions alone.

## Positive component and Hodge form

We retain [the boundary lemma in core-chern-cone.md](core-chern-cone.md): every real nef boundary class has cube zero. Since \(C\) is connected and open, and its boundary is disjoint from \(\{P>0\}\), it is also relatively closed in the connected component of \(\{P>0\}\) that contains it. Hence it equals that entire component.

The required Hodge index statement applies directly to the possibly singular, non-\(\mathbf Q\)-factorial \(Z\). [Yuan–Zhang, *The arithmetic Hodge index theorem for adelic line bundles*, Theorem 5.20, printed p. 1169](https://web.math.princeton.edu/~shouwu/publications/hodge-index.pdf#page=47) records the geometric theorem for any integral projective variety. For an ample Cartier \(H\) on the threefold, it gives

\[
H^2D=0\quad\Longrightarrow\quad HD^2\le0,
\]

with equality only for numerically trivial \(D\). Thus

\[
(D,E)\longmapsto HDE
\tag{4}
\]

has signature \((1,r-1)\). The statement for rational divisor classes extends to real classes: the primitive subspace and its matrix are rational, so a nonzero kernel of the negative-semidefinite real form would contain a nonzero rational vector. In particular the Hessian of \(P\) at \(H\) is nondegenerate.

This also excludes geometric conicality. A vertex direction of a homogeneous cone makes the defining polynomial independent of that direction after a linear change of coordinates. The same direction then lies in the kernel of its Hessian at every point, contrary to (4), also after extending scalars to \(\overline{\mathbf Q}\).

## Hyperbolicity

Normalize \(e=H/P(H)^{1/3}\), so \(P(e)=1\), and write

\[
V=\mathbf Re\oplus V_0,\qquad
V_0=\{y:e^2y=0\},\qquad
\|y\|^2=-3ey^2.
\]

Hodge index makes the last expression a positive-definite norm on \(V_0\). The cubic has the exact form

\[
P(xe+y)=x^3-x\|y\|^2+q(y),\qquad q(y)=y^3.
\tag{5}
\]

Suppose for some nonzero \(y\in V_0\) that

\[
q(y)>\frac{2}{3\sqrt3}\|y\|^3.
\]

The polynomial \(P(e+ty)=1-t^2\|y\|^2+t^3q(y)\) then has a strictly positive minimum for \(t\ge0\), namely

\[
1-\frac{4\|y\|^6}{27q(y)^2}>0.
\]

The whole ray remains in the positive component \(C\). Taking the limit of \(t^{-1}e+y\) shows that \(y\) is nef. Nef intersection gives \(ey^2\ge0\), contradicting its primitive Hodge negativity. Replacing \(y\) by \(-y\) therefore proves

\[
|q(y)|\le\frac{2}{3\sqrt3}\|y\|^3.
\tag{6}
\]

This is exactly the nonnegative-discriminant condition for the cubic in (5). Its three roots in \(x\) are real, proving Gårding hyperbolicity. The proof uses neither irreducibility nor a smooth boundary. This real-rootedness assertion is stronger than merely calling a Lorentzian Hessian “hyperbolic.”

## Rational points on the correct boundary

Assume first that \(P\) is geometrically integral. The boundary of the full-dimensional proper open convex cone \(C\) has real dimension \(r-1\). The affine singular locus of the reduced hypersurface \(\{P=0\}\) has real dimension at most \(r-2\). Consequently there is a nonzero

\[
B\in\partial C,\qquad dP(B)\ne0.
\tag{7}
\]

Near \(B\), the zero set is one smooth hypersurface and its positive side is connected. This side meets \(C\), so the positive-component property puts the whole local positive side in \(C\). The whole local zero sheet therefore lies in \(\partial C\).

Choose a rational linear functional nonzero at \(B\) and use its level-one affine chart in projective space. We obtain a nonempty real open set

\[
U\subset Y_{\mathrm{sm}}(\mathbf R)
\]

whose representatives on the chosen rays are nonzero nef boundary classes. A rational point in \(U\) would contradict the core condition. Thus

\[
U\cap Y(\mathbf Q)=\varnothing.
\tag{8}
\]

Now apply [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Algebra & Number Theory 7 (2013), Theorem A, printed p. 1355](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-s.pdf#page=4). Its assumptions are geometric integrality and nonconicality; in at least nineteen homogeneous variables it gives weak approximation on the smooth locus. There is no additional local-solubility premise at that dimension. Taking only the real place contradicts (8), so \(r\le18\) in this case.

The same paper's [Lemmas 1 and 2, pp. 1355–1356](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-s.pdf#page=4) give weak approximation if \(h_{\mathbf Q}(P)\ge16\), or if \(r\ge h_{\mathbf Q}(P)+4\). Excluding both possibilities proves (2). Equivalently, \(Y\) contains no rational linear space of projective dimension at least three: such a space of codimension \(h\) gives a presentation of \(P\) in its linear ideal with \(h\le r-4\).

## Smooth section and singular locus

We need a more precise real-approximation consequence in ten variables. The ordinary input is [Browning–Heath-Brown, *Integral points on cubic hypersurfaces*, arXiv:math/0611086v2, Theorem 2 and §2](https://arxiv.org/pdf/math/0611086v2#page=4), revised 2007-06-19. For a smooth homogeneous cubic \(F\) in \(m\ge10\) variables, its localized Gaussian count has a positive main term near a nonzero real zero where the Hessian has rank at least \(m-1\). The congruence hypothesis is automatic for the homogeneous equation; §5 supplies the needed positivity of the singular series. The localization width is \(R/(\log R)^2\), and the main term has order

\[
R^{m-3}(\log R)^{2-2m}.
\tag{9}
\]

Here is the exact real-density deduction used below. Since \(F\) is geometrically smooth, its gradient quadrics have no common projective zero. The resulting gradient morphism is finite: its pullback of \(\mathcal O(1)\) is the ample bundle \(\mathcal O(2)\). Its restriction to \(\{F=0\}\) is generically unramified in characteristic zero. Together with Euler's identity

\[
\operatorname{Hess}F(x)x=2\nabla F(x),
\]

this gives the required Hessian rank on a dense open subset. Every smooth real open patch meets that subset.

Fix such a point \(x_0\) in a desired patch. The total Gaussian weight of lattice points outside \(|x/R-x_0|<\varepsilon\) is bounded by

\[
O\!\left(R^m\exp\bigl(-c_\varepsilon(\log R)^4\bigr)\right),
\]

which is negligible compared with (9). A nonzero integral zero therefore lies in that neighborhood for large \(R\). Projectivizing proves that rational points are dense in every smooth real patch of a geometrically smooth cubic in at least ten variables. Only this real-density consequence is used; full weak approximation is not being attributed to this argument.

For the original \(Y\), suppose its projective singular locus has dimension \(s\le r-11\), with \(s=-1\) when it is empty. A general rational linear \(\mathbf P^9\subset\mathbf P^{r-1}\) avoids the singular locus because

\[
9+s<r-1.
\]

Bertini makes its intersection with \(Y\) a smooth cubic in ten variables. Moreover the rational linear space can be chosen to meet the boundary patch \(U\): begin with a real plane meeting it transversely, then use the real density of rational points in the Grassmannian while imposing the nonempty Zariski-open smooth-section conditions. Transverse intersection with the patch persists under a sufficiently small change of plane.

The smooth section now has a rational point in that patch by the preceding real-density argument. This contradicts (8). Hence \(s\le r-11\) is impossible when \(r\ge10\), proving (3), including the bound \(r\le9\) for a smooth cubic.

## Arithmetic of the singular locus

The geometrically integral cubic has no rational singular point. Indeed, at such a point a rational coordinate change writes

\[
P(x_0,y)=x_0Q(y)+R(y).
\tag{10}
\]

If \(Q=0\), the hypersurface is a cone, already excluded. Otherwise projection away from the point is birational, with inverse \(x_0=-R(y)/Q(y)\) on the open set \(Q\ne0\). Rational parameters approximate any real point in that open set. Since a smooth real boundary patch cannot lie in the proper algebraic exceptional set, this again contradicts (8).

The cubic is also normal. [Colliot-Thélène–Salberger, *Arithmetic on some singular cubic hypersurfaces*, Proceedings of the London Mathematical Society 58 (1989), Propositions 1.2–1.3 and the proof on printed p. 521](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/CTSalberger.pdf) show that a geometrically integral nonconical cubic singular in codimension one has a rational linear maximal singular component. Such a component has a rational point, which was just excluded. Thus \(Y\) is regular in codimension one; the hypersurface property supplies \(S_2\), and Serre's criterion gives normality.

These restrictions concern the auxiliary cubic \(Y\) in divisor-class space, not the singular locus of the threefold \(Z\).

## Reducible cubic

Suppose \(P\) is reducible over \(\mathbf Q\). Write

\[
P=LQ
\]

with \(L\) rational linear and \(Q\) rational quadratic. Change both signs so that \(L(e)>0\) and \(Q(e)>0\) at an ample \(e\). Hyperbolicity of \(P\) makes \(Q\) hyperbolic with respect to \(e\). Thus \(Q\) has one positive direction, nonpositive orthogonal complement, and possibly a kernel. Write \(\Gamma_Q\) for its positive component containing \(e\). Then

\[
C=\Gamma_Q\cap\{L>0\}.
\tag{11}
\]

If \(v\in\ker Q\) has \(L(v)\ne0\), the line \(e+tv\) stays in \(\Gamma_Q\) and meets \(L=0\). A neighborhood of that intersection in the rational hyperplane \(L=0\) contains rational points and lies on \(\partial C\), a contradiction. Hence \(L\) annihilates \(\ker Q\). But then every kernel direction gives a line in \(C\), and both signs of that direction lie in its closed cone, contrary to pointedness of the nef cone. Therefore \(Q\) is nondegenerate.

For the same rational-hyperplane reason, \(L=0\) cannot meet \(\Gamma_Q\) at all. Thus the halfspace in (11) is redundant and \(C=\Gamma_Q\). When \(r>1\), \(Q\) has Lorentz signature \((1,r-1)\). Meyer's theorem says that an indefinite rational quadratic form in at least five variables has a nonzero rational zero; see its explicit statement in [Davenport, *Indefinite quadratic forms in many variables*, Mathematika 3 (1956), introduction](https://doi.org/10.1112/S0025579300001741). One of the two rays of that zero lies in \(\partial\Gamma_Q=\partial C\), a contradiction. Therefore

\[
P\text{ reducible over }\mathbf Q\quad\Longrightarrow\quad r\le4.
\tag{12}
\]

Repeated factors cause no omitted high-rank case. A repeated factor of a rational cubic is a rational linear factor, so \(P=L^2M\) with rational linear \(L,M\). Nondegeneracy of its Hessian forces \(r\le2\). If \(r=2\), its positive components have rational boundary rays; if \(L,M\) are dependent, the Hessian has rank one. Thus for a core with \(r>1\), \(P\) is squarefree.

## Geometric norm exception

Suppose \(P\) is irreducible over \(\mathbf Q\) but reducible over \(\overline{\mathbf Q}\). Its three geometric factors must be Galois-conjugate linear forms. Their span has dimension at most three, so the Hessian rank is at most three. Hence \(r\le3\).

At \(r=3\), the factors are independent. Normalize each to take value one at a rational ample class. Their ratios are real on real vectors by hyperbolicity, so the field of definition of a factor is a totally real cubic extension \(K/\mathbf Q\). The factor identifies \(V_{\mathbf Q}\) with \(K\), and

\[
P(v)=P(H)\,N_{K/\mathbf Q}(\ell(v)),\qquad \ell(H)=1.
\tag{13}
\]

This norm has no nonzero rational zero, although its real zero set has the three boundary hyperplanes of the positive-embedding cone. Such arithmetic behavior is compatible with the actual rank-three Klein core recorded in [core-chern-cone.md](core-chern-cone.md). No new geometric realization of arbitrary field norms is asserted.

## Sharp quadratic exception

The rank-four bound in (12) is sharp for the arithmetic and convex conditions used here. On \(\mathbf Q^4\), take

\[
P(t,y)=t\bigl(7t^2-y_1^2-y_2^2-y_3^2\bigr),\qquad
C=\{t>0:\ 7t^2>|y|^2\}.
\tag{14}
\]

This is a proper convex positive component, and the polynomial is hyperbolic there. Its Hessian is

\[
\begin{pmatrix}
42t&-2y^{\mathsf T}\\
-2y&-2tI_3
\end{pmatrix},
\]

which has signature \((1,3)\) for \(t>0\), by the positive Schur complement \(42t+2|y|^2/t\).

Nevertheless its boundary has no nonzero rational point. Clearing denominators would give \(y_1^2+y_2^2+y_3^2=7t^2\). For odd \(t\), this is impossible modulo eight. For even \(t\), reduction modulo four forces all \(y_i\) even, and descent reduces to the odd case. The hyperplane \(t=0\) meets the closure of \(C\) only at zero.

This is an explicit arithmetic cone, not a claimed CY intersection form. It shows why the convex/Hodge package and real isotropy alone cannot force rational boundary points in every low rank.

## Scope of the reduction

The factor cases and the geometrically integral case prove (1). Consequently every nonfibered smooth member admits an actual crepant contraction to a canonical core of Picard number at most eighteen, using the retained contraction construction. This conclusion does not bound the Picard number of the original smooth threefold: exceptional divisors can raise that number.

The argument supplies a uniform rank bound for the remaining targets, together with strong restrictions on their cubic forms. It does not bound the integral coefficients of those forms, an ample Cartier cube, or the number of core isomorphism or deformation classes. In particular the primitive degree problem at Picard number one is unchanged. The inherited bounded Chern-null sector and the Klein example keep their previous attribution and evidence status.
