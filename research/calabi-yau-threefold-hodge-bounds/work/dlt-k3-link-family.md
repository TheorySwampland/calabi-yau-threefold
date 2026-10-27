# A finite-type family for the singular K3 link

Date: 2026-10-27. Status: derived family construction, pending mathematical review. This note promotes the fixed-data result of [dlt-k3-link-polyhedral-grid.md](dlt-k3-link-polyhedral-grid.md). It uses that result unchanged, including its common-base assertion and its bound on hidden vertices. The conclusion is a finite-type proper family with marked boundaries. Projective boundedness is obtained after assembling the shortened central fiber, where the required coherent-cohomology vanishing is available.

## Result

Consider the actual canonical plt K3 links of the grid note. Suppose their marked minimal K3 surfaces, normal line-bundle data, defect curves, and coefficient choices belong to finitely many algebraic parameter families. The grid theorem then has the following family consequence:

> All separated proper marked links with these data occur in finitely many proper families of finite type over \(\mathbb C\). The two boundary embeddings and their reflexive normal modules are included in the marking.

Here a proper family is not asserted to carry a relative ample line bundle. The distinction matters because an individual internal link has \(h^2(\mathcal O)=1\).

The hypotheses on the marked data hold in the distinguished-ample-cap route of [dlt-k3-link-root-defect.md](dlt-k3-link-root-defect.md), after the cap-degree input of [dlt-k3-cap-degree.md](dlt-k3-cap-degree.md). There is a bounded number of nonzero-defect links after [dlt-k3-zero-link-contraction.md](dlt-k3-zero-link-contraction.md). Their proper marked families suffice for the gluing and smoothing argument of [dlt-k3-central-smoothing-bridge.md](dlt-k3-central-smoothing-bridge.md), as explained below.

Consequently, within that route, the underlying shortened central fibers form a bounded projective family, and all their smooth projective one-parameter smoothings have bounded Hodge numbers. This is conditional on the preceding derived geometric results about the actual links and cap. It is not a statement that every strict Calabi–Yau threefold admits a degeneration of this kind.

## Finite-type marked input

The preceding numerical argument supplies an ample integral class \(H\) on the common smooth K3 surface \(S\), an initial ample integral class \(A\), and effective rational defects \(E_j\), with uniform bounds on

\[
H^2,\qquad H\cdot A,\qquad H\cdot E_{\mathrm{tot}},
\qquad E_{\mathrm{tot}}=\sum_jE_j.
\tag{1}
\]

The positive lower bounds are \(H^2\ge2\) and \(A^2\ge2\). The number of curves in \(E_{\mathrm{tot}}\), their coefficients, and their denominators are bounded. Every exceptional curve of an end or intermediate quotient lies in that support. The actual positive normal classes are

\[
P_j=A+E_{\le j}.
\tag{2}
\]

These facts give finite-type marked data, rather than only a numerical list. For completeness, the relevant boundedness argument is as follows.

