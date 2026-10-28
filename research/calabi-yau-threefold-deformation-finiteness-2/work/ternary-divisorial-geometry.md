# A selector from a divisorial face in rank three

Date: 2026-10-28. Status: a geometric consequence of the finite marked wall theorem, with a precise residual case; awaiting independent review. Existence of an arbitrary divisorial contraction is not proved sufficient for boundedness.

## Result

Fix finitely many integral ternary cubic types for smooth strict projective Calabi–Yau threefolds. Suppose these types have nonzero discriminant. There is a uniform bound for the minimum integral nef-big cube on the members satisfying either of the following conditions:

* Two distinct primitive divisorial faces contain a common nonzero nef class of positive cube.
* Some primitive divisorial face has cube zero on both of its boundary rays.

In particular, the members with no primitive small contraction are bounded. A more local sufficient condition is that some divisorial face has every positive-cube relative boundary point on another divisorial face. Arbitrary small contractions away from that chosen face are allowed.

The same conclusions apply to any other finite list of cubic types for which finitely many marked divisorial supporting planes have been established. This includes the product of three independent rational linear factors treated in [the divisorial-lattice note](ternary-divisorial-lattice.md). No second-Chern bound is needed for these conclusions.

The argument uses the geometry of the actual source nef cone. It permits both point-divisorial and curve-divisorial contractions, nonzero exceptional cubes, nonnormal exceptional primes, and singular image curves. It does not use the withdrawn unrestricted inequality \(c_2E\ge-6\).

## The finite wall input

Write

\[
\Lambda=N^1(X)_{\mathbf Z},\qquad
V=\Lambda\otimes\mathbf R,\qquad
F(D)=D^3,
\]

