# Arithmetic selection at the nef null boundary

Date: 2026-10-27. Status: a derived rational-density theorem for the full intersection cubic and a local selection theorem for the actual nef cone. Independent mathematical review remains pending. No uniform Picard-rank bound or unrestricted deformation-finiteness theorem is obtained.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold, let \(\rho=\rho(X)\), and write

\[
V=N^1(X)_{\mathbb R},\qquad
C=\operatorname{Nef}(X),\qquad
F(D)=D^3.
\tag{1}
\]

The arithmetic input applies to the cubic on the **whole** numerical divisor space, rather than to a minimal rational envelope or a Chern hyperplane.

**Full-cubic density.** If \(\rho\ge19\), rational points are dense in the smooth real locus of the projective cubic \(F=0\).

**Local selection.** Assume \(\rho\ge19\), and let \(0\ne\alpha\in C\) satisfy \(\alpha^3=0\). Suppose a neighborhood of its ray meets only finitely many distinct supporting hyperplanes of big nef boundary faces. Then the ray of \(\alpha\) is a limit of nonzero rational nef cube-zero rays. In particular, \(X\) admits a fibration under the accepted numerical-semiampleness input.

The local finiteness hypothesis concerns actual faces of the nef cone, including both divisorial and small contraction faces. It is stronger than local rational polyhedrality **inside** the big cone, which is known for each Calabi–Yau threefold and allows infinitely many walls to accumulate at a nonbig point.

Consequently, a nonfibered member of the residual class in [the general semiampleness reduction](general-semiample-reduction.md) with \(\rho\ge19\) has the following properties.

* Its big nef boundary is dense in its entire nef boundary.
* Every nonzero nonbig nef ray is approached by infinitely many distinct big contraction walls. No neighborhood of that ray has a finite collection of supporting hyperplanes covering its big boundary.
* At each such ray, either infinitely many small contraction walls accumulate or infinitely many type-III walls with exceptional prime \(E\) satisfying \(c_2(X)E>0\) accumulate.

Thus arithmetic selects a rational nef class wherever there is a finite local wall arrangement. The remaining high-rank null locus requires genuine infinite wall accumulation. Existence of numerical cubic zeros alone is never used as nefness.

## The full intersection cubic is not a cone

Choose an ample integral class \(H\). The bilinear form

\[
q_H(u,v)=Huv
\tag{2}
\]

is nondegenerate on \(V\), with signature \((1,\rho-1)\). Its complexification is also nondegenerate.

If the complex projective cubic \(F=0\) were a cone, there would be a nonzero direction \(v\in V_{\mathbb C}\) such that \(F(x+tv)=F(x)\) for every \(x,t\). Differentiating and polarizing give

\[
vx^2=0\quad\text{for every }x,
\qquad
vxy=0\quad\text{for every }x,y.
\tag{3}
\]

In particular, \(q_H(v,y)=0\) for every \(y\), contradicting (2). Hence the full cubic is nonconical, even over \(\mathbb C\).

There are two possible factorization types when \(\rho\ge4\).

1. The cubic is geometrically integral.
2. Over \(\mathbb Q\), it factors as \(F=LQ\), where \(L\) is linear and \(Q\) is quadratic of rank at least \(\rho-1\).

To verify that these exhaust the possibilities, suppose first that \(F\) is irreducible over \(\mathbb Q\) but not geometrically integral. Its three geometric factors must be conjugate linear forms. Their common kernel has dimension at least \(\rho-3>0\), and every vector in this kernel is an ignored direction as in (3). This is impossible. If \(F\) is reducible over \(\mathbb Q\), its degree gives a rational linear factor. Moreover,

\[
\operatorname{rad}(Q)\cap\ker L=0,
\tag{4}
\]

because any vector in this intersection would again be an ignored direction for \(LQ\). Equation (4) implies \(\dim\operatorname{rad}(Q)\le1\), proving the rank assertion. In particular, \(F\) is reduced: a nonreduced cubic depends on at most two linear forms, contradicting nonconicality in the dimensions under consideration.

These conclusions use only the Hodge index theorem for a smooth projective threefold. They do not require a fibration or any description of its nef cone.

## Rational density on the cubic

