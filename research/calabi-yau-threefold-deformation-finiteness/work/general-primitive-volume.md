# Primitive volume and the log canonical Fano boundary

Date: 2026-10-22. Status: derived reduction and explicit obstruction to a proposed general boundedness route; independent review remains pending. The class is exactly the smooth strict projective Calabi–Yau threefold class of the [input problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). This note imposes no fixed second-Chern degree. It proves no uniform primitive-volume bound and constructs no new smooth Calabi–Yau deformation class.

## Result

For every Picard-number-one member \(X\), with primitive ample line bundle \(H\), the full section-ring cone produces a normal projective fourfold \(V\) satisfying

\[
-K_V=A\text{ is Cartier and ample},\qquad
(-K_V)^4=H^3,\qquad \rho(V)=1.
\tag{1}
\]

Here \(V\) is the projective cone, \(A=\mathcal O_V(1)\), and its unique singular point is log canonical with log discrepancy zero. The local divisor class group records the integral polarization:

\[
\operatorname{Cl}(\mathcal O_{V,v})
\simeq\operatorname{Pic}(X)_{\mathrm{tors}}.
\tag{2}
\]

Thus the arbitrary rank-one primitive-volume problem embeds into a precise isolated log canonical Fano-fourfold volume problem. In the torsion-free Picard subclass, all the cones in (1) are locally factorial. This construction does not require the primitive \(H\) to have sections in degree one, to be free, or to be normally generated.

The calculation also gives three genuine limitations of this route.

* On the natural smooth resolution of every such cone, no effective boundary makes the pair klt with nef negative log canonical divisor. The obstruction has an explicit negative intersection at least \(\epsilon H^3\) for any attempted \(\epsilon\)-lc boundary. More strongly, no projective birational model of the cone is of Fano type.
* Gorenstein, \(\mathbf Q\)-factorial, Picard number one, and an isolated log canonical vertex do not suffice for a volume bound: cones over the multiples \(mH\) of one fixed quintic have volume \(5m^3\) and local class group \(\mathbf Z/m\mathbf Z\).
* Even **factorial** Gorenstein log canonical Fano fourfolds of Picard number one have unbounded volume. Double cones over primitive Picard-one K3 surfaces give actual examples. Their non-klt locus is a line, so they do not eliminate the isolated-singularity condition retained by (1).

The remaining conjunction—dimension four, isolated non-klt locus, and control of the local divisor class group—is consequential. None of the examples below disproves boundedness for that conjunction or for the special cones in (1).

## Cone construction

First let \(X\) be any strict projective Calabi–Yau threefold and let \(L\) be any ample Cartier line bundle. Set

\[
R=\bigoplus_{n\ge0}H^0(X,nL),\qquad
V=\operatorname{Proj}R[t],\qquad \deg t=1.
\tag{3}
\]

The full section ring \(R\) is finitely generated and normal; it need not be generated in degree one. Kodaira vanishing, Serre duality and the two strict cohomology vanishings give

\[
H^1(X,nL)=H^2(X,nL)=0\qquad(n\in\mathbf Z).
\tag{4}
\]

The usual graded local-cohomology description therefore makes \(R\) Cohen–Macaulay. Its canonical module is

\[
\omega_R=\bigoplus_{n\in\mathbf Z}H^0(X,K_X+nL)\simeq R.
\]

Consequently \(R[t]\) is Gorenstein with canonical module \(R[t](-1)\). The geometric argument below verifies that \(A=\mathcal O_V(1)\) is an ample line bundle even without standard generation, and gives

\[
\omega_V\simeq\mathcal O_V(-1).
\tag{5}
\]

The divisor \((t=0)\) is \(X\), with \(A|_X=L\), so \(A^4=L^3\). This proves the volume identity without treating intersection degree as an unspecified section-ring invariant.

Let

\[
\pi:Y=\mathbf P_X(\mathcal O_X\oplus L)\longrightarrow X
\]

use the convention of one-dimensional quotients, and write \(S=\mathcal O_Y(1)\). The quotient to \(\mathcal O_X\) defines the negative section \(E\), while the quotient to \(L\) defines a disjoint positive section of class \(S\). The relevant identities are