and mark every member with one of the prescribed integral cubic lattices. The [nonzero-discriminant theorem](ternary-divisorial-lattice.md#nonzero-discriminant) supplies a finite set \(\mathscr H_F\) of rational planes in \(V\) containing every supporting plane of an actual primitive curve-divisorial contraction on any such marked source. Point-divisorial planes are also finite, by the retained [rank-one polar argument](contraction-divisorial-lattice.md#type-ii-identity); include them in \(\mathscr H_F\).

The arithmetic input for the curve case is [Cascini–Tasin, *On the Chern numbers of a smooth threefold*, arXiv:1412.1686v2, Definition 2.9 and Proposition 3.16](https://arxiv.org/html/1412.1686v2#S3.SS2). An actual wall \(W\), with exceptional prime \(E\), gives

\[
B(E,W,W)=0,
\qquad
[\Lambda:(W\cap\Lambda)+\mathbf ZE]\le2.
\tag{1}
\]

These put the cubic in one of finitely many reduced forms on finitely many sublattices of index at most two. The finite linear stabilizer of a smooth plane cubic then gives finitely many literal marked pairs \((E,W)\). The lattice note contains this deduction and the separate zero-discriminant discussion; it is not repeated here.

Thus the missing geometric information after that theorem is the location of the actual nef sector within each of finitely many planes. A finite list of restricted binary cubics alone does not locate it.

## The boundary of an actual face

Let \(f:X\to Z\) be a primitive divisorial contraction, and set

\[
W=f^*N^1(Z)_{\mathbf R},\qquad
\Lambda_W=W\cap\Lambda,
\qquad
C_f=f^*\operatorname{Amp}(Z).
\tag{2}
\]

The set \(C_f\) is a nonempty relatively open convex cone in the two-dimensional space \(W\), and

\[
\overline{C_f}=f^*\operatorname{Nef}(Z)
=\operatorname{Nef}(X)\cap W,
\qquad F>0\text{ on }C_f.
\tag{3}
\]

Here pullback detects nefness: every curve on the target is dominated by a curve upstairs. The [exact Cartier descent theorem](contraction-divisorial-lattice.md#exact-cartier-descent) identifies the target Cartier lattice with \(\Lambda_W\), without an additional index.

**Boundary lemma.** Every point

\[
h\in\partial_W C_f,\qquad F(h)>0,
\tag{4}
\]

lies on another elementary big contraction facet of \(\operatorname{Nef}(X)\), whose supporting plane differs from \(W\).

**Proof.** By (3), \(h\) is nef. A nef class with positive top self-intersection is big. The nef cone is locally rational polyhedral in the big cone; its rational big facets define primitive birational contractions by the base-point-free theorem. This is the standard cone-theorem statement recalled in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4, §2, pp. 2–3](https://arxiv.org/pdf/alg-geom/9707008v4). It applies to the smooth source and does not require smoothness of the image of a divisor.

If locally only the facet supported by \(W\) were active at \(h\), its intersection with \(W\) would contain a neighborhood of \(h\) in \(W\). The point would then belong to the relative interior in (3), which is \(C_f\), contradicting (4). Hence another facet is active. Near \(h\), it contains rational nef-big classes and therefore defines another primitive birational contraction. Its contraction is small or divisorial. ∎

This lemma identifies the additional geometry required at the edge of a face. The existence of \(f\) itself does not say which of those two alternatives occurs.

## Face sampling

The following argument needs only finitely many marked supporting planes; it does not need smoothness of the plane cubic.

**Proposition.** Suppose a finite set \(\mathscr H\) of rational planes contains the supporting plane of every primitive divisorial contraction in the marked collection. Consider members possessing a primitive divisorial contraction \(f\) such that

\[
\partial_W C_f\cap\{F>0\}
\subseteq
\bigcup_{H\in\mathscr H,\ H\ne W}H.
\tag{5}
\]

Then those members have a uniformly bounded integral nef-big cube. A sufficient geometric condition for (5) is that each positive-cube relative boundary point of the chosen face lies on another divisorial source facet. In particular it suffices that no small-contraction facet meets that positive-cube boundary.

**Proof.** For each \(W\in\mathscr H\), form

\[
U_W=
\{h\in W:F(h)>0\}
\setminus
\bigcup_{H\in\mathscr H,\ H\ne W}(W\cap H).
\tag{6}
\]

This is a relatively open semialgebraic cone with finitely many connected components. In each nonempty component choose one rational point, clear its denominators, and divide by its divisibility in \(\Lambda_W\). The resulting primitive integral point stays in the same component. There are finitely many selected points over all \(W\).

For a member satisfying (5), the open cone \(C_f\) meets \(U_W\): finitely many proper lines cannot cover \(C_f\). Let \(A\) be a component of \(U_W\) that it meets. The intersection \(A\cap C_f\) is relatively open in \(A\). It is also relatively closed: a limit in \(A\) of points in \(C_f\), if outside \(C_f\), would lie in the boundary in (5), whereas \(A\) avoids every plane on the right of (5). Connectedness gives

\[
A\subset C_f.
\tag{7}
\]

Consequently the already selected primitive integral point \(P_A\) is nef and big on \(X\). Its actual line-bundle lift exists because \(X\) is strict. Moreover exact Cartier descent identifies it with the pullback of an ample Cartier numerical class on \(Z\). Taking the largest of the finitely many positive values \(F(P_A)\) proves

\[
\eta(X):=\min_{L\text{ integral nef-big}}L^3
\le \max_A F(P_A).
\tag{8}
\]

Repeat over the finite list of source cubic types. ∎

No Hessian condition was imposed in (6). This is useful for point-divisorial faces, which lie entirely in the degeneracy locus of the ambient Hessian. Positive cube and the actual nef boundary suffice.

## A rank-three boundary dichotomy

Rank three gives a sharper sufficient condition than (5).

**Proposition.** Under the finite-plane hypothesis above, each of the following sectors has a uniform bound for \(\eta\):

1. There are distinct actual divisorial supporting planes \(W_1,W_2\) and a nonzero nef class \(h\in W_1\cap W_2\) with \(F(h)>0\).
2. Some actual divisorial face \(\overline{C_f}\) has cube zero on both of its boundary rays.

**Proof of the first case.** Each intersection \(W_1\cap W_2\) is a rational line. There are only finitely many such lines. On a line containing the specified \(h\), choose the primitive generator \(P\) in its positive direction. It is a positive multiple of \(h\), so is nef and big. The resulting positive cubes belong to the finite list of primitive-generator values on these intersection lines. This does not require any condition on the other edge of either face.

**Proof of the second case.** The binary cubic \(F|_W\) is not identically zero because it is positive on \(C_f\). Thus \(\{F|_W>0\}\) has finitely many open components. The hypothesis gives

\[
\partial_W C_f\cap\{F>0\}=\varnothing.
\tag{9}
\]

The same open-and-closed argument as (7) shows that a component meeting \(C_f\) is wholly contained in it. Choose one primitive integral point in every such component for every candidate \(W\). This is again a finite list, and one point is nef-big on the member in question. ∎

The two rays in the second case are the rays bounding a full-dimensional pointed nef cone in \(W\). Their rationality is not assumed; the polynomial has finitely many real zero directions, and the selected point is in its open positive sector.

The boundary lemma now gives a concrete residual. Suppose that a sequence with the prescribed finite-plane data has \(\eta(X_i)\to\infty\), and that every \(X_i\) admits a divisorial contraction. After discarding finitely many members:

* No positive-cube nef ray lies on two distinct actual divisorial supporting planes.
* Every divisorial face has a positive-cube boundary ray. At each such ray the additional primitive source facet is small.

Otherwise one of the two proved sectors would bound \(\eta(X_i)\). Thus any remaining escape must pass through a big edge adjoining a divisorial and a small contraction. Merely exhibiting a divisor does not remove that edge.

As a corollary, for nonzero-discriminant ternary cubics there is a uniform selector when there are no primitive small contractions. If a divisorial face exists, the two cases above exhaust its boundary alternatives. If none exists, there is no big boundary of the ample cone. Each connected component of the fixed open semialgebraic set \(\{F>0\}\) which meets the ample cone is then contained in it, so a finite list of integral samples supplies an ample selector directly. The same argument works with the rational product cubics mentioned above.

The retained nef-big boundedness criterion converts all these uniform selector bounds into algebraic boundedness and finiteness of the specified smooth projective deformation classes. The bound is existential; the reduced-form theorem is not being presented as an effective enumeration algorithm.

## Primary theorem comparison

The primary rank-three boundedness results located here have additional geometric hypotheses. They do not state that one actual divisorial contraction is sufficient.

| Source | Additional hypothesis relevant to this task |
| --- | --- |
| [Wilson, *Calabi–Yau threefolds with Picard number three*, arXiv:2011.12876v3, Main Theorem](https://arxiv.org/html/2011.12876v3) | Smooth plane cubic and at most one rigid non-movable surface. If the Hessian is singular, the Chern-zero line must avoid real inflexion points of the cubic. |
| [Wilson, *The topology of Calabi–Yau threefolds with Picard number three*, arXiv:2202.05202v6, Theorem 0.3](https://arxiv.org/html/2202.05202v6) | Smooth cubic, irreducible Hessian, no rigid non-movable surface of positive cube, and a Chern functional nonzero at the three real inflexion points. The boundedness conclusion has a birationally elliptic exception. |
| [Wilson, *Boundedness questions for Calabi–Yau threefolds*, arXiv:1706.01268v8, Theorem 4.5](https://arxiv.org/pdf/1706.01268v8) | Specified rigid surface classes; in the branch with at most \(\rho\) such classes, all are required to have positive Chern degree and the member is general in moduli. The conclusion allows a birational fiber-space alternative. |

These papers use a simply connected convention. More importantly for the present interface, a rigid non-movable prime is not the same datum as a divisor already contractible on the chosen source. Controlling the latter's supporting plane does not provide the complete list of the former. Their proofs also use the rigid-surface package discussed in [quotient Wilson extension](quotient-wilson-extension.md). No unrestricted extension of that package is asserted here, and no frozen result is re-audited.

## The remaining target problem

For an arbitrary chosen divisorial contraction, the target has Picard rank two and a saturated pullback lattice. Even when its binary cubic and restricted Chern functional belong to finite lists, its ample sector has not been selected. The target is generally singular, so a theorem for smooth rank-two sources cannot simply be applied to it.

There is an exact formulation of the missing estimate at a big boundary ray. Let \(P\in\Lambda_W\) be its primitive nef generator, and put

\[
g_W(P)=\gcd\{B(P,P,D):D\in\Lambda_W\},
\qquad
\iota_W(P)=\frac{P^3}{g_W(P)}.
\tag{10}
\]

The restricted cubic has a nondegenerate polar form at an ample target class by the numerical Hodge index theorem. The retained [binary polar-index theorem](contraction-wall-transport.md#binary-polar-index) therefore shows that a uniform bound for \(\iota_W(P)\), over the finite restricted cubics, bounds \(P^3\). Equivalently, one needs an integral polar-orthogonal direction inside \(W\) with bounded lattice index together with \(P\). The small ruling index in (1) concerns adjoining \(E\) outside \(W\); it does not supply this internal direction. Therefore a sequence escaping the proved sectors must also escape every fixed bound for (10) at its big divisorial-small edge.

Nor is there a purely formal implication from fixed binary data to a selector: with \(G(u,v)=6uv(u+v)\) and the fixed positive linear functional \(12(u+v)\), increasingly narrow rational cones about an irrational ray in the positive quadrant can avoid all integral points of any prescribed bounded positive cube. These cones are not claimed to be nef cones of actual targets. They only isolate the geometric information still required.

The present advance is a finite-wall-to-selector theorem and its rank-three boundary reduction. Arbitrary big edges adjoining small contractions, and singular source cubics outside the established finite-wall sectors, remain open.