An ample K3 line bundle has very ample third power; see [Huybrechts, *Lectures on K3 Surfaces*, Chapter 2, Theorem 2.7](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Replace \(H\) by that bounded very ample power when constructing the parameter space, so the universal ambient bundle supplies \(H\) itself. The surfaces occur in finitely many polarized Hilbert families. A prime curve \(C\) of bounded \(H\)-degree satisfies

\[
-2\le C^2\le\frac{(H\cdot C)^2}{H^2}.
\tag{3}
\]

Its degree and arithmetic genus therefore give a finite list of Hilbert polynomials. Relative Hilbert schemes parameterize the labeled defect curves and their finite coefficient choices. The same applies to an effective divisor representing \(A\): it exists by Riemann–Roch and vanishing, and its degree and square are bounded by (1). On the Cartier-divisor locus its line bundle is universal. Passing to finitely many strata labels the root configurations and fixes their intersection matrices.

The integral normal-frame bundle is also bounded. A rational pullback normal has fractional coefficients only on its end's exceptional roots. Write a representative as

\[
q_0=Q_0+F_0,\qquad Q_0=\lfloor q_0\rfloor,
\quad 0\le\operatorname{coeff}_C F_0<1.
\tag{4}
\]

The possible coefficients of \(F_0\) have the common denominator \(\Lambda=\operatorname{lcm}(1,\ldots,20)\). The class of \(q_0\) is one of the signed classes (2). Equations (1)–(3), and Hodge index for mixed intersections, bound both \(|H\cdot Q_0|\) and \(|Q_0^2|\).

To see directly that these bounds parameterize \(\mathcal O_S(Q_0)\), let \(L\) be any integral class with such bounds and let \(h=H\cdot C\ge1\). Orthogonal decomposition with respect to \(H\) gives

\[
\frac{L\cdot C}{h}
\ge\frac{H\cdot L}{H^2}
-\sqrt{\frac{(H\cdot L)^2}{H^2}-L^2}
 \sqrt{\frac1{H^2}+2}.
\tag{5}
\]

One uniform integer \(k\) makes \(L+kH\) have positive square and positive intersection with every prime curve. It is ample by Nakai–Moishezon, and has an effective representative with bounded Hilbert polynomial. Another relative Hilbert construction therefore supplies the bundle \(\mathcal O_S(L)\). This also avoids a need to choose a universal bundle on a relative Picard stack.

After finite stratification, work over a smooth integral finite-type base \(T\), with a smooth projective K3 family

\[
p:\mathcal S\longrightarrow T,
\tag{6}
\]

the labeled relative Cartier curves, the required line bundles, and their finite fractional-coefficient choices. All subsequent constructions can be repeated on the lower-dimensional strata. Thus shrinking to a dense open at a step below means finite Noetherian induction, not omission of special members.

## Relative ADE contraction

Every quotient base in the grid theorem contracts an ADE subset \(R_1,\ldots,R_s\) of the marked curves. There are finitely many subsets. Let

\[
C=(-R_i\cdot R_j)_{ij},\qquad
b=C^{-1}(H\cdot R_i)_i,
\qquad H_R=H+\sum_i b_iR_i.
\tag{7}
\]

The inverse Cartan matrix has nonnegative entries. Thus \(H_R\) is nef and big, is zero precisely on the selected roots, and is positive on every other prime curve. Its denominators and numerical invariants are bounded. Choose an integral multiple \(L_R\).

This construction works on the entire stratum (6). The relative dualizing bundle of a K3 family is pulled back from \(T\): evaluation of the rank-one bundle \(p_*\omega_{\mathcal S/T}\) is a fiberwise isomorphism. Hence \(K_{\mathcal S}\) is numerically trivial over \(T\). The relative base-point-free theorem makes \(L_R\) relatively semiample. One may use the klt case of [Fujino, *Base point free theorems*, Theorem 2.1](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf).

The algebra \(\bigoplus_{n\ge0}p_*\mathcal O(nL_R)\) is finitely generated. Its positive graded pieces commute with fibers by Kodaira–Ramanujam vanishing on K3 surfaces; the degree-zero piece does also. Its relative Proj gives

\[
\rho_R:\mathcal S\longrightarrow\mathcal B_R.
\tag{8}
\]

Each geometric fiber is the normal Du Val K3 obtained by contracting exactly the selected roots. The graded pieces are locally free over \(T\), so the Proj is flat over \(T\). It is projective, with a relative ample bundle after taking a Veronese. This produces finitely many families of all quotient bases and their finite standard affine covers, independently of an ample linearization on an eventual link.

For each such affine chart \(W\subset\mathcal B_R\), put \(\mathcal S_W=\rho_R^{-1}(W)\). Refine the stratum so that each contracted root configuration is either included over \(W\) or excluded from it. The same finite refinement records whether each other marked curve meets \(\mathcal S_W\).

## Simultaneous section algebra

The main uniformity issue is the formation of infinitely many graded pieces. It can be resolved with finite graded modules.

Fix a chart \(W\) as above and a candidate rank-one polyhedral divisor on \(\mathcal S_W\). Its integral part may be expressed by a line bundle, so no common rational trivialization over all of \(T\) is necessary. For full character cone it has two rational evaluations

\[
D_+=\mathfrak D(1),\qquad D_-=\mathfrak D(-1),
\qquad D_++D_-\le0,
\tag{9}
\]

with \(\mathfrak D(n)=nD_+\) for \(n\ge0\) and \(\mathfrak D(n)=(-n)D_-\) for \(n\le0\). A one-sided end chart uses just one of them. After clearing the fixed coefficient denominator, their integral evaluations are line bundles. The necessary relative nefness is tested on the finitely many roots contracted over \(W\), so it is a finite numerical condition constant on a stratum.

Let \(L\) be either integral evaluation. The smooth total space \(\mathcal S_W\) has \(K_{\mathcal S_W}\) numerically trivial over \(W\). The morphism \(\rho:\mathcal S_W\to W\) is projective and birational, so every divisor is \(\rho\)-big. Consequently

\[
L\text{ is }\rho\text{-nef},
\qquad L-K_{\mathcal S_W}\text{ is }\rho\text{-nef and big}.
\tag{10}
\]

Relative base-point-freeness applies to the total family, and gives a relatively generated power of \(L\). An exponent need not be guessed separately at every surface. There is one exponent on the current finite-type stratum.

Choose a further common multiple \(r\) of the original denominators so that the relevant Veronese line bundles are generated. For one sign, write

\[
\mathcal O(\lfloor(rk+i)D\rfloor)
=F_i\otimes M^k,
\qquad F_i=\mathcal O(\lfloor iD\rfloor),
\quad M=\mathcal O(rD),
\quad 0\le i<r.
\tag{11}
\]

There are only finitely many residue bundles \(F_i\). Factor the semiample contraction as

\[
\mathcal S_W\xrightarrow{g}\mathcal C\xrightarrow{h}W,
\qquad M=g^*A,
\tag{12}
\]

where \(A\) is relatively ample for \(h\), taking another Veronese if needed. For every \(i,j\), the sheaf \(R^jg_*F_i\) is coherent. Relative Serre vanishing and the Leray spectral sequence identify, for large \(k\),

\[
R^j\rho_*(F_i\otimes M^k)
=h_*\bigl(R^jg_*F_i\otimes A^k\bigr).
\tag{13}
\]

The graded module on the right is finitely generated over the section algebra of \(A\). Adding its finitely many initial degrees proves finite generation of

\[
\bigoplus_{k\ge0}R^j\rho_*(F_i\otimes M^k).
\tag{14}
\]

Doing this for both signs gives a finitely generated \(\mathbb Z\)-graded algebra

\[
\mathcal A
=\bigoplus_{n\in\mathbb Z}
\rho_*\mathcal O(\lfloor\mathfrak D(n)\rfloor)
\tag{15}
\]

and finitely generated graded \(\mathcal A\)-modules

\[
\mathcal R^j
=\bigoplus_{n\in\mathbb Z}
R^j\rho_*\mathcal O(\lfloor\mathfrak D(n)\rfloor).
\tag{16}
\]

For (15), generators from its positive and negative subalgebras suffice. The same finite union of generators works for (16). Multiplication is the canonical inclusion supplied by the convexity inequality for \(\mathfrak D\). There are only finitely many \(j\); here the fibers of \(\rho\) have dimension at most one.

Apply generic flatness to \(\operatorname{Spec}_W\mathcal A\) and its finitely many coherent modules \(\mathcal R^j\). See [Stacks, Generic flatness](https://stacks.math.columbia.edu/tag/0529). On a dense open of \(T\), all their graded pieces are flat over \(T\), because each piece is a direct summand. This handles every degree at once.

Formation of all the pieces in (15)–(16) now commutes with passage to a fiber of \(T\). One can check this without a uniform vanishing claim for the fractional residue bundles: on affine opens of \(W\), a finite affine Čech cover of \(\mathcal S_W\) gives a complex of \(T\)-flat modules. Its cohomology modules are flat by (16), so tensoring with a residue field commutes with cohomology. The fiber algebra of (15) is therefore exactly

\[
\mathcal A_t
=\bigoplus_{n\in\mathbb Z}
(\rho_t)_*\mathcal O_{S_{W,t}}
\bigl(\lfloor\mathfrak D_t(n)\rfloor\bigr).
\tag{17}
\]

Finite Noetherian induction supplies a finite stratification with this property. In particular, finite generation on each individual K3 surface has been strengthened to finite presentation and simultaneous base change for the family algebra.

## Finite chart family

The grid note writes the actual vertex interval over a prime curve as

\[
[-q_{0,C}-E_C,-q_{0,C}].
\tag{18}
\]

Using (4), translate away the integral divisor \(Q_0\). The remaining endpoints belong to the finite set

\[
[-F_{0,C}-E_C,-F_{0,C}]
\cap\frac1\Lambda\mathbb Z.
\tag{19}
\]

Outside the marked support the coefficient is the forced singleton zero in these coordinates. Thus, on each of the finitely many quotient charts, there are finitely many possible two-evaluation data (9), with the integral part encoded by the bounded normal-frame bundle. The source and sink charts have the corresponding fixed one-sided evaluations.

Retain the candidates satisfying the relative-nef tests. The previous section constructs their algebras in finite-type families. Over an affine quotient chart, relative semiampleness gives semiampleness in the polyhedral-divisor construction. Birationality of the quotient resolution supplies the required bigness. The usual Altmann–Hausen construction therefore gives the relevant normal affine charts. The fiberwise identification (17) is the crucial assertion here; it prevents an unnoticed point ideal from entering a special fiber.

Every chart of every actual completion occurs in this finite chart family. Indeed, its GIT quotient is one of (8), the fixed affine cover of that quotient may be used, and its pulled-back polyhedral coefficients satisfy (19) and the relative-nef tests by the grid theorem. The canonical identifications of their dense torus torsors give a common marked rational function field. After shrinking and then stratifying, choose a common dense open torsor on which each of the finitely many charts agrees.

The zero sections in the one-sided end charts give the two marked boundaries. The grading and the finite residue construction also give their reflexive normal modules. These markings commute with fibers on the same finite stratification.

## Family overlap

It remains to construct the actual gluings uniformly, rather than choose an arbitrary new open subset at each parameter value.

For two charts \(X_a,X_b\), use the identity of the marked function field. Their maximal common isomorphism open is determined by the domains of this rational map and its inverse. These domains can be formed in a finite-type family after finite stratification.

Here is an explicit verification. On an affine parameter stratum, express each of the finitely many algebra generators for \(X_b\), as a rational function on \(X_a=\operatorname{Spec}R\), in the form \(g/h\). Such expressions exist at the generic point and spread after shrinking. The denominator may be assumed nonzero on every fiber. The regularity domain is

\[
\{x:g/h\in\mathcal O_{X_a,x}\}
=D\bigl((h):(g)\bigr).
\tag{20}
\]

The colon ideal is a kernel of a map between finite modules. Generic flatness applied to the relevant kernels and cokernels makes its formation commute with fibers. Intersect these finitely many domains, and do the same for the inverse map. Restrict further to the inverse image of its domain. This constructs the maximal common isomorphism opens \(O_{ab}\simeq O_{ba}\) with the correct fiberwise meaning. Noetherian induction again includes every special parameter.

Their cocycle condition is automatic from the marked function field: any composition of two local isomorphisms is again a local isomorphism of the same rational map, hence belongs to its maximal common domain. Every subset of the finite chart universe can thus be glued along its prescribed overlaps, giving a finite-type scheme over the stratum.

Separatedness can also be imposed by finite stratification. Let \(\Gamma_{ab}\) be the closure of the common rational graph in \(X_a\times_T X_b\). On a dense open of the parameter stratum its fibers are geometrically integral and equal to the corresponding graph closures. Repeat on the complement. The graph of \(O_{ab}\) is an open subset of \(\Gamma_{ab}\). Its complement is finite type, so its image in \(T\) is constructible. Removing that image is exactly the condition that the overlap graph be closed on the fibers. For the finitely many pairs this gives a finite constructible stratification on which the selected gluing is separated whenever its fibers are separated. On a retained stratum the complements are empty, so the relative overlap graphs themselves are closed.

Every actual separated completion is one of these gluings. In a separated variety, two charts with the given function-field marking agree on their maximal common isomorphism open: their maps agree on a dense open and therefore everywhere on that common domain. Conversely their actual intersection is such a domain. Thus neither an additional overlap choice nor a new gluing function remains.

## Proper member

The preceding construction produces finitely many separated finite-type families with geometrically integral fibers, including every proper completion of interest. Their proper members can be retained in finitely many proper families.

For this elementary step, take an integral parameter stratum and use [Nagata compactification](https://stacks.math.columbia.edu/tag/0F41) to place a selected family \(X\to T\) in a proper family \(\overline X\to T\). Replace the compactification by the closure of \(X\). At the generic point its fiber is geometrically integral. After shrinking, flattening and openness of geometric integrality make all its fibers geometrically integral, with \(X_t\) a dense open subset. Repeat this construction on the lower-dimensional complement.

On each resulting stratum,

\[
X_t\text{ is proper}
\quad\Longleftrightarrow\quad
X_t=\overline X_t.
\tag{21}
\]

Indeed a proper open subscheme of an integral separated proper variety is also closed, and density forces equality. The boundary \(\overline X\setminus X\) is closed in a proper family, so its image is closed in the parameter stratum. Its complement gives a proper family containing precisely the proper fibers there. Finite Noetherian induction yields the asserted finite list.

The end markings survive this restriction. A boundary is proper over the parameter base, and its map into the separated link family is the locally closed zero-section embedding constructed on the end charts; it is therefore a closed embedding. Flattening the finitely many marked families, when needed, preserves the finite-type conclusion.

This proves the proper marked-link assertion. It does not infer openness of projectivity for the individual links.

## Central gluing and smoothing

There is a useful strengthening of the sufficient input in the central-smoothing bridge note: proper marked component families suffice if their boundary surfaces have bounded projective polarizations and bounded actual normal degrees. Those boundary conditions are already present here.

For each end contraction (8), take a relative ample Cartier bundle on \(\mathcal B_R\), and a further very ample power. Its square and its intersection with the actual positive normal class range over finite bounded sets on the finite parameter families. The same assertion for the cap boundaries follows from the cap-degree note. Thus the polarized boundary data satisfy, on their minimal K3 resolutions,

\[
0<h\cdot P_j\le C
\tag{22}
\]

for one constant \(C\), and their \(h^2\) are bounded. No polarization on the whole internal threefold is used.

As in the central-smoothing bridge, write the Zariski decomposition of \(P_j=A+E_{\le j}\) as \(P_j=Q_j+N_j\). The elementary inequality \(N_j\le E_{\le j}\) gives

\[
Q_j^2\ge A^2\ge2,
\qquad h\cdot Q_j\le C.
\tag{23}
\]

An actual gluing identifies the two positive normal classes, hence their nef parts. For its lifted graph, Hodge index gives

\[
h_l\cdot\varphi^*h_r
\le\frac{2(h_l\cdot Q_j)(h_r\cdot Q_j)}{Q_j^2}
\le C^2.
\tag{24}
\]

The graph is a Du Val K3 with bounded polarized square and Hilbert polynomial. Consequently finitely many relative Hilbert schemes parameterize every actual boundary gluing. This argument applies to the bounded boundary families supplied by the proper marked links, just as it does to restrictions of ample bundles from bounded projective component varieties.

There are boundedly many components after zero-block contraction. Take the finite products and incidence loci of the proper marked component families and these graph families, and glue along the closed boundary embeddings. The pushout construction and the normalization exact sequence in the central-smoothing bridge yield finite-type proper flat central-fiber families. Their actual members have \(H^2(\mathcal O)=0\), and are projective.

Restrict to the \(H^2(\mathcal O)=0\) locus. At any projective fiber, an ample line bundle extends over an étale neighborhood by Picard smoothness; ampleness persists after shrinking. The resulting open images cover the projective-fiber locus. That locus is quasi-compact in the Noetherian parameter base, so finitely many such projective neighborhoods suffice. Hence the actual shortened central fibers are bounded projectively.

Finally the same vanishing extends a selected bounded polarization through every projective smoothing of each such central fiber. It embeds the nearby smooth fibers in a finite list of Hilbert schemes. Their Hodge numbers therefore take finitely many values. This step is precisely the first theorem of the central-smoothing bridge, and it is insensitive to unbounded transverse total-space exponents once the underlying shortened central scheme has been bounded.

## Scope

The family argument uses relative base-point-freeness on the smooth K3 parameter family, finite generation for finitely many residue sheaves, and generic flatness for their graded higher-direct-image modules. It does not assume global finite generation of a K3 Cox ring, a uniform cone theorem for arbitrary Calabi–Yau models, or invariance of ordinary Betti numbers under singular small modifications.

The geometric inputs remain exactly those of the preceding route: actual canonical plt links, their whole end cells, the common K3 quotient base, the finite hidden-vertex grid, bounded caps, and the distinguished initial integral ample class. Subject to those inputs, the former actual-small-model boundedness requirement is supplied in the proper marked form needed by the central argument. No separate nearby-cycle estimate at Du Val points is required for this conclusion.
