# Equidimensional K3 cap ray bound through a divisorial MMP

Date: 2026-10-27. Status: a complete arbitrary-rank generator bound under the two explicit hypotheses below. The proof separates actual source boundedness from control of its contractions. Additional conic-base and vertical-trace reductions identify what remains when those hypotheses fail. New deductions await separate mathematical review.

## Result

Let \(W\) be a smooth rationally connected projective threefold with a smooth anticanonical K3 surface \(S\), and write

\[
L=-K_W,\qquad L|_S=mF,
\qquad m>0,
\tag{1}
\]

where \(F\) is primitive, nef, and isotropic. The established [nef isotropic cap theorem](nef-isotropic-k3-cap-bound.md) makes \(L\) globally generated, with \(L^3=0\) and \(\nu(L)=2\). Its actual connected anticanonical morphism is

\[
g:W\longrightarrow Z,\qquad L=g^*M,
\tag{2}
\]

where \((Z,M)\) is the normal surface of minimal degree described in [the joint trace note](nef-k3-cap-joint-trace-bound.md).

Assume:

* Every fibre of \(g\) has dimension one.
* There exists a \(K_W\)-MMP whose birational steps are all divisorial contractions, followed by a Mori fibre space. In particular, their composition from \(W\) to the final total space is a morphism.

Then there is an absolute constant \(C\), independent of \(\rho(W)\), such that every extremal nef ray of positive \(L^2\)-degree contains an integral globally generated divisor \(D\) with

\[
\boxed{0<L^2D\le C.}
\tag{3}
\]

Consequently the joint trace theorem gives a qualitative uniform Hodge bound for the whole smooth K3-path branch whose two actual nef isotropic caps satisfy these hypotheses, with arbitrarily many internal links. This strengthens the accepted [Picard-rank-three theorem](nef-k3-cap-birational-ray-bound.md).

The proof has two separate statements of wider use. First, the final total spaces of arbitrary \(K\)-MMPs of these caps are bounded, even when flips occur; actual boundedness of the original cap follows when the composite map is a morphism. Second, an actually bounded family of caps with equidimensional anticanonical morphisms has bounded generated birational rays even for non-Q-Gorenstein Picard-one targets.

Neither statement identifies boundedness modulo flops with actual boundedness. Surface fibres of \(g\) remain an obstruction to the second statement, and flips remain an obstruction to the first statement's transfer back to \(W\).

## Final Mori model

Choose a smooth general \(B\in|2L|\). The pair

\[
(W,\tfrac12B)\text{ is }\tfrac12\text{-lc},
\qquad K_W+\tfrac12B\sim_{\mathbb Q}0.
\tag{4}
\]

Run any terminal \(K_W\)-MMP, with final Mori fibre space \(\varphi:X\to T\). Its termination in dimension three and existence of a fibre-space outcome apply because \(W\) is rationally connected. Denote the strict transform of \(B\) on every intermediate model by \(B_i\). A general choice contains none of the finitely many divisors contracted during the chosen program.

Pushing forward the principal relation \(2K_W+B\sim0\), and pulling it to a common resolution, shows that all pairs \((W_i,\frac12B_i)\) are crepant to (4). In particular,

\[
(X,\tfrac12B_X)\text{ is }\tfrac12\text{-lc},
\qquad K_X+\tfrac12B_X\sim_{\mathbb Q}0.
\tag{5}
\]

This assertion concerns the moving half-boundary supplied by the original generated anticanonical system. It does not follow for an arbitrary plt pair with boundary coefficient one.