For the geometrically integral case, [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Theorem A, printed p. 1355](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf) proves weak approximation on the smooth locus of a nonconical cubic in \(n\ge19\) variables. Apply it over \(\mathbb Q\) with \(n=\rho\), taking the real place alone.

For \(F=LQ\), a smooth point lies either on \(L=0\) with \(Q\ne0\), or on \(Q=0\) with \(L\ne0\). Rational points on the rational hyperplane are dense. The quadratic factor has rank at least \(\rho-1\ge18\). If its real smooth locus is nonempty, the rank-at-least-five form of Hasse–Minkowski gives a rational smooth point; projection from that point makes the quadric rational and gives weak approximation on its smooth locus. These quadric facts are recalled in the same paper, printed pp. 1353 and 1356. Hence rational points approximate every smooth real point of the full cubic in the reducible case as well.

This proves full-cubic density. It also explains why the [norm obstruction on a tangent envelope](general-tangent-cubic-selection.md) does not contradict the result: a restricted cubic can be conical, have very few variables, or have a real point that is isolated in its real smooth locus. None of those restrictions is transferred to the full intersection cubic.

The conclusion still concerns only points of \(F=0\). The next argument supplies the missing feasible open subset or a rational nef face.

## A finite local wall arrangement selects a rational class

Normalize by the rational linear functional

\[
\ell(D)=H^2D,
\qquad
B=C\cap\{\ell=1\}.
\tag{5}
\]

The functional is strictly positive on every nonzero nef class. Indeed, if \(H^2D=0\), Hodge index gives \(HD^2<0\) unless \(D=0\), whereas nefness gives \(HD^2\ge0\). Thus \(B\) is a compact convex body with nonempty interior in the rational affine space \(A=\{\ell=1\}\), of dimension \(\rho-1\).

Rescale \(\alpha\) into \(B\). The finite-wall hypothesis has the following precise form: there are a neighborhood \(U\subset A\) of \(\alpha\) and finitely many rational supporting hyperplanes \(P_1,\ldots,P_m\) of \(B\) such that

\[
\partial B\cap U\cap\{F>0\}
\subset\bigcup_{i=1}^m P_i.
\tag{6}
\]

We prove that every neighborhood of \(\alpha\) contains a rational point of \(B\cap\{F=0\}\). Shrink that neighborhood inside \(U\).

### A boundary patch away from the hyperplane

Suppose the chosen neighborhood contains a point of

\[
\partial B\setminus\bigcup_i P_i.
\tag{7}
\]

Since the union is finite and closed, a relatively open boundary patch around this point misses every \(P_i\). By (6), the patch lies in \(F=0\).

The boundary of a full-dimensional convex body is locally a Lipschitz graph, so this patch has dimension \(\rho-2\). Because the cubic is reduced, its singular locus in \(A\) has real algebraic dimension at most \(\rho-3\). The boundary patch therefore contains a smooth point of the cubic.

Near that point, the patch is open in the smooth real cubic. One way to see this is to apply invariance of domain to the inclusion of the boundary manifold into the smooth hypersurface; both have dimension \(\rho-2\). Equivalently, both are locally graphs along an interior direction of \(B\), and their graphs agree because the boundary is contained in \(F=0\). Full-cubic density now supplies a rational point in this patch. It is nef because the entire patch belongs to \(B\).

This step is the required passage from an actual feasible region to arithmetic approximation. It is not an approximation by arbitrary numerical cube-zero classes.

### A boundary contained in finitely many hyperplanes

