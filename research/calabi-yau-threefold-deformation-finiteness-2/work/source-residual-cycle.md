# The residual cycle outside the divisorial fiber

Date: 2026-10-28. Status: exploratory deduction and a local incidence calculation, awaiting independent review. This continuation leaves the frozen [multiple-support note](source-multiple-tangent.md) unchanged. Its actual-kernel theorem concerns residual components outside the full divisorial support. Its local example is not a global Calabi–Yau or Fourier–Mukai construction.

## Result

Retain the actual ideal-kernel setting of [the singular-tangent note](source-singular-tangent.md). In particular \(p:\mathcal Z\to X\) is the proper transposed projection from an integral locally complete-intersection fourfold to a smooth threefold. Its ordinary fibers are generally smooth integral curves in the bounded parameter pair \((Y,H)\), with polynomial \(dn-b\) and \(d\le K\).

At a noncommon nonflat source point \(x\), write the restricted incidence ideal locally as

\[
I_{\mathcal Z_x}=(ha,hb),
\qquad S=(h),\qquad I_C=(a,b).
\tag{R1}
\]

Here \(S\) is the full effective Cartier divisorial fiber and \(C\) the residual locally complete-intersection curve. No regular tangent section is assumed. Define

\[
I_{C_{\mathrm{out}}}=I_C:I_S^{\infty},
\qquad
[C_{\mathrm{in}}]=[C]-[C_{\mathrm{out}}].
\tag{R2}
\]

Thus \(C_{\mathrm{out}}\) is the closure of the residual part outside \(S\), retaining its scheme multiplicities. The second expression records the remaining effective curve cycle, supported in \(S\); it does not replace the full residual scheme by a disjoint union.

**Theorem.** Let a source arc through \(x\) have generic point in the ordinary locus, and let \(\Gamma\subset Y\) be the flat limit of its ordinary transposed curves. At the generic point of every component of \(C_{\mathrm{out}}\), the schemes \(\Gamma\) and \(C\) agree. Consequently

\[
[\Gamma]=[C_{\mathrm{out}}]+Z_{\mathrm{extra}},
\qquad Z_{\mathrm{extra}}\text{ effective},
\qquad
\boxed{H C_{\mathrm{out}}\le d\le K.}
\tag{R3}
\]

The coefficient of each outside component in \([\Gamma]\) is exactly its generic length in \(C\), rather than merely at least its reduced multiplicity. The theorem does not assert \([C_{\mathrm{in}}]\le[\Gamma]\). The local model below shows that this latter inclusion can fail while retaining a normal integral incidence, flat connected nodal original fibers, generally smooth fibers, and integral general transposed fibers.

## Flatness away from the surface

Take a closed point \(y\in C\setminus S\). The local equation \(h\) is a unit, so (R1) reduces to \((a,b)\). The fiber of \(p\) has dimension one at \((x,y)\). The local ring of \(\mathcal Z\) is Cohen–Macaulay, because \(\mathcal Z\) is a local complete intersection. At these closed points,

\[
\dim\mathcal O_{\mathcal Z,(x,y)}=4
=3+1
=\dim\mathcal O_{X,x}
+\dim\mathcal O_{\mathcal Z_x,(x,y)}.
\tag{R4}
\]

Since \(X\) is smooth, miracle flatness makes \(p\) flat at \((x,y)\); see [Stacks Project, Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R4). Flatness is open. In particular it holds on a neighborhood of the generic point of every residual component not contained in \(S\).

Base change to the chosen source arc \(\operatorname{Spec}A\to X\), where \(A\) is a discrete valuation ring with parameter \(t\). The scheme-theoretic closure of the generic ordinary curve inside \(Y\times\operatorname{Spec}A\) is obtained by saturating the incidence ideal by \(t\). It is flat over \(A\): its coordinate modules have no \(t\)-torsion. Properness of \(Y\) then gives a flat limit \(\Gamma\) with the same Hilbert polynomial and degree \(d\).

On the flat neighborhoods just found, the base-changed incidence already has no \(t\)-torsion. Saturation changes nothing there. Thus its special fiber agrees with \(\Gamma\) near each outside generic point, and that fiber is exactly \(C\) by (R1). This proves the generic-length assertion and (R3).

