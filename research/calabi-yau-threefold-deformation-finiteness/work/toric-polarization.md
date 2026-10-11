# An obstruction for inherited anticanonical polarization

Date: 2026-10-12. This note studies one possible geometric realization of the [low-Chern section ring](low-chern-ring.md). The polarization is specified throughout: it is the restriction, or crepant pullback of the restriction, of the anticanonical line bundle of a Gorenstein toric Fano fourfold. An arbitrary ample divisor on a toric Calabi–Yau hypersurface is outside this assertion.

## Theoretical exclusion with an ample inherited class

**Proposition.** Let \(V\) be a normal projective Gorenstein toric Fano fourfold, let \(Y\in|-K_V|\) be a smooth connected threefold, and put \(H=(-K_V)|_Y\). Then

\[
c_2(Y)\cdot H\ne12.
\]

Consequently, suppose a general anticanonical hypersurface has a smooth crepant toric model \(X\to Y\subset V\), as in the four-dimensional reflexive-polytope construction. If the inherited class \(H\) is ample on \(X\), it cannot have \(c_2(X)\cdot H=12\). In particular it cannot be the very ample class of any of the proposed smoothings with degree \(210+42r\).

The proof below uses no enumeration of reflexive polytopes.

### The ambient singular locus

A smooth Cartier hypersurface in a variety cannot pass through an ambient singular point. Indeed, if a local ring \(R\) has a nonzerodivisor \(f\in\mathfrak m\) and \(R/(f)\) is regular of dimension three, then a lift of three generators of its maximal ideal, together with \(f\), generates \(\mathfrak m\). Hence \(\operatorname{edim}R\le4=\dim R\), so \(R\) is regular.

Thus \(Y\cap\operatorname{Sing}V=\varnothing\). Every positive-dimensional projective subvariety meets an effective ample divisor, so \(\operatorname{Sing}V\) is finite. All toric cones of dimensions at most three are therefore smooth. Write \(\Delta\subset M_{\mathbf R}\) for the anticanonical Newton polytope and \(P=\Delta^*\subset N_{\mathbf R}\) for its polar. The fan of \(V\) consists of cones over faces of \(P\).

On the smooth toric locus, the logarithmic tangent bundle for the toric boundary is trivial. Its standard boundary sequence gives

\[
c(T_V)=\prod_\rho(1+D_\rho).
\]

Adjunction for the anticanonical hypersurface gives

\[
c_2(Y)=\left.\sum_{\rho<\rho'}D_\rho D_{\rho'}\right|_Y
=\sum_{\sigma\in\Sigma(2)}[Y\cap V(\sigma)].
\]

Intersections unsupported on a two-dimensional cone are disjoint from \(Y\); any remaining excess intersection would be at an isolated singular torus fixed point. Every \(V(\sigma)\) here is a projective surface, so \(Y\cap V(\sigma)\) is a nonzero effective curve. Its degree against the ample Cartier class \(H\) is a positive integer. Therefore

\[
c_2(Y)\cdot H\ge|\Sigma(2)|=f_1(P)=f_2(\Delta).
\tag{1}
\]

### A small face count forces a simplex

**Lemma.** A four-dimensional polytope with at most twelve two-dimensional faces is a simplex.

**Proof.** Apply polarity and let \(Q\) be a four-polytope with at most twelve edges. Every vertex has degree at least four, so it has at most six vertices. With five vertices it is a simplex. With six vertices, exactly twelve edges are necessary and \(Q\) is simple. Its vertex–facet incidence count is \(4\cdot6=24\); every facet has at least four vertices, so \(Q\) has at most six facets. Five facets would again make it a simplex. Six facets would force all facets to be tetrahedra, making \(Q\) both simple and simplicial. Such a connected polytope of dimension at least three is a simplex: at a vertex, its neighbors are pairwise adjacent, already exhausting their allowed degree, so those vertices form an entire connected component of the graph. This contradicts six vertices. \(\square\)

Assuming \(c_2(Y)\cdot H=12\), (1) forces \(\Delta\), and hence \(P\), to be a simplex. In particular, the ambient fan is simplicial and has exactly five rays.

### The finite toric cover

Let \(v_0,\ldots,v_4\in N\) be the primitive ray generators and

\[
\sum_{i=0}^4w_iv_i=0,
\qquad w_i>0,
\qquad\gcd(w_0,\ldots,w_4)=1.
\]

Set \(N_0=\sum_i\mathbf Zv_i\). The same fan in \(N_0\) defines the well-formed weighted projective space \(W=\mathbf P(w_0,\ldots,w_4)\), and the lattice inclusion induces a finite toric morphism

\[
q:W\longrightarrow V,
\qquad \deg q=[N:N_0]=m\in\mathbf Z_{>0}.
\]