It remains to treat a neighborhood \(U'\) of \(\alpha\) for which

\[
\partial B\cap U'\subset\bigcup_iP_i.
\tag{8}
\]

Write \(P_i=\{h_i=0\}\), with each rational affine functional oriented so that \(h_i\ge0\) on \(B\), and put \(P=\bigcap_i\{h_i\ge0\}\). Then

\[
B\cap U''=P\cap U''
\tag{9}
\]

for a sufficiently small ball \(U''\) around \(\alpha\). Here is a direct proof. Choose an interior point \(b\in B\cap U''\), so every \(h_i(b)>0\). If \(x\in P\cap U''\) were outside \(B\), the segment from \(b\) to \(x\) would first meet \(\partial B\) at an interior point \(y\) of the segment. The ball is convex, so \(y\in U'\). But \(h_i(y)>0\) for every \(i\), contradicting (8).

Let \(I=\{i:h_i(\alpha)=0\}\), and let

\[
W=\{x\in A:h_i(x)=0\text{ for every }i\in I\}.
\tag{10}
\]

This is a nonempty rational affine space. Rational points are dense in \(W\). Choose a rational \(q\in W\) sufficiently close to \(\alpha\), and put \(r=2\alpha-q\). The inequalities inactive at \(\alpha\) remain strict, so (9) puts both \(q,r\) in \(B\). Since \(\alpha=(q+r)/2\),

\[
0=8\alpha^3=q^3+3q^2r+3qr^2+r^3.
\tag{11}
\]

Every term on the right is nonnegative by nefness. Hence \(q^3=0\). Also \(\ell(q)=1\), so \(q\ne0\). This gives rational nef null points arbitrarily close to \(\alpha\).

The two cases prove the local selection theorem. Notice that they also cover a cubic-singular starting point \(\alpha\), equivalently \(\alpha^2=0\). The argument neither assumes the starting point is smooth nor attempts rational approximation inside its singular locus.

## Consequence for the nonfibered residual

For Calabi–Yau threefolds, the big nef cone is locally rational polyhedral, and its faces correspond to birational contractions: see [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9 and Corollary 1.11](https://arxiv.org/pdf/alg-geom/9701006). Thus the hyperplanes in (6) can be taken to be actual rational contraction walls whenever only finitely many such walls meet a neighborhood.

Suppose \(X\) has no nonzero rational nef cube-zero class and \(\rho\ge19\). An open patch of \(\partial B\) containing only nonbig classes would give a rational nef cube-zero class by the first part of the proof, without using any wall hypothesis. Hence the big part of \(\partial B\) is dense.

At a nonbig point, finitely many distinct big wall hyperplanes in a neighborhood would satisfy (6), again contradicting the local selection theorem. Therefore every neighborhood of every nonbig point meets infinitely many distinct big boundary walls. Choosing successively smaller neighborhoods gives big points approaching the original null point on distinct supporting hyperplanes.

Under the accepted numerical-semiampleness input, the absence of a rational nef cube-zero class is exactly nonfiberedness. The new necessary condition is consequently geometric, not merely arithmetic: in rank at least nineteen the nonfibered null locus has empty relative interior in the nef boundary, and each of its points is a limit of infinitely many contraction walls.

The divisorial alternative can be sharpened using [Uehara, *Calabi–Yau threefolds with infinitely many divisorial contractions*, Remark 1.5, Corollary 1.11 and Theorem 3.6](https://arxiv.org/pdf/math/0312498). There are finitely many type-II contractions and finitely many type-III contractions whose exceptional prime has negative Chern degree. Infinitely many type-III contractions of zero Chern degree force an actual elliptic Chern-zero contraction on \(X\), so cannot occur in the nonfibered class. Removing these finite collections shows that every infinite divisorial-wall collection on a nonfibered \(X\) contains infinitely many type-III walls with positive Chern degree. Accordingly, at each nonbig point either small walls or positive-Chern type-III walls accumulate. This assertion concerns the source \(X\), not only a birational model of it.

There is a useful combination with the existing high-rank result. [Nikulin, revised version 2, Theorem 0.1 and Theorem 4.3.1](https://arxiv.org/pdf/alg-geom/9401010v2) gives, for \(\rho>40\), either a small extremal ray or a nonzero real nef cube-zero class. Thus a nonfibered \(X\) with \(\rho>40\) and no small extremal ray has a nonempty irrational null locus, and every point of that locus accumulates infinitely many distinct positive-Chern type-III contraction walls. In particular, a threefold with no small extremal ray and only finitely many primitive birational contractions satisfies

\[
X\text{ nonfibered}\quad\Longrightarrow\quad\rho(X)\le40.
\tag{12}
\]

The finite-contraction hypothesis in this corollary is additional. Neither the accepted semiampleness theorem nor weak approximation establishes it.

## Passage to a general deformation

The divisorial residual becomes narrower on a very general projective representative of the same deformation class, but it does not disappear.

[Wilson, *Symplectic Deformations of Calabi–Yau threefolds*, §4, printed pp. 18–19](https://arxiv.org/pdf/alg-geom/9707007) proves that a type-III exceptional divisor over a curve of genus \(g>0\) disappears on a general holomorphic deformation; its persistence locus has codimension at least \(g\). Its wall becomes type I, except for an elliptic quasiruled surface, whose wall can disappear entirely. Here the exception includes both smooth elliptic ruled surfaces and conic bundles over an elliptic curve with all fibers line pairs and unramified normalization cover. These exceptions must not be declared small contractions.

Wilson also proves the opposite behavior for \(g=0\): the exceptional divisor persists under every small holomorphic deformation. His cohomology calculation gives

\[
H^i(X,\mathcal O_X(E))=0\quad(i>0),
\qquad \chi(X,\mathcal O_X(E))=1,
\tag{13}
\]

and base change preserves effectivity. Thus positive Chern degree cannot replace the positive-genus hypothesis.

The final version of [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §5 and Corollary 5.1](https://arxiv.org/pdf/alg-geom/9707008v4) states that general-in-moduli birational walls have types I, II or III over a genus-zero curve; these types agree between general symplectic-deformation partners. Section 3, printed p. 7, also globally deforms a reducible generic conic fiber to an irreducible one, apart from the elliptic quasiruled exception and the nonnormal rational del Pezzo surface of degree seven. The latter has \(c_2E=-2\), by \(\chi(\mathcal O_E)=1\).

Consequently, a very general representative has only **normal** positive-Chern type-III exceptional divisors, all conic bundles over \(\mathbb P^1\). This simultaneous statement follows by avoiding the countably many proper persistence or nonnormality loci in the relative Hilbert scheme. Normal does not mean smooth: rational double point singularities on exceptional surfaces are retained.

For such a normal rational conic bundle, put

\[
\delta=\sum_{r\ge0}a_r(r+1)+\sum_{s\ge2}b_s s,
\tag{14}
\]

where the summands record line-pair and double-line fibers as in Wilson's Lemma 3.2. That lemma and adjunction give \(E^3=8-\delta\). Riemann–Roch with \(\chi(\mathcal O_E)=1\) therefore gives

\[
c_2(X)E=12-2E^3=-4+2\delta.
\tag{15}
\]

In particular, the persistent genus-zero sector allows positive Chern degree whenever \(\delta\ge3\); the sign condition does not remove it.

Since \(\rho\) is constant and nonfiberedness is invariant under the exact deformation relation, the arithmetic theorem applies to this very general representative. At each of its nonbig nef rays, either infinitely many small walls accumulate or infinitely many positive-Chern walls of normal rational conic bundles accumulate. Finitely many divisorial walls have not been proved. The operation here is a smooth projective deformation of the source, not a smoothing of every contraction target or an extremal transition.

## Remaining geometric input

The theorem does not remove infinitely many nef walls accumulating at an irrational null ray. Local rational polyhedrality in the open big cone does not imply (6), because the accumulation point lies outside that open cone. Rational points dense on the full smooth cubic can all leave the nef cone when its null intersection has empty relative interior.

The same issue prevents an immediate extension to an arbitrary movable null ray. One would first need an actual nef model or a feasible open cubic patch in an attained chamber. Infinite chamber accumulation is not made finite by arithmetic approximation, and cubic forms change under arbitrary flops.

This route therefore leaves an explicit global target: control infinite contraction-wall accumulation in the nonfibered class, or prove that some nonbig nef point has a finite local wall arrangement. Without such geometry, the argument supplies no uniform rank bound. It also does not address the size of ample integral classes on a model whose nef boundary is entirely big, including the unavoidable rank-one residual.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. In the attained smooth prime-free proportional-square residual, [the Hessian gap and wall separation](general-divisorial-wall-separation.md) eliminate every primitive divisorial wall from a neighborhood of the chosen nef class. The high-Picard alternative proved here therefore strengthens to infinitely many small walls in every such neighborhood. [Automorphism finiteness](general-chern-face-automorphism.md) makes those infinitely many distinct automorphism orbits whenever the full face has one irrational direction modulo its rational part. This does not prove small-wall termination or transfer to an unattained movable class. The [new nonnormal type-III source correction](general-type-iii-singularity-correction.md) does not invalidate the separate nef-three-prime mechanism cited in this note.