The saturation in (R2) removes the primary components of \(C\) supported inside \(S\). Since a locally complete-intersection curve has no embedded associated points, the remaining generic lengths are unambiguous. The proof also permits a nonreduced outside component, intersections between outside and contained components, and zero-dimensional gluing data at those intersections. It bounds the outside cycle degree; it supplies no Euler-characteristic or regularity bound for the whole residual scheme.

## A contained residual curve can leave the flat limit

The following is an explicit local incidence model. The two projections have the local geometric properties used above, but no projective Calabi–Yau realization or derived equivalence is asserted.

Use source coordinates \((u,v,w)\), parameter coordinates \((h,c,z)\), and an integer \(N\ge1\). Put \(q(c)=c^2+c\), and take the parameter open set

\[
z(c+1)\ne0,
\qquad
24^4h^4c^5+15^5z^4\ne0.
\tag{R5}
\]

This open set contains the whole surface \(h=0\) subject to \(z(c+1)\ne0\). Define the incidence by

\[
f=u+u^2-h^Nq(c)-zv-hcv^2-hv^6=0,
\qquad
g=vw-h^{2N}z=0.
\tag{R6}
\]

At the source origin, the restricted ideal is

\[
(h^Nq(c),h^{2N}z)
=h^N(c,h^N),
\tag{R7}
\]

where the equality uses the two units in (R5). Therefore

\[
S=N\{h=0\},
\qquad C=(c,h^N),
\qquad [C]=N[D],\quad D=\{h=c=0\}.
\tag{R8}
\]

The source gradient of \(f\) at the origin is \(du-z\,dv\), and that of \(g\) is zero. With residual pair \((q(c),h^Nz)\), the first-order determinant is a multiple of

\[
h^Nz(\xi_u-z\xi_v),
\tag{R9}
\]

which is zero on the full Cartier scheme \(S=(h^N)\). Thus this is precisely a passive component with a contained residual curve; its correction \(D_P=C\cap P\) on \(P=\{h=0\}\) is \(D\).

### The original family is flat and nodal

The algebra of \(vw-h^{2N}z\) is free over the parameter ring, with its usual monomial basis containing no simultaneous positive powers of \(v\) and \(w\). The equation \(f\) is monic of degree two in \(u\). Its quotient is therefore free of rank two over that algebra. This proves flatness over the parameter open set.

For \(h\ne0\), the original curve has \(v\ne0\), \(w=h^{2N}z/v\), and equation

\[
u^2+u=h^Nq(c)+zv+hcv^2+hv^6.
\tag{R10}
\]

A singular point has \(u=-1/2\) and vanishing first derivative of the right side in \(v\). Failure of an ordinary node would also require

\[
z+2hcv+6hv^5=0,
\qquad 2hc+30hv^4=0.
\]

These imply \(c=-15v^4\) and \(h=z/(24v^5)\), contradicting the second condition in (R5). Hence every singularity is an ordinary node. The polynomial defining the double cover of the \(v\)-line is not a square: a square cubic with zero \(v^5,v^4,v^3\) coefficients cannot have the nonzero \(v\) coefficient supplied by \(z\). Thus this curve is integral and connected. Its general projective completion is a smooth genus-two curve, by the six simple branch points of the degree-six double cover.

For \(h=0\), eliminate \(v=(u+u^2)/z\). The remaining equation is \(u(u+1)w=0\). It is the connected union of three smooth affine lines, with ordinary nodes at \((u,w)=(0,0)\) and \((-1,0)\). All original fibers are therefore connected reduced nodal curves, smooth generally.

### The total incidence is normal and the second projection is dominant

When \(h\ne0\), also \(v,w\ne0\), and the derivatives of \((f,g)\) in \((z,w)\) have nonzero determinant \(-v^2\). Thus the total incidence is smooth there. On \(h=0\), it is smooth unless \(v=w=0\) and \(u\in\{0,-1\}\). This exceptional locus has dimension two in the four-dimensional local complete intersection. The incidence is regular in codimension one and Cohen–Macaulay.

Its \(h\ne0\) open set is integral: after substituting \(z=vw/h^{2N}\), solve the first equation for \(w\), using coordinates \((h,v,u,c)\). Flatness over the parameter ring makes \(h\) a nonzerodivisor, so there are no additional components on \(h=0\). Consequently the total incidence is integral and normal.

For a general fixed source point with \(vw\ne0\), the transposed fiber has

\[
z=\frac{vw}{h^{2N}},
\qquad
c^2+(1+v^2h^{1-N})c
=\frac{u+u^2}{h^N}-\frac{v^2w}{h^{3N}}-v^6h^{1-N}.
\tag{R11}
\]