The rays remain primitive in both lattices, so this cover is unramified in codimension one and \(q^*(-K_V)=-K_W\). This description, including the interpretation of the index as the degree of the finite quotient, is given in [Kasprzyk, *Bounds on Fake Weighted Projective Space*, §2](https://arxiv.org/abs/0805.1008).

Every three-ray cone is smooth in \(N\), so it is smooth in its sublattice \(N_0\). Consequently \(W\) also has only isolated singularities. Equivalently, its weights are pairwise coprime: if two weights shared a divisor greater than one, their coordinate weighted projective line would be a positive-dimensional singular stratum. Put \(s=\sum_iw_i\). Because \(-K_W=\mathcal O_W(s)\) is Cartier, each \(w_i\) divides \(s\), and pairwise coprimality gives

\[
\prod_iw_i\mid s.
\tag{2}
\]

There are at most two weights greater than one, since three such pairwise coprime weights already have product greater than their sum plus two. With a single nonunit weight \(a\), (2) gives \(a\mid4\). With two nonunit weights \(a\le b\), it gives \(ab\le a+b+3\), or \((a-1)(b-1)\le4\); the only coprime pair that also satisfies divisibility is \((2,5)\). Thus, up to permutation, the complete list is

\[
(1,1,1,1,1),\quad
(1,1,1,1,2),\quad
(1,1,1,1,4),\quad
(1,1,1,2,5).
\tag{3}
\]

The cover \(q\) is étale over the smooth locus of \(V\) by purity of the branch locus. Hence \(\widetilde Y=q^{-1}(Y)\to Y\) is finite étale of degree \(m\), and \(\widetilde Y\) avoids the singular points of \(W\). In particular no singularity correction enters its Chern-number calculation.

### The final arithmetic contradiction

Let \(t=c_1(\mathcal O_W(1))\), understood as a rational divisor class on \(W\), and \(S_2=\sum_{i<j}w_iw_j\). On \(\widetilde Y\), weighted Euler and adjunction give

\[
c_2(\widetilde Y)=S_2t^2,
\qquad [\widetilde Y]=st,
\qquad \int_Wt^4=\frac1{\prod_iw_i}.
\]

Writing \(\widetilde H=q^*H=st|_{\widetilde Y}\), this yields

\[
mH^3=\widetilde H^3=\frac{s^4}{\prod_iw_i},
\qquad
m(c_2(Y)\cdot H)=c_2(\widetilde Y)\cdot\widetilde H
=\frac{s^2S_2}{\prod_iw_i}.
\tag{4}
\]

The four cases in (3) give the following exact values.

| Weight tuple | \(\widetilde H^3\) | \(c_2(\widetilde Y)\cdot\widetilde H\) |
|---|---:|---:|
| \((1,1,1,1,1)\) | 625 | 250 |
| \((1,1,1,1,2)\) | 648 | 252 |
| \((1,1,1,1,4)\) | 1024 | 352 |
| \((1,1,1,2,5)\) | 1000 | 340 |

If \(c_2(Y)\cdot H=12\), the required quotient degree is the last column divided by twelve. It is an integer only in the second row, where \(m=21\). That row would then force

\[
H^3=\frac{648}{21}=\frac{216}{7},
\]

contradicting integrality of the cube of a Cartier divisor. This proves the proposition.

For the asserted extension to a smooth crepant toric model, the map \(X\to Y\) is birational and \(Y\) is normal for a general nondegenerate anticanonical hypersurface. If the pulled-back anticanonical class is ample on \(X\), no curve can be contracted, so the map is finite. A finite birational map to the normal variety \(Y\) is an isomorphism. Hence \(Y\) itself is smooth and the proposition applies. The normal model and smooth threefold crepant construction are part of [Batyrev's reflexive-polytope construction](https://arxiv.org/abs/alg-geom/9310003).

## Ehrhart translation and boundary triangulation

For a four-dimensional reflexive Newton polytope with

\[
h^*_{\Delta}(z)=1+az+bz^2+az^3+z^4,
\]

its Ehrhart polynomial is \(E_\Delta(k)=\sum_{i=0}^4h_i^*\binom{k+4-i}{4}\). Subtracting consecutive values and comparing with Calabi–Yau Riemann–Roch gives

\[
H^3=2+2a+b,
\qquad c_2(X)\cdot H=2(22+4a-b).
\tag{5}
\]

These formulas also apply to the nef anticanonical pullback on a smooth crepant model. The section-count argument is [Braun, *Counting Points and Hilbert Series in String Theory*, §3](https://arxiv.org/html/1206.2236#S3). The candidate \((a,b)=(32+7r,144+28r)\) has \(b=4a+16\), and therefore gives exactly \(c_2\cdot H=12\).

If a reflexive polytope has a unimodular star triangulation, coning from its unique interior lattice point identifies its Ehrhart numerator with the \(h\)-polynomial of its boundary triangulation. A merely smooth complete toric fan with the desired underlying sphere does not establish such a realization: the ray coordinates must also form a reflexive polytope with a unimodular boundary triangulation.

As a separate published census-based exclusion, Braun's exhaustive computation in [§4](https://arxiv.org/html/1206.2236#S4) reports

\[
\frac{a_3}{a_1}\le\frac{84}{13}
\]

for every reflexive four-polytope, where the associated Calabi–Yau Hilbert polynomial is \(a_3k^3+a_1k\). The candidate has \(a_3/a_1=35+7r\), violating this bound. Thus its displayed boundary \(h\)-vector cannot come from a unimodular star triangulation of a reflexive four-polytope. This last exclusion uses the published exhaustive calculation; the ample-polarization proposition above does not.

## Census extension to the nef inherited class

One can exclude the value twelve throughout the reflexive construction by enumerating only the simplices. This is a separate result dependent on the complete published simplex list; its calculation and the reduction to that list are recorded here.

Let \(X\subset\widehat V\to V\) be a smooth general hypersurface in a maximal projective crepant partial toric model, and \(A=-K_V\), so \(H=A|_X\) means the pulled-back class. The ambient \(\widehat V\) is smooth along \(X\), and its possible isolated quotient singularities do not affect the following intersection calculation. Adjunction and the toric boundary formula give

\[
c_2(X)\cdot H
=\sum_{\tau\in\widehat\Sigma(2)}(\pi^*A)^2\cdot[V(\tau)].
\]

If the smallest original cone containing \(\tau\) has dimension greater than two, the surface \(V(\tau)\) maps to a subvariety of dimension less than two, so that term vanishes by the projection formula. An original two-cone is the cone over an edge \(E\subset\Delta^*\). Its subdivision has exactly \(\ell_{\mathbf Z}(E)\) basic two-cones, because it includes every lattice point of \(E\). Each resulting invariant surface maps birationally to the original surface. That surface has

\[
A^2\cdot[V(\operatorname{cone}E)]
=\operatorname{Vol}_{\mathbf Z}(\Theta),
\qquad \Theta=E^*\subset\Delta,
\]

the normalized area of its two-dimensional face polytope. Therefore

\[
c_2(X)\cdot H
=\sum_{\substack{\Theta\preceq\Delta\\\dim\Theta=2}}
\operatorname{Vol}_{\mathbf Z}(\Theta)
\ell_{\mathbf Z}(\Theta^*).
\tag{6}
\]

Every summand is a positive integer. The face-count lemma again implies that \(c_2(X)\cdot H=12\) is possible only when \(\Delta\) is a simplex; ampleness of \(H\) was not used in this reduction.

The [Kreuzer–Skarke data page](https://hep.itp.tuwien.ac.at/~kreuzer/CY/CYcy.html) states that each vertex-count archive contains all reflexive four-polytopes with that number of vertices. Its [five-vertex file](https://quark.itp.tuwien.ac.at/~kreuzer/V/v05.gz) supplies all 1,561 reflexive four-simplices. The [exact script](toric-simplex-c2-census.py) computes, for every record:

* The normalized four-volume by an integer determinant.
* Every polar vertex by rational linear algebra, checking integrality and the polar inequalities.
* The normalized area of each of the ten triangular faces as the gcd of its two-by-two minors, and the length of the complementary polar edge as the gcd of its coordinate differences.
* The sum (6), compared with the independent Riemann–Roch expression \(12(|\Delta\cap M|-1)-2\operatorname{Vol}_{\mathbf Z}(\Delta)\), using the archive's point count.

The [saved output](toric-simplex-c2-census.json) records 1,561 records, 1,561 agreements, and **zero records with \(c_2\cdot H=12\)**. The only simplex values at most 24 are 10 and 18. Thus (6), the face-count lemma, and this complete simplex census exclude twelve for every reflexive four-polytope, including the case where the inherited class is merely nef.

The compressed input has 27,835 bytes and SHA-256

```text
d4f54897e1e582dd979c825c9d7661e9135bf3c8dec9e7bcc3ad7776ecb354cb
```

It is retained only under the unit's temporary directory. To reproduce from the repository root:

```sh
mkdir -p research/calabi-yau-threefold-deformation-finiteness/temp
curl -L --fail 'https://quark.itp.tuwien.ac.at/~kreuzer/V/v05.gz' -o research/calabi-yau-threefold-deformation-finiteness/temp/toric-simplex-v05.gz
uv run python research/calabi-yau-threefold-deformation-finiteness/work/toric-simplex-c2-census.py
```

No full Kreuzer–Skarke download is involved. Completeness of the simplex input is inherited from the published classification and vertex-count archive, rather than established anew by this script.

## Scope

The exclusion concerns the chosen inherited anticanonical polarization. It neither excludes arbitrary polarizations on toric hypersurfaces nor proves that a projective smoothing of a Stanley–Reisner sphere must be toric. In particular, the general smoothability problem for the candidate section rings remains open.

The tempting stronger inequality \(c_2(X)\cdot H\ge24\) must not be assumed for nef anticanonical pullbacks: Braun's reflexive census contains \(a_1=5/6\), corresponding to \(c_2\cdot H=10\). Ampleness was used explicitly in the theoretical proof above.