\[
S=E+\pi^*L,\qquad E|_E=-L,\qquad S|_E=0,
\]

\[
K_Y=-2S+\pi^*L=-S-E.
\tag{6}
\]

The line bundle \(S\) is semiample: if \(mL\) is globally generated, the constant summand and \(H^0(X,mL)\) in \(H^0(Y,mS)\) generate \(mS\). Its full section ring is \(R[t]\), so it induces a contraction \(f:Y\to V\).

Here is a chart argument that retains the original ample \(L\). For a nonzero section \(s\in H^0(X,mL)\), let \(X_s=(s\ne0)\). The graded localization satisfies

\[
(R_s)_n=\Gamma(X_s,L^n)\qquad(n\in\mathbf Z).
\]

Indeed, a section on \(X_s\) extends over \(X\) after multiplication by a sufficiently high power of \(s\). These charts identify the punctured affine cone \(\operatorname{Spec}R\setminus\{v\}\) with the multiplicative torsor of \(L^{-1}\). The same localization in \(R[t]\) identifies \(V\setminus\{v\}\) with \(Y\setminus E\), the total space of \(L\). Thus \(f\) contracts exactly \(E\), and is an isomorphism elsewhere. On the chart \(t\ne0\), which is \(\operatorname{Spec}R\) and contains \(v\), the degree-one element \(t\) trivializes \(\mathcal O_V(1)\). Off \(v\), that sheaf is the line bundle induced by \(S\). Hence \(A\) is Cartier everywhere, \(f^*A=S\), and a positive multiple of \(A\) is very ample by the Proj construction. This proves ampleness as well.

The chart at \(v\) is Gorenstein by the canonical-module calculation, while its complement is smooth. Thus \(V\) is Gorenstein. Restricting (6) off \(E\), and extending the resulting equality of Cartier canonical divisors across the point \(v\), proves (5) and

\[
K_Y+E=f^*K_V.
\tag{7}
\]

Since \((Y,E)\) is a smooth pair with one smooth coefficient-one divisor, it is log canonical. Equation (7) proves that \(V\) is log canonical and that the log discrepancy of \(E\) over \(V\) is exactly zero. Away from \(v\), the cone is smooth. The vertex is not smooth, since a smooth point cannot have a divisorial valuation of log discrepancy zero. Thus

\[
\operatorname{Sing}(V)=\operatorname{Nklt}(V)=\{v\}.
\tag{8}
\]