It is a double cover of an open subset of the \(h\)-line, with nonsquare discriminant for general source point, and hence is integral. This also proves dominance. For example, at \(N=2\) its discriminant, multiplied by \(h^6\), is

\[
h^6+(2v^2-4v^6)h^5+(v^4+4u+4u^2)h^4-4v^2w.
\tag{R12}
\]

It has six simple roots for general \((u,v,w)\), giving a genus-two projective completion. Thus the disappearance calculation does not depend on rational general curves in either projection. The original affine curve determines the three parameters generically from the coefficients of \(v^6,v^2,v\) in (R10); generic repetition of the original members is not being used either.

## The actual flat closure in the model

Take the source arc \((u,v,w)=(t,t,t)\). Its geometric generic fiber is integral. Indeed, after multiplying its discriminant by \(h^{3N}\), making the base change \(t=\tau^N\), and writing \(h=\tau r\), the leading polynomial after division by \(\tau^{3N}\) is \(r^{3N}+4r^{2N}-4\). Its roots are nonzero and simple, so the discriminant has simple roots and is not a square. On the generic fiber, set

\[
s=\frac{h^N}{t},
\qquad z=s^{-2}.
\]

The equations become

\[
t=\frac{h^N}{s},
\qquad
c^2+c=
\frac{1-s^{-2}}{s}
+\frac{h^N}{s^2}
-\frac{c h^{N+1}}{s^2}
-\frac{h^{5N+1}}{s^6}.
\tag{R13}
\]

Let \(W\) be the surface with coordinates \((h,s,c)\), \(s\ne0\), given by the second equation in (R13), restricted to (R5). The resulting map to the incidence over the arc is finite: \(s\) satisfies the monic equation \(s^2-z^{-1}=0\), and \(s^{-1}=zs\). It is an isomorphism over \(t\ne0\), where \(s=h^N/t\). Its image is therefore the scheme-theoretic flat closure of the generic transposed curve.

On \(W\), the equation \(t=h^N/s\) shows that the special fiber has generic multiplicity \(N\) along \(h=0\). The reduced special curve maps birationally onto

\[
F:\quad h=0,
\qquad q(c)^2=z(1-z)^2.
\tag{R14}
\]

Indeed \(s=(1-z)/q(c)\) away from its finitely many indeterminacy points. The curve is integral: its birational presentation \(c^2+c=s^{-1}-s^{-3}\) has discriminant \((s^3+4s^2-4)/s^3\), with an odd pole at \(s=0\), and is not a square. At its generic point the finite birational map preserves the Cartier divisor cycle of \(t\). Hence the special flat-limit cycle in this parameter open set is exactly

\[
\boxed{[\Gamma]=N[F],\qquad [C]=N[D],\qquad D\not\subset F.}
\tag{R15}
\]

In fact \(D\cap F\) in this open set has \(z=1\); \(D\) is not a component of the limit. Multiplicity has been retained on both sides. No reduction of the residual scheme or omission of a scheme-theoretic intersection is responsible for its disappearance.

This is a local incidence calculation. It does not construct a projective compactification satisfying the same everywhere-nodal family, strict Calabi–Yau conditions, a common point, or a Fourier–Mukai equivalence. It therefore proves no unboundedness assertion for actual source point objects. What it rules out is a proposed purely local proof that nodality, normality, and the two projections alone force every contained residual cycle to persist in an ordinary flat limit.

## The remaining global input

The proven degree budget is \(HC_{\mathrm{out}}\le K\). When a regular first-order tangent section exists on the whole \(S\), the separate [excess-fiber theorem](source-excess-fiber.md) gives the stronger \(HC\le K\); its regularity hypothesis is what supplies the positive residual-cycle identity there.

For a passive component with a contained residual curve and no such section, the explicit correction remains

\[
D_P=C\cap P,
\qquad \mathcal O_P(S+D_P)\text{ globally generated},
\]

as proved in [source-singular-tangent.md](source-singular-tangent.md#the-residual-intersection-of-a-passive-component). The new degree budget does not bound this \(D_P\). A global line-bundle transfer, a normal-direction intersection argument, or an additional consequence of the actual point-object deformation algebra is still needed. The inequality \(HC\le K\) cannot be substituted for that missing step without proving it under the present hypotheses.
