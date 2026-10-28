# Primitive Stanley–Reisner smoothing: global source and size obstruction

The strongest result of this source route is negative for a proposed intermediate bound: **smoothable projectively Gorenstein Stanley–Reisner schemes of simplicial three-spheres have unbounded vertex number, even when the supplied polarization on the smooth fiber is primitive**. A single smooth bicubic deformation class already gives such examples. This does not disprove unrestricted deformation finiteness: the Picard rank in the primitive construction is two, and a fixed small ample class remains available.

The arguments below give actual flat projective smoothings over algebraic curves. Their status is a complete argument from the cited theorems and the displayed calculations, awaiting any separately commissioned review. They do not rely on formal unobstructedness or on a topological smoothing of the underlying sphere.

## Source input

The following are the primary sources used, with the precise claims needed.

* Brun–Römer, [*Subdivisions of toric complexes*, arXiv:math/0401292v3](https://arxiv.org/pdf/math/0401292v3), 27 September 2004: Theorem 4.11 identifies the face ring of a multiple with a Veronese ring; Corollary 6.5 identifies the edgewise-subdivision ring with the initial algebra. For general toric complexes, Corollary 5.7 restricts regular subdivisions to a subcomplex, Theorem 5.11 identifies the radical of the initial ideal, and Proposition 5.13 makes the initial ideal itself radical under the stated integral-closure condition.
* Lam–Postnikov, [*Alcoved polytopes I*, arXiv:math/0501246v2](https://arxiv.org/pdf/math/0501246v2), 21 July 2006: §2.3 describes the affine type-A arrangement by integer difference hyperplanes and its unit simplices; Theorem 3.1 and the subsequent Gröbner-basis description give the compatible regular unimodular triangulation of an alcoved polytope.
* Altmann–Christophersen, [*Deforming Stanley–Reisner schemes*, arXiv:0901.2502](https://arxiv.org/pdf/0901.2502), Theorems 5.7 and 6.1: the former computes the complete first-order deformation dimension for every combinatorial three-manifold; the latter places the obstructions for polarized deformations in global sections of the local obstruction sheaf. These results are not vertex bounds or smoothing-existence theorems.
* Christophersen–Ilten, [*Degenerations to unobstructed Fano Stanley–Reisner schemes*, arXiv:1102.4521v2](https://arxiv.org/pdf/1102.4521v2), 2 February 2012: Theorem 5.3 gives vanishing of the whole \(T^2\) module for dual associahedra; Theorem 5.6 gives the corresponding smooth versal base. The complex indexed by \(n\) has dimension \(n-4\), so increasing this index does not give an unbounded series of three-spheres. Vanishing of an obstruction space also needs a smoothing direction before it yields smooth general fibers.

## Edgewise subdivision preserves projective smoothability

Let \(K\) be a simplicial three-sphere and let

\[
Z=\operatorname{Proj}\mathbb C[K]
\]

admit a flat projective smoothing whose smooth fibers are polarized strict Calabi–Yau threefolds \((X,L)\), with the central polarization \(\mathcal O_Z(1)\). For every integer \(r\geq1\), the \(r\)-fold edgewise subdivision \(\operatorname{esd}_rK\) also has an actual projective smoothing, and a smoothing can be chosen with smooth fibers \((X',L'^{\otimes r})\) in the original polarized deformation family.

Here is the algebraic argument, including the passage from two degenerations to one smoothing. Taking the \(r\)-th Veronese of the initial family re-embeds its fibers by the \(r\)-th power of the polarization. The edgewise initial-ideal theorem then degenerates its central fiber to

\[
Z_r=\operatorname{Proj}\mathbb C[\operatorname{esd}_rK].
\]

The transfer can be made explicit, so it does not assume arbitrary transitivity of smoothability. Work in the Hilbert scheme for this fixed \(r\), with the first family represented by \(h(u)\) and \(h(0)\) the re-embedded central fiber. The initial-ideal degeneration is given by a diagonal one-parameter subgroup \(\lambda(t)\). Embed the Hilbert scheme equivariantly in projective space by sufficiently high Plücker coordinates. Choose coordinate functions \(p_i(u)\) regular at \(u=0\), and let \(w_i\) be their integer weights under \(\lambda\). For an integer

\[
N>\max_iw_i-\min_iw_i,
\]

the coordinates of \(\lambda(t)h(t^N)\) are \(t^{w_i}p_i(t^N)\). Every term involving \(u\) has at least \(N\) extra powers of \(t\). Hence the lowest-weight nonzero constant terms give exactly the same limit as \(\lambda(t)h(0)\), namely \(Z_r\). For a general algebraic base curve, use a local parameter \(u\), form the algebraic base change \(u=t^N\), and normalize; the same valuation computation applies. In the two explicit pencil constructions below, \(h(u)\) is already defined over an open subset of the affine line.

The morphism from the punctured curve to the projective Hilbert scheme extends across its marked point, with limit \(Z_r\). Pulling back the universal family gives a flat projective family whose noncentral fibers are projective transforms of the original smooth fibers \(h(t^N)\). Shrinking the curve removes the finitely many other singular fibers. This proves the required compact smoothing directly.

For a fully explicit starting point take \(K=\partial\Delta^4\), so

\[
\mathbb C[K]=\mathbb C[x_0,\ldots,x_4]/(x_0x_1x_2x_3x_4).
\]

A pencil \(x_0x_1x_2x_3x_4+tF_5=0\), with general quintic \(F_5\), smooths the coordinate-hyperplane union to a smooth quintic threefold. Consequently every \(\operatorname{esd}_r\partial\Delta^4\) is smoothable to a quintic embedded by \(rH\). Directly from the quintic Hilbert function and intersection calculation,

\[
\begin{aligned}
f_0(\operatorname{esd}_r\partial\Delta^4)
 &=h^0(X,rH)=\frac{5r^3+25r}{6},\\
f_3(\operatorname{esd}_r\partial\Delta^4)
 &=(rH)^3=5r^3,\\
c_2(X)\cdot rH&=50r.
\end{aligned}
\]

Thus smoothable three-spheres have arbitrarily large size. Lefschetz gives \(\operatorname{Pic}(X)=\mathbb ZH\), so the supplied polarization has divisibility \(r\). This construction alone therefore cannot test boundedness with a primitive generator in Picard rank one. It also does not assert that every smoothing component of the same central scheme has nonprimitive polarization.

## A global toric-boundary mechanism retains primitivity

There is a broader mechanism than homothetic subdivision. Let \(V\) be a smooth projective toric fourfold, let \(D\) be its reduced toric boundary, and let \(L\) be an ample line bundle with lattice polytope \(P\). Suppose that the boundary section ring is the toric face ring of \(\partial P\), that \(\partial P\) has a regular unimodular triangulation using its lattice points, and that \(D\) has a polarized projective smoothing to a strict Calabi–Yau anticanonical divisor. The toric-complex initial-ideal theorem then gives a projective smoothing of the Stanley–Reisner scheme of that triangulated boundary to the same polarized deformation class. The explicit weighted Hilbert-scheme construction above supplies a single algebraic smoothing curve.

The following fixed ambient variety verifies all these conditions for an unbounded sequence of **primitive** polarizations. It illustrates the general mechanism; no classification of individual triangulations is involved.

Set

\[
V=\mathbb P^2\times\mathbb P^2,\qquad
D=\{x_0x_1x_2y_0y_1y_2=0\},\qquad
L_m=\mathcal O_V(m,1),\quad m\geq1.
\]

The boundary is anticanonical because \(-K_V=\mathcal O_V(3,3)\). A general pencil through its defining section smooths it to a bicubic threefold \(X\in|\mathcal O_V(3,3)|\). Adjunction gives \(K_X\simeq\mathcal O_X\); the standard restriction sequence and the cohomology of projective space give \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Thus these are strict projective Calabi–Yau threefolds.

For every \(k\geq0\),

\[
H^1\bigl(V,\mathcal O_V(km-3,k-3)\bigr)=0.
\]

Indeed \(H^1(\mathbb P^2,\mathcal O(a))=0\) for every integer \(a\), and Künneth applies. Hence the degree-\(k\) section spaces on every divisor in the pencil are the quotients

\[
H^0(V,\mathcal O_V(km,k))\big/
F_tH^0(V,\mathcal O_V(km-3,k-3)).
\]

These have constant dimension. They form the section ring of the relatively very ample \(L_m\) on the pencil. The ambient Segre–Veronese section ring is generated in degree one, so the quotient ring is also generated in degree one. This realizes the first degeneration in one fixed projective space for each \(m\).

The polytope of \(L_m\) is

\[
P_m=m\Delta_2\times\Delta_2.
\]

In degree \(k\), monomials surviving on \(D\) are exactly those with at least one zero exponent among the three \(x\)-coordinates or the three \(y\)-coordinates. They are precisely the lattice points of \(\partial(kP_m)\). Two surviving monomials multiply to zero exactly when their sum is interior, equivalently when their supports share no boundary face. This identifies \(R(D,L_m)\) with the toric face ring of \(\partial P_m\), including its multiplication, rather than merely identifying their Hilbert functions.

Use cumulative lattice coordinates to write \(P_m\) as

\[
0\leq u_1\leq u_2\leq m,
\qquad
0\leq v_1\leq v_2\leq1.
\]

This is an integral unimodular change of coordinates. All its defining walls are affine type-A integer difference hyperplanes, so the alcove triangulation applies. Restrict that regular unimodular triangulation to the boundary, obtaining a simplicial three-sphere \(K_m\).

The initial ideal here is squarefree, not just an ideal with squarefree radical: each unimodular simplex generates a saturated semigroup in its affine lattice, so the integral-closure condition of Brun–Römer Proposition 5.13 is satisfied. Their Corollary 5.7 and Theorem 5.11 then identify the exact initial algebra with \(\mathbb C[K_m]\). Thus \(\operatorname{Proj}\mathbb C[K_m]\) has the asserted compact projective smoothing to a bicubic polarized by \(L_m|_X\).

Write \(A,B\) for the restrictions of the two hyperplane classes to \(X\). Lefschetz gives

\[
\operatorname{Pic}(X)=\mathbb ZA\oplus\mathbb ZB.
\]

Therefore

\[
H_m=mA+B
\]

is primitive for every \(m\). Direct intersection calculations in

\[
A^*(V)=\mathbb Z[A,B]/(A^3,B^3),\qquad
[X]=3A+3B
\]

give

\[
\begin{aligned}
H_m^3&=9m(m+1),\\
c_2(X)&=(3A^2+9AB+3B^2)|_X,\\
c_2(X)\cdot H_m&=36(m+1).
\end{aligned}
\]

Since the second simplex has only its three lattice vertices, every lattice point of \(P_m\) lies on its boundary. Consequently

\[
f_0(K_m)=3\binom{m+2}{2},\qquad
f_3(K_m)=9m(m+1).
\]

Both tend to infinity, with the polarization primitive on every smooth fiber of the chosen smoothing. Each \(K_m\) is a sphere, so its Stanley–Reisner ring is Gorenstein with \(a=0\). This is an infinite collection of actual smoothable projectively Gorenstein presentations, not a collection of abstract Gorenstein rings with an unverified smoothing condition.

Every smooth bicubic belongs to the same smooth projective deformation family: use the connected open subset of smooth members of \(|\mathcal O_V(3,3)|\). Moreover \(A+B\) is always a primitive very ample class with

\[
(A+B)^3=18.
\]

Thus the unbounded supplied degrees reveal no growth of minimal ample degree or any intrinsic deformation invariant. Primitivity by itself does not repair this issue when the Picard rank is greater than one.

## General deformation criterion and remaining gap

For completeness, the global first-order formula from Altmann–Christophersen is

\[
\dim T^1_{\operatorname{Proj}\mathbb C[K]}
=11d_3+5e_3+3e_4+e_{\geq5}+c_{\geq6}
+5f_1^{(3)}+2f_1^{(4)}+h^2(K).
\]

Here \(d_3,e_3,e_4,e_{\geq5},c_{\geq6}\) count vertices whose links are respectively \(\partial\Delta_3\), \(\Sigma E_3\), \(\Sigma E_4\), \(\Sigma E_n\) for \(n\geq5\), or the listed cyclic-polytope boundary \(\partial C(n,3)\) for \(n\geq6\); \(f_1^{(j)}\) counts edges with \(j\)-gonal link. For a three-sphere \(h^2(K)=0\). Consequently absence of those exceptional links and of valency-three/four edges implies rigidity and excludes smoothing. This is a uniform combinatorial exclusion criterion, but the two constructions above show why it cannot become a blanket bound on smoothable size.

No source located in this route supplies either a uniform bound for **Picard-rank-one primitive** smoothings or an infinite sequence of such smoothings with growing primitive cube. The same is true of a sequence whose intrinsic deformation data grow. The missing condition is not compactness or algebraization in the examples above: both are established. It is an intrinsic growth certificate, or a theorem forcing large primitive rank-one presentations to have empty smooth locus.

For the main route, the safe conclusion is therefore: general cotangent calculations can exclude large regions of combinatorial space, but a proof of unrestricted finiteness cannot bound every supplied primitive Stanley–Reisner presentation. It must select a small polarization intrinsically, restrict to primitive rank one, or control the intrinsic deformation class by some other argument.