The embedded-cone version of the resolution and class-group formulas is recorded in [Brevik–Nollet, *Geometric divisors in normal local domains*, Proposition 3.1(a)–(c)](https://arxiv.org/pdf/1606.01977#page=7). For the full section-ring cone, the same formulas follow directly from the resolution just constructed:

\[
\operatorname{Cl}(V)\simeq\operatorname{Pic}(X),\qquad
\operatorname{Cl}(\mathcal O_{V,v})\simeq
\operatorname{Pic}(X)/\mathbf Z[L].
\tag{9}
\]

To see this without assuming standard generation, remove the codimension-four vertex and use \(V\setminus\{v\}\simeq\operatorname{Tot}(L)\), whose Picard group is \(\operatorname{Pic}(X)\). For the local group, localization quotients by divisors avoiding \(v\). Their transforms avoid \(E\), so their classes on \(Y\) restrict trivially to \(E\). As \(\operatorname{Pic}(Y)=\pi^*\operatorname{Pic}(X)\oplus\mathbf Z[S]\) and \(S|_E\) is trivial, every such transform is an integral multiple of \(S\). Conversely the positive section avoids \(E\). The kernel is therefore exactly \(\mathbf Z[A]\), which corresponds to \(\mathbf Z[L]\) under the first isomorphism of (9).

If \(\rho(X)=1\), the second group is finite and the first has free rank one. Hence \(V\) is \(\mathbf Q\)-factorial and has Picard number one. If \(L\) is a primitive generator of a torsion-free Picard group, \(V\) is locally factorial, whether or not \(L\) is very ample. Replacing it by a multiple changes the local class group.

## Quantitative failure of a klt boundary

On \(Y\), let \(B\ge0\) be an effective real boundary and write

\[
B=aE+B_0,\qquad E\not\subset\operatorname{Supp}(B_0).
\]

If \((Y,B)\) is \(\epsilon\)-lc for \(\epsilon>0\), then \(a\le1-\epsilon\). Restricting (6) to \(E\simeq X\) gives

\[
-\left.(K_Y+B)\right|_E
=-(1-a)L-B_0|_E.
\tag{10}
\]

The divisor \(B_0|_E\) is effective. Intersecting with \(L^2\) on \(E\) yields

\[
-(K_Y+B)\cdot E\cdot\pi^*L^2
\le-\epsilon L^3<0.
\tag{11}
\]

A positive integral multiple of \(E\cdot\pi^*L^2\) is represented by an effective complete-intersection curve, using a free multiple of \(L\), so \(-(K_Y+B)\) is not nef. In fact the same proof only needs \(a<1\), and rules out every klt boundary, without specifying a common \(\epsilon\).

At the exact endpoint \(B=E\), the divisor becomes \(-(K_Y+E)=S\), which is nef and big with \(S^4=L^3\); the pair is lc and not klt. Thus the loss of positive log discrepancy is exactly where the arbitrary CY volume enters the weak-Fano construction. Adding a nef divisor \(M\) to the adjoint expression cannot repair (11), since its intersection with the displayed effective curve is nonnegative.

Nor can one repair the singular cone by adding an effective boundary: its valuation \(E\) already has log discrepancy zero, and adding an effective divisor can only decrease that discrepancy. Numerical semiampleness and existence of generalized minimal models do not change these intersection and discrepancy identities.

This is the missing hypothesis of [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=2), whose weak-Fano boundedness requires a fixed **positive** \(\epsilon\). The issue is not the size of a semiampleness exponent.

There is also a birational obstruction, so changing the resolution cannot evade the gap. Every projective variety \(W\) birational to \(V\) has a dominant rational map to \(X\), since \(Y\to X\) is a projective bundle. If \(W\) admitted an effective rational boundary \(\Delta\) making \((W,\Delta)\) klt and \(-(K_W+\Delta)\) nef and big, [Zhang, *Rational connectedness of log Q-Fano varieties*, Proposition 1](https://arxiv.org/pdf/math/0408301#page=2) would make its positive-dimensional rational image \(X\) uniruled. A smooth projective variety with a nonzero top holomorphic form is not uniruled; here \(H^0(X,K_X)=\mathbf C\). Thus **no projective birational model of the cone is of Fano type**. In particular, a sequence of birational MMP steps cannot turn this cone construction into the positive-discrepancy setting of BAB.

## Uniform realization of the primitive problem

Let \(\rho(X)=1\) and let \(H\) be any primitive ample lift of the generator of the free Picard group. Write \(\operatorname{Pic}(X)=\mathbf Z[H]\oplus T\), with \(T\) finite. Applying (3) directly with \(L=H\) proves (1)–(2). In particular, primitive ample cubes are uniformly bounded on all strict CY threefolds with \(\operatorname{Pic}(X)\simeq\mathbf Z\) **if and only if** anticanonical volumes are uniformly bounded on their locally factorial Gorenstein isolated-lc cones. The latter is an exact restricted Fano boundedness problem, not an application of BAB.

There is also a uniform embedded and local-multiplicity formulation. [Gallego–Purnaprajna, *Very ampleness and higher syzygies for Calabi–Yau threefolds*, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036#page=38) proves that \(8H\) is very ample and normally generated. Its Calabi–Yau definition has the two strict cohomology vanishings and does not impose simple connectedness. Applying (3) with \(L=8H\), (9) gives

\[
\operatorname{Cl}(\mathcal O_{V,v})
\simeq\mathbf Z/8\mathbf Z\oplus T,
\qquad (-K_V)^4=512H^3.
\tag{12}
\]

In particular, in the subclass \(T=0\), the following statements are equivalent:

1. Primitive ample cubes are uniformly bounded on all strict CY threefolds with \(\operatorname{Pic}(X)\simeq\mathbf Z\).
2. Anticanonical volumes are uniformly bounded on the cones (3) obtained from \(L=8H\) for those threefolds.
3. Hilbert–Samuel multiplicities at the isolated vertices of those cones are uniformly bounded.

The third equivalence holds because \(R\) is standard graded: the associated graded ring of its local ring at the homogeneous vertex is \(R\), and its multiplicity is the embedded degree \(L^3\). This is a local formulation of the same missing bound, not a theorem that isolated lc multiplicities are bounded.

For the primitive full section-ring cone, factoriality holds when \(T=0\), but the equality of Hilbert–Samuel multiplicity and \(H^3\) is not asserted unless the ring is standard graded. Passing to \(8H\) makes this last equality available for every primitive ample \(H\), at the cost of the precise order-eight factor in the local class group.

The [rank-one numerical reduction](numerical-route.md#rank-one-reduction) identifies the required primitive-volume bound with deformation finiteness in rank one. The cone construction therefore covers that entire subclass without imposing a construction format, a Hodge cutoff, or a fixed Chern pairing. It supplies a different location for the missing bound, not a proof of it.

## Actual unbounded isolated cone

Fix one smooth quintic \(Q\subset\mathbf P^4\), with \(\operatorname{Pic}(Q)=\mathbf Z[H]\) and \(H^3=5\). The original coordinate ring is normal and generated in degree one, so each Veronese embedding by \(mH\), \(m\ge1\), is also projectively normal. Let \(V_m\) be its projective cone. The preceding calculations give

\[
\begin{aligned}
&V_m\text{ is a Gorenstein, }\mathbf Q\text{-factorial lc Fano fourfold},\qquad \rho(V_m)=1,\\
&\operatorname{Sing}(V_m)=\operatorname{Nklt}(V_m)=\{v_m\},\\
&(-K_{V_m})^4=5m^3,\qquad
\operatorname{Cl}(\mathcal O_{V_m,v_m})\simeq\mathbf Z/m\mathbf Z.
\end{aligned}
\tag{13}
\]

These are actual normal projective varieties of unbounded anticanonical degree. In particular, retaining Cartier canonical divisor, Cohen–Macaulayness, \(\mathbf Q\)-factoriality, Picard number one and an isolated non-klt point does not extend BAB to \(\epsilon=0\).

Every hyperplane section in (13) is the same abstract quintic with a different polarization. Hence (13) is not a counterexample to the input problem. It also does not refute a bound with a fixed local class group: the growing factor \(m\) in (13) is exactly its order. This is why forgetting the integral polarization inside the cone construction would lose the original question.

## Actual unbounded factorial fourfold

Factoriality by itself is also insufficient in dimension four. For each \(d\ge2\), choose a complex K3 surface \(S_d\) with

\[
\operatorname{Pic}(S_d)=\mathbf Z[L_d],\qquad L_d^2=2d,
\]

with the ample sign of \(L_d\). Existence follows from [Morrison, *On K3 surfaces with large Picard number*, Corollary 1.9(i)](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf#page=5): the lattice generated by \(e+df\) embeds primitively in a hyperbolic-plane summand of the K3 lattice. The Picard-rank-one hypothesis eliminates the fixed-component, elliptic and divisibility exceptions in [Saint-Donat, *Projective models of K-3 surfaces*, §2.7 and Theorems 5.2 and 6.1](https://doi.org/10.2307/2373709), so \(L_d\) is very ample and normally generated.

Set

\[
R_d=\bigoplus_{n\ge0}H^0(S_d,nL_d),\qquad
Z_d=\operatorname{Proj}R_d[u,v],\qquad \deg u=\deg v=1.
\tag{14}
\]

The K3 vanishings \(H^1(S_d,nL_d)=0\) for all integers \(n\) and \(K_{S_d}\simeq\mathcal O_{S_d}\) show that \(R_d\) is normal, Cohen–Macaulay and Gorenstein with \(\omega_{R_d}\simeq R_d\). The affine cone class-group formula gives

\[
\operatorname{Cl}(R_d)=\operatorname{Pic}(S_d)/\mathbf Z[L_d]=0.
\]

Thus \(R_d\), and then \(R_d[u,v]\), are unique factorization domains. For the standard graded ring in (14), the divisor class-group sequence identifies \(\operatorname{Cl}(Z_d)\) with the group generated by its hyperplane class \(A_d\): the quotient is \(\operatorname{Cl}(R_d[u,v])=0\), and \(A_d\) has infinite order because it is ample. Since \(A_d\) is Cartier, every Weil divisor on \(Z_d\) is Cartier. Therefore

\[
\operatorname{Pic}(Z_d)=\operatorname{Cl}(Z_d)=\mathbf Z[A_d],
\qquad Z_d\text{ is locally factorial},\qquad \rho(Z_d)=1.
\tag{15}
\]

Adding two degree-one variables gives \(\omega_{R_d[u,v]}\simeq R_d[u,v](-2)\), and hence

\[
-K_{Z_d}=2A_d,\qquad
(-K_{Z_d})^4=16A_d^4=16L_d^2=32d\longrightarrow\infty.
\tag{16}
\]

The vertex is now the line \(\ell=\operatorname{Proj}\mathbf C[u,v]\). Each of its two standard affine neighborhoods is \(\operatorname{Spec}R_d\times\mathbf A^1\). The affine cone over \((S_d,L_d)\) is smooth away from its vertex and log canonical with discrepancy \(-1\), by the same zero-section calculation as (7), now in dimension three. Products with a smooth curve preserve this property. Off \(\ell\), the projective double cone is smooth. Consequently

\[
\operatorname{Sing}(Z_d)=\operatorname{Nklt}(Z_d)=\ell\simeq\mathbf P^1.
\tag{17}
\]

Equations (15)–(17) are an actual unbounded family of factorial Gorenstein lc Fano fourfolds of Picard number one. They show that controlling all local divisor class groups still does not replace positive log discrepancy if a positive-dimensional non-klt locus is allowed. Their general hyperplane sections remain singular cones over K3 surfaces, so they neither belong to the original CY class nor give isolated-vertex examples of (12).

## What a smoothing would supply

There is a precise sufficient extra hypothesis. Suppose a cone \(V\) in (3) admits a flat projective Gorenstein deformation over a smooth curve, with general fiber klt. Relative anticanonical ampleness holds after shrinking around the central fiber. Since the general fibers are Gorenstein, their discrepancies are integers; klt therefore makes them canonical, hence \(1\)-lc. Birkar's fixed-dimension boundedness then bounds their anticanonical volumes by a dimension-four constant \(B_4\). Flatness and the relative canonical line bundle preserve the fourth self-intersection, giving

\[
L^3=(-K_V)^4\le B_4.
\tag{18}
\]

For the primitive choice \(L=H\), such a deformation would imply \(H^3\le B_4\); for the embedded choice \(L=8H\), it would imply \(H^3\le B_4/512\). Thus a theorem providing these deformations for every primitive cone would settle the rank-one case. No such theorem is available here, and the unbounded cones (13) show that arbitrary polarized CY cones cannot all have this property. The birational obstruction above does not rule out a deformation, which changes the birational class.

The already proved [nonconical-extension obstruction](rank-one-nonextendability.md) supplies a separate warning when the original polarization is primitive and very ample: a nonconical projective fourfold extension requires \(H^3\le\frac83c_2(X)H\). The cone itself always exists, but neither that existence nor the accepted minimal-model input supplies a deformation to a nonconical or klt fourfold.

The new quantitative obstruction is therefore specific: the natural bridge to Fano boundedness lands exactly on a zero-log-discrepancy boundary, and no projective birational replacement can be of Fano type. The integral polarization survives in the local class group, and actual factorial examples show why the isolatedness condition cannot be discarded. A volume bound for the primitive isolated cones in (1), or a uniform deformation mechanism replacing them by klt Gorenstein Fanos, remains a genuine additional theorem.