The final bases \(T\) are bounded. A zero-dimensional base needs no argument, and a one-dimensional base is \(\mathbb P^1\). For a surface base, [Birkar, *Singularities on Fano fibrations and beyond*, Theorem 1.1](https://arxiv.org/html/2305.18770#S1) applies to (5), since \(-K_X\) is \(\varphi\)-ample. It gives an absolute \(\delta>0\) and a generalized log Calabi–Yau pair

\[
(T,B_T+M_T)\text{ generalized }\delta\text{-lc},
\qquad K_T+B_T+M_T\sim_{\mathbb Q}0.
\tag{6}
\]

The surface \(T\) is rationally connected. Theorem 1.7 of the same paper bounds rationally connected generalized uniformly lc log Calabi–Yau varieties up to isomorphism in codimension one. For normal surfaces, an isomorphism in codimension one is an isomorphism. Thus it gives actual boundedness of \(T\). No bounded Cartier index for the nef moduli part is being added to that theorem's hypotheses.

Choose a very ample \(A_T\) of uniformly bounded degree on these bases. For positive-dimensional \(T\), [Birkar, *Boundedness of Fano type fibrations*, Definition 1.1 and Theorem 1.2](https://arxiv.org/html/2209.08797) now applies to

\[
(X,\tfrac12B_X)\longrightarrow(T,A_T).
\tag{7}
\]

The dimension is three, the discrepancy bound is \(\frac12\), the log canonical divisor is pulled back from zero, and \(A_T-0\) is ample. Hence the actual varieties \(X\) are bounded. If \(T\) is a point, \(X\) is a terminal Fano threefold and BAB supplies the same conclusion.

Suppose the chosen program has only divisorial birational steps. Its composition is a projective birational morphism

\[
u:W\longrightarrow X.
\tag{8}
\]

Choose a uniformly bounded very ample divisor \(A_X\) on the bounded final total spaces. Apply [Han–Jiang, *Birational boundedness of rationally connected log Calabi–Yau pairs with fixed index*, Theorem 3.1](https://arxiv.org/html/2204.04946#S3.SS1) to the actual base-polarized morphism

\[
(W,\tfrac12B)\longrightarrow(X,A_X).
\tag{9}
\]

Relative bigness of \(-K_W\) is automatic for the birational morphism \(u\), and the remaining data are (4), dimension three, and the bounded degree of \(A_X\). Therefore the actual sources \(W\) are bounded. This argument permits arbitrarily many divisorial steps; it does not require bounds for their individual centres.

If flips occur, (8) is generally only a rational map. The last application is then unavailable. The bounded final model remains useful, but it does not establish actual boundedness of the initial source.

## Equidimensional source theorem

We now prove the independent statement needed to pass from bounded sources to bounded rays.

Consider any actually bounded collection of the smooth caps in (1), and assume that their anticanonical morphisms (2) are equidimensional. There is a constant \(C_0\), depending only on this collection, such that every birational contraction

\[
f:W\longrightarrow Y,
\qquad \rho(Y)=1,
\tag{10}
\]

whose exceptional prime divisors are all \(g\)-vertical has an integral nef and big ray representative \(D_0\) with

\[
0<L^2D_0\le C_0.
\tag{11}
\]

Moreover \(1536D_0\) is globally generated.

Actual boundedness of \(W\) gives a bounded family of the morphisms \(g\). Indeed, after finite smooth-family stratification, \(-K\) is a relative line bundle, cohomology and base change constructs its complete linear system, and the evaluation map is surjective on the relevant strata. Include the projective images and their hyperplane polarizations in this family. Fix a relatively very ample divisor \(H\) on the source family. All degree bounds below refer to this bounded choice of \(H\).

### Anticanonical line

Push (4) to \(Y\). The principal relation gives a crepant klt pair \((Y,\frac12B_Y)\), even though \(K_Y\) itself may not be Q-Cartier. By [Hacon–McKernan, *Shokurov's rational connectedness conjecture*, Corollary 1.6](https://arxiv.org/pdf/math/0504330#page=2), every fibre of \(f\) is rationally chain connected. In particular the components of a one-dimensional fibre have rational normalizations.

For general smooth \(S\in|L|\), the same argument with coefficient one makes \((Y,S_Y=f_*S)\) plt. Hence \(S_Y\) is normal, and \(f|_S:S\to S_Y\) has connected fibres.

Fix \(y\in Y\). The reduced image \(g(f^{-1}(y))\) has dimension at most one: a surface component of the fibre is an exceptional prime, and is vertical by assumption. If this image contains a curve, a general hyperplane in \((Z,M)\) meets its reduced curve image in distinct points. The corresponding fibre of \(S\to S_Y\) is the disjoint union of nonempty subsets above those points. Connectedness forces that reduced curve image to be a single line:

\[
\boxed{M\cdot g(f^{-1}(y))_{\mathrm{red}}=1.}
\tag{12}
\]

If the fibre of \(f\) is one-dimensional, its general hyperplane intersection is zero-dimensional. Thus exactly one irreducible component has positive \(L\)-degree, and its degree is one. All other components have degree zero.

### Bounded exceptional surface

Let \(E\) be an exceptional prime of \(f\). Equidimensionality excludes \(g(E)\) being a point. If \(f(E)\) is a point, (12) says that \(g(E)\) is a line. The same is true when \(f(E)\) is a curve and its general ruling has positive \(L\)-degree. A hyperplane containing that line pulls back to an effective divisor containing \(E\), so

\[
H^2E\le H^2L.
\tag{13}
\]

If instead the general ruling over \(f(E)\) has \(L\)-degree zero, it is rational and is contracted by \(g\). Thus \(g(E)\) is in the discriminant of the genus-one morphism. The discriminant closed subsets form a bounded family in the bounded morphisms \(g\). A uniform multiple \(kM\) has a divisor containing every such discriminant; this follows, for example, from bounded regularity of its ideal after finite stratification. Therefore

\[
H^2E\le kH^2L
\tag{14}
\]

with uniform \(k\).

All these exceptional prime divisors are consequently integral surfaces of bounded degree in a fixed bounded projective family. Their Chow parameter spaces are of finite type. Resolving the finitely many total families over dense open strata, and repeating over the complements, gives bounded families of smooth resolutions of their normalizations, with the maps to \(W\) and \(Z\). The number of simultaneously chosen exceptional primes is bounded by \(b_2(W)\): their numerical classes are independent over \(Y\), by the negativity lemma.

### Bounded ruling

Suppose \(f(E)\) is a curve. Let \(r:\widetilde E\to E\) be a resolution of its normalization. After normalizing the centre and taking Stein factorization, write

\[
p:\widetilde E\longrightarrow C
\tag{15}
\]

for the induced ruling. A general fibre \(R\) is a smooth rational curve.

If \(L\cdot r_*R=0\), its image is a component of a fibre of \(g\). Such components have bounded \(H\)-degree in a bounded equidimensional morphism. Every image component of a special \(p\)-fibre has degree at most that of the whole fibre cycle, so these are bounded as well.

If the degree is positive, (12) gives \(r^*L\cdot R=1\). The line \(g(E)\) supplies a morphism \(q:\widetilde E\to\mathbb P^1\), with \(r^*L=q^*\mathcal O(1)\), and

\[
(p,q):\widetilde E\longrightarrow C\times\mathbb P^1
\tag{16}
\]

is birational: its degree is the degree one of \(q\) on a general \(p\)-fibre.

If \(C\) has positive genus, the rational ruling of \(\widetilde E\) is its unique ruled-surface ruling. Its primitive fibre class is determined by the image of the cup product of \(H^1(\widetilde E,\mathbb Z)\) in \(H^2(\widetilde E,\mathbb Z)\). Thus it is fixed integral topological data in a stratification of the bounded resolution families.

If \(C=\mathbb P^1\), (16) contracts a subset of the components of reducible fibres of the bounded morphism \(q\). There are uniformly finitely many such components. For a fixed contracted subset, its intersection orthogonal complement in \(H^2(\widetilde E,\mathbb Z)\) is the pullback of \(H^2(\mathbb P^1\times\mathbb P^1,\mathbb Z)\). The other ruling class is uniquely determined there by

\[
R^2=0,
\qquad R\cdot F_q=1,
\tag{17}
\]

where \(F_q\) is the fixed \(q\)-fibre class. Consequently these ruling classes also form finite integral topological data over the bounded parameter families.

In both cases their degrees against \(r^*H\) are uniformly bounded. Special fibre components have no larger degree, so their images in \(W\) belong to bounded curve families. This uses the actual two maps in (16), rather than a claim about all rational fibrations of an arbitrary bounded surface.

### Remaining curve

An irreducible \(f\)-contracted curve not contained in an exceptional divisor has \(L\)-degree zero. It is rational by the fibre theorem. If its degree were positive, deformation theory of its normalization in smooth \(W\) would give at least that many parameters after reparametrization. The deformed curves remain numerically trivial against a pullback ample divisor from \(Y\), hence remain contracted. They would sweep out an exceptional divisor through the curve, a contradiction.

Such a curve is therefore a component of a one-dimensional fibre of \(g\). Its \(H\)-degree is bounded. This step would fail in the presence of a surface fibre: a curve inside that surface need not be an irreducible component of the entire fibre.

### Integral kernel

For each exceptional divisor mapped to a point, impose the complete restriction condition

\[
H^2(W,\mathbb Z)/\mathrm{tors}
\longrightarrow H^2(\widetilde E,\mathbb Z)/\mathrm{tors}.
\tag{18}
\]

A line bundle on the smooth projective surface \(\widetilde E\) is numerically trivial exactly when its real first Chern class is zero. Thus (18) expresses precisely triviality on all curves of that exceptional surface. It avoids any assertion that bounded-degree curves uniformly span the Néron–Severi groups of bounded surfaces.

For the other exceptional loci, impose degree-zero conditions on their bounded curve classes. At most \(b_2(W)-1\) curve conditions, in addition to (18), are needed to cut out the full common kernel. It is

\[
\{D:D\cdot C=0\text{ for every }f\text{-contracted curve }C\}
=f^*N^1(Y)_{\mathbb R}.
\tag{19}
\]

The equality remains valid when \(Y\) is not Q-factorial. Indeed, an integral divisor numerically trivial over \(Y\) is relatively nef. Relative base point freeness for the klt pair (4) applies: its difference from the log canonical divisor is numerically trivial and nef over \(Y\), and relative bigness is automatic for a birational morphism. A multiple is relatively generated. Numerical triviality on connected fibres makes that multiple descend to a line bundle on normal \(Y\). This proves the rational equality, and then the real equality. Since \(\rho(Y)=1\), the kernel is one-dimensional.

The defining integral data have finitely many isomorphism types. Parameterize the bounded tuples of exceptional surfaces, their resolution maps, and the bounded curve tuples by schemes of finite type. Stratify their proper families and maps so that the integral cohomology groups, restriction maps, and cycle classes are locally constant. Include the integral functional

\[
\lambda_W(x)=c_1(L)^2\cdot x.
\tag{20}
\]

There are finitely many connected strata. Monodromy identifies the data by integral isomorphisms preserving this functional, so it does not change the possible primitive kernel degrees.

Rational connectedness gives \(H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0\). The exponential sequence identifies integral degree-two cohomology with line-bundle classes, modulo torsion for the numerical lattice. Choose the primitive integral generator of each one-dimensional kernel with the nef sign. The finitely many data yield a uniform upper bound on its positive value under (20), proving (11).

This primitive representative \(D_0\) is nef and big, being numerically a positive multiple of an ample pullback from \(Y\). The divisor \(D_0-K_W=D_0+L\) is nef and big. [Fujino, *Effective base point free theorem for log canonical pairs*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf) gives

\[
\boxed{|1536D_0|\text{ is base point free}.}
\tag{21}
\]

This proves the equidimensional source theorem.

## Full generator consequence

For caps admitting the divisorial program, the first part gives a single bounded collection of actual sources. Equidimensionality then supplies the uniform constant in (11). The [previous birational note](nef-k3-cap-birational-ray-bound.md) already bounds rays having a horizontal exceptional prime, by the equivalence with big pushed Weil boundary. Curve and surface targets are covered in [the joint trace note](nef-k3-cap-joint-trace-bound.md). Taking the maximum of these constants proves (3) for every positive-degree extremal nef ray.

The finite extremal-ray decomposition of an actual ample class, after subtracting a small positive multiple of \(L\), therefore yields

\[
H=xF+\sum_jy_jP_j,
\qquad x>0,\quad y_j\ge0,
\qquad 0<m(F\cdot P_j)\le C,
\tag{22}
\]

with integral globally generated nef boundary classes \(P_j\). This is the exact hypothesis of the joint trace criterion. For two such endpoint caps with distinct normal rays \(mF,nG\), it gives

\[
mn(F\cdot G)<2C^2,
\qquad E_{\mathrm{tot}}^2<4C^2.
\tag{23}
\]

The established ADE budget bounds all internal fixed-curve and isolated-point contributions. The uniform cap Betti bound and the common-ray theorem cover the rest of this whole-path branch. No explicit numerical Hodge constant is obtained from the qualitative boundedness inputs.

## Second conic contraction

There is also a direct geometric refinement at the first bad exit, independent of the general final-base theorem. It records which curves can prevent nefness on the second Mori base.

Suppose \(\pi:W\to X\) is the blowup of a smooth rational curve \(C\subset X\) with

\[
N_{C/X}=\mathcal O(-2)^{\oplus2},
\qquad M_X=-K_X,
\qquad L=\pi^*M_X-E.
\tag{24}
\]

Thus \(M_X\) is nef on every curve other than \(C\), and \(M_X\cdot C=-2\). Assume that a global Mori contraction \(\varphi:X\to T\) is a conic bundle. Its base is a smooth rational surface. The curve \(C\) is not contracted, since \(M_X\) is relatively ample. Put

\[
A=\varphi(C),\qquad a=\deg(C\to A),
\qquad \Delta=\text{the reduced discriminant}.
\tag{25}
\]

The standard conic identity and the blowup formula give the nef divisor

\[
Q=\varphi_*\pi_*L^2
=-4K_T-\Delta-aA.
\tag{26}
\]

For the conic identity and smooth-base hypotheses, see [Peternell–Serrano, *Threefolds with nef anticanonical bundles*, Section 1.5 and Lemma 1.6](https://arxiv.org/pdf/math/9802024#page=14). Nefness follows directly by intersecting \(L^2\) with the effective pullback of any curve on \(T\).

Every curve of negative anticanonical degree on \(T\), other than possibly \(A\), is impossible. Such a curve \(R\) would be a component of \(\Delta\), with \(R^2=-e<0\). Adjunction gives

\[
0\le Q\cdot R\le8-8p_a(R)-3e,
\tag{27}
\]

which contradicts \((-K_T)\cdot R=2-2p_a(R)-e<0\).

Suppose \((-K_T)\cdot A<0\), and write \(A^2=-e<0\), \(p=p_a(A)\), and \(\delta=\operatorname{coeff}_A\Delta\in\{0,1\}\). The first normal derivative of the section defining \(\varphi^*A\) is

\[
N_{C/X}=\mathcal O(-2)^{\oplus2}
\longrightarrow (\varphi^*A)|_C=\mathcal O(-ae).
\tag{28}
\]

If it is nonzero, then \(ae\le2\). But

\[
0\le Q\cdot A
\le8-8p-(4-\delta-a)e
\tag{29}
\]

then forces \(p=0\); the assumed negative anticanonical degree requires \(e\ge3\), a contradiction. Thus the derivative vanishes along generic \(C\), so \(C\) lies in the node of the general singular conic over \(A\).

A generic double-line fibre over a divisor would make the total space singular: in a local quadratic equation, its transverse derivative has a zero on the doubled line. Smoothness of \(X\) therefore makes the generic singular conic rank two, with a unique node defined over the function field of \(A\). Consequently \(a=1\) and \(\delta=1\). Equation (29) becomes \(0\le8-8p-2e\), and hence

\[
\boxed{A\text{ is smooth rational},\qquad A^2=-3\text{ or }-4.}
\tag{30}
\]

Thus \(-K_T\) is nef except possibly on this one curve. Under a \((-1)\)-curve blowdown, every new negative anticanonical curve is the image of \(A\). If it remains negative, its intersection with the contracted curve is zero, or is one when \(A^2=-4\); its image remains smooth with square \(-3\) or \(-4\). Iterating to a minimal rational surface gives \(\mathbb P^2\) or \(\mathbb F_e\) with \(e\le4\). The cap Betti bound bounds \(\rho(T)\), so the number of inverse point blowups is bounded. This is a direct proof that these bases are bounded, including infinitely near blowup centres.

The subsequent Fano-type fibration theorem bounds \(X\), and the birational morphism \(W\to X\) then bounds \(W\) by (9). This single bad exit followed by a Mori fibre contraction is a concrete special case of the divisorial-program hypothesis.

## Vertical transport through flips

The failure of a divisorial program does not invalidate the following exact boundary transport. Let \(f:W\to Y\) be an all-vertical birational contraction, and run a finite terminal \(K\)-MMP over \(Y\), allowing flips. Write \(S_i\) for the boundary transforms.

The compatible relations \(K_{W_i}+S_i\sim0\) make these plt pairs crepant to \((W,S)\). Every \(S_i\) is a Du Val K3 surface, with minimal resolution the original \(S\). To see this, adjunction gives a klt surface pair \(K_{S_i}+\operatorname{Diff}_i\sim_{\mathbb Q}0\). On its minimal resolution the quotient-surface discrepancies are nonpositive, so the canonical divisor is anti-effective. That resolution is birational to a K3 surface, whose blowups have effective canonical divisor. Intersecting with an ample divisor forces both effective expressions to vanish. The different is zero, and the resolution is the minimal K3.

All curves in \(\operatorname{Exc}(f)\cap S\) are \(F\)-vertical. For a divisorial component this follows from verticality and the fact that its image cannot equal \(g(S)\), since otherwise it would be a component of \(S=g^*g(S)\). For a small exceptional curve \(R\subset S\), its normalization is the smooth root contracted by \(S\to S_Y\). If \(d=mF\cdot R>0\), then

\[
0\longrightarrow\mathcal O(-2)
\longrightarrow N_{R/W}
\longrightarrow\mathcal O(d)\longrightarrow0,
\qquad \chi(N_{R/W})=d>0.
\tag{31}
\]

It deforms in the exceptional locus and sweeps a divisor whose anticanonical image contains \(g(S)\), contradicting the divisorial argument. Thus all the contracted boundary roots lie in \(F^\perp\), and their negative-definite rank is at most 18.

On a common resolution \(p:T\to W\), \(q:T\to W_i\), the negativity identity of the \(K\)-MMP gives

\[
p^*K_W=q^*K_{W_i}+E_i,
\qquad E_i\ge0.
\tag{32}
\]

Restrict to the strict boundary and push down to the fixed K3. If \(\nu_i:S\to S_i\) is its minimal resolution, this yields

\[
N_i=\nu_i^*(S_i|_{S_i})=mF+V_i,
\qquad V_i\ge0,\quad F\cdot V_i=0.
\tag{33}
\]

For scaling, let \(A_W\) be an integral ample divisor, \(H=A_W|_S\), and let \(A_i\) be its Weil transforms. Write the previous wall values as \(a_j\), so that \((A_j+a_jK_{W_j})\cdot R_j=0\). For \(t\ge a_j\) at every preceding step, the same negativity identity for \(A_W+tK_W\) gives

\[
\boxed{H=tmF+P_i(t)+Z_i(t),
\qquad Z_i(t)\ge0,\quad F\cdot Z_i(t)=0,}
\tag{34}
\]

where \(P_i(t)=\nu_i^*((A_i+tK_{W_i})|_{S_i})\). The sign follows because each preceding step is \((A_W+tK_W)\)-non-positive. These are the standard non-positive-model and scaling identities in [BCHM, Definition 3.6.1, Section 3.10, and Lemmas 3.6.2–3.6.3](https://arxiv.org/html/math/0610203v2).

Global nefness of \(P_i(t)\) remains a separate requirement. It follows if \(A_i+tK_{W_i}\) is globally nef, but relative nefness over \(Y\) does not imply it. When it is globally nef and has bounded-degree nef generators, the [vertical-root completion lemma](nef-k3-cap-birational-ray-bound.md) converts (34) into the joint trace decomposition, with the absolute factor \(465585120\).

There is also a uniform denominator refinement. Put

\[
Q_0=\operatorname{lcm}(1,\ldots,19)=232792560.
\tag{35}
\]

Every integral Weil divisor on the intermediate Q-factorial terminal models becomes Cartier after multiplication by \(Q_0\). A non-Gorenstein point lies on \(S_i\), since \(K_{W_i}=-S_i\). Its index-one cover restricts to a connected cyclic cover of the punctured Du Val surface germ, by [Prokhorov, Lemma 1.2.7](https://arxiv.org/html/alg-geom/9605002v1#S1). Its index therefore divides the determinant of that ADE intersection matrix. The rank is at most 18, so these determinants divide \(Q_0\). Theorem 1.2.5 of the same source identifies the local semi-Cartier class group of a terminal threefold point with the cyclic group generated by its canonical class. This gives the assertion for every Weil divisor.

For a wall \(t=a/b\) in lowest terms, a rational extremal curve of anticanonical degree at most six gives

\[
b\le6Q_0.
\tag{36}
\]

If \(P_i(t)\) is nef, then \(2bQ_0P_i(t)\) is integral and globally generated on the K3 surface. Thus the required multiplier at an individual wall is at most \(12Q_0^2\), independently of the number of preceding flips. However (34) gives

\[
F\cdot P_i(t)=F\cdot H,
\tag{37}
\]

so this denominator bound does not bound the primitive positive normal degree. It isolates the missing degree input rather than supplying it.

## Birational interaction with the bad curve

One immediate birational transition after (24) is also uniformly controlled. Suppose a Mori contraction \(\psi:X\to V\) blows down a divisor \(E_1\) to a smooth curve \(D\), and that the bad curve \(C\) is contained in \(E_1\).

Pushing the generated system \(|L|\) to \(X\) shows that \(|M_X|\) has base curve \(C\) and is generated away from it. A general ruling of \(E_1\to D\) has \(M_X\)-degree one. Since every anticanonical member contains \(C\) but not the whole divisor \(E_1\), the curve \(C\) is a section. Thus \(D=\mathbb P^1\), \(E_1\simeq\mathbb F_e\), and the negative intersection \(M_X\cdot C=-2\) makes \(C\) its negative section. Write \(f_1\) for the ruling class on this surface.

The normal sequence along \(C\), using \(\deg N_{C/X}=-4\), and adjunction give

\[
E_1|_{E_1}=-C-4f_1,
\qquad M_X|_{E_1}=C+(e-2)f_1.
\tag{38}
\]

Blowing up the Cartier curve \(C\subset E_1\) leaves its strict transform isomorphic to \(E_1\). On that strict transform,

\[
L|_{(E_1)_W}=(e-2)f_1.
\tag{39}
\]

Hence \(e\ge2\). A general anticanonical K3 surface meets \((E_1)_W\) in \(e-2\) disjoint ruling curves \(R_1,\ldots,R_{e-2}\). The root \(R=S\cap E\), where \(E\) is the exceptional divisor of \(\pi\), meets each \(R_j\) once. All these curves are \(F\)-vertical. Their intersection matrix has central diagonal \(-2\), \(e-2\) disjoint arms of square \(-2\), and intersection one along each edge. Negative semidefiniteness of \(F^\perp\) gives

\[
\boxed{2\le e\le6.}
\tag{40}
\]

The normal bundle of the new centre and its anticanonical degree are

\[
N_{D/V}=\mathcal O(-4)\oplus\mathcal O(e-4),
\qquad (-K_V)\cdot D=e-6.
\tag{41}
\]

Every other curve on \(V\) has nonnegative anticanonical degree, by \(\psi^*(-K_V)=M_X+E_1\). For \(e<6\), the possible remaining normal types are therefore \((-4,-2)\), \((-4,-1)\), \((-4,0)\), and \((-4,1)\). This shows why induction restricted to the original \((-2,-2)\) normal type is not closed. If the original \(g\) is equidimensional, (39) also rules out \(e=2\), which would give a surface fibre.

For \(e=6\), the connected primitive affine \(D_4\) cycle is the whole elliptic fibre:

\[
2R+R_1+R_2+R_3+R_4=F.
\tag{42}
\]

Indeed its square is zero and its support is connected; an effective multiple of the elliptic fibre has these coefficients only for multiplicity one. The boundary image on \(V\) contracts the four arms to \(A_1\) points. On its minimal K3 resolution the normal trace is

\[
mF+2R+\sum_{j=1}^{4}R_j=(m+1)F.
\tag{43}
\]

Now \(-K_V\) is nef by (41). The normal bundle on the Du Val boundary is generated, since its pullback in (43) is generated and the resolution has connected fibres. Rational connectedness gives \(H^1(V,\mathcal O_V)=0\), so boundary sections lift and the defining section generates away from the boundary. Therefore \(-K_V\) is globally generated, has cube zero and numerical dimension two, and a new general anticanonical member is a smooth K3 surface. This extreme transition returns to the nef isotropic cap class, with normal multiplicity increased by one.

## Remaining case

The new whole-path theorem permits arbitrary cap Picard rank, but its two hypotheses have distinct roles. A divisorial \(K\)-MMP transfers boundedness from the final Mori model to the actual cap. Equidimensionality then controls the curve and surface data defining every all-vertical Cartier contraction ray.

When flips occur, the final Mori total space is still bounded, and (34) still gives effective vertical trace corrections for a relative program. What is missing is an actual bounded source or a bounded positive-degree globally nef residual trace. The bounded Cartier indices do not supply that degree.

When \(g\) has a surface fibre, a small contracted curve can vary inside that surface without being a component of a one-dimensional bounded fibre. An exceptional surface can also have \(L\)-trivial rulings not constrained by the degree-one product argument. The present proof does not bound these possibilities merely from boundedness of the ambient source.

Together with the accepted Picard-rank-three, horizontal-exceptional, smooth-cone, and good-prefix reductions, these are sharper residuals for the original higher-rank vertical exit. No assertion that every cap admits the required divisorial program, no unrestricted Calabi–Yau Hodge bound, and no unbounded projective smoothable sequence is made.
