# Persistence of isolated elliptic null curves

Date: 2026-10-16. Status: new deductions from the accepted endpoint geometry and locally trivial deformation theorem; no abundance conclusion is asserted.

## Result and setting

Let $Y$ be the canonical endpoint of [Null-prime wall elimination](null-prime-wall-elimination.md), with nef Cartier divisor $D$, and let $C\subset Y_{\mathrm{reg}}$ be an integral $D$-null curve. The accepted [null-curve separation theorem](elliptic-null-curve-separation.md) says that $C$ is a smooth elliptic curve, $N=N_{C/Y}$ is semistable of degree zero, and $D|_C$ is nontorsion. The endpoint has no moving family of distinct null curves. The theorem in [Picard classes and locally trivial deformations](canonical-picard-atiyah-deformation.md) gives a smooth locally trivial deformation germ $(B,0)$ of dimension $\rho(Y)$, and every line bundle extends uniquely up to isomorphism.

After shrinking this germ, the part of the relative Hilbert space specializing to $[C]$ is a finite flat local complete intersection

$$
\boxed{p:T\longrightarrow B}
\tag{1}
$$

of positive degree

$$
\mu_C=\operatorname{length}\mathcal O_{\operatorname{Hilb}(Y),[C]}.
\tag{2}
$$

The universal curve over $T$ is a smooth proper family of genus-one curves embedded in the relative smooth locus of $\mathcal Y\times_B T$. In particular, every sufficiently small deformation $Y_b$ contains a deformation of $C$, and it has degree zero against the extension $D_b$. A finite base change can be necessary; the assertion is not a section of the Hilbert space over $B$.

The same argument applies to every isolated smooth curve in the smooth locus of a $K$-trivial threefold, whenever the chosen ambient deformation base is smooth. Semistability is needed only for the additional bounds on the embedding dimension below.

## Isolation in the Hilbert space

The accepted isolation statement is phrased for reduced Chow cycles. It also makes the local Hilbert space at the smooth curve $C$ zero-dimensional. Indeed, smooth proper curves form an open locus in the universal Hilbert family near $[C]$. A positive-dimensional reduced germ there would produce a family of distinct smooth curves. Intersection with the fixed Cartier divisor $D$ is constant in that family and equals zero at $C$. Distinct smooth curves determine distinct fundamental cycles, contradicting the absence of a moving family of null cycles.

Consequently

$$
\dim\mathcal O_{\operatorname{Hilb}(Y),[C]}=0.
\tag{3}
$$

This permits a nonreduced local Hilbert scheme. It does not imply $H^0(C,N)=0$.

## Equal tangent and obstruction dimensions

Adjunction gives $\det N\simeq\omega_C\simeq\mathcal O_C$. Hence

$$
\chi(C,N)=\deg N+2\chi(\mathcal O_C)=0.
$$

Write

$$
k=h^0(C,N)=h^1(C,N).
\tag{4}
$$

The relative embedded deformation functor has tangent space $H^0(C,N)$ and complete obstruction space $H^1(C,N)$. This applies even though $Y$ may be singular away from $C$: the embedding and every local lifting calculation lie in a neighborhood where the ambient family is smooth. To see the obstruction group directly, lift the two local equations of the regular embedding over a small extension. Such local lifts exist. Their differences on overlaps are normal sections with coefficients in the square-zero kernel, and their Čech class lies in $H^1(C,N)$ tensored with that kernel. Its vanishing is exactly the condition allowing the local embeddings to glue. The changes between two global lifts form a torsor under $H^0(C,N)$ tensored with the kernel.

Thus the relative deformation problem has equal numbers of variables and possible equations. This equality, together with (3), is the persistence mechanism.

## The complete intersection and flatness argument

Put $d=\dim B$ and

$$
R=\widehat{\mathcal O}_{B,0}\simeq\mathbf C[[t_1,\ldots,t_d]].
$$

Let $A$ be the completed local ring of the relative Hilbert space at $[C]$. A minimal relative presentation has the form

$$
A\simeq P/J,
\qquad P=R[[x_1,\ldots,x_k]].
\tag{5}
$$

The complete relative obstruction space in (4) bounds the number of generators of $J$ by $k$. The relative equation-count argument is recorded in [Starr's obstruction-theory talk, notes by Vakil, pp. 3–4](https://math.stanford.edu/~vakil/defthy/starr.pdf#page=3). In the present relative presentation there are no terms linear in the $x_i$ modulo the base maximal ideal. The canonical relative obstruction space is therefore $(J/\mathfrak m_PJ)^*$, and it injects into every complete relative obstruction space. Terms linear in the parameters $t_j$ are allowed: they describe an ambient first-order deformation which cannot carry a first-order lifting of the curve. They do not change this relative generator bound.

Choose generators $f_1,\ldots,f_s$ with $s\le k$. By (3), their reductions modulo $(t_1,\ldots,t_d)$ generate an ideal of finite colength in $\mathbf C[[x_1,\ldots,x_k]]$. Krull's height theorem then forces $s\ge k$. Therefore $s=k$, and the reductions $\bar f_1,\ldots,\bar f_k$ form a system of parameters in a regular local ring. In particular, they are a regular sequence.

The full sequence

$$
t_1,\ldots,t_d,f_1,\ldots,f_k
$$

is a system of parameters in the regular local ring $P$. It is a regular sequence, as is every permutation of it. It follows that $A$ is a complete intersection of dimension $d$, and $t_1,\ldots,t_d$ is an $A$-regular sequence. Moreover, the special fiber $A/\mathfrak m_RA$ has finite length. Completeness and topological Nakayama make $A$ finite over $R$: lifts of a basis of that special fiber generate $A$ by successive approximation. Since $A$ is a maximal Cohen–Macaulay module over the regular local ring $R$, it is free. Its rank is the length of the special fiber, namely $\mu_C$.

Thus

$$
\boxed{A\text{ is a finite free }R\text{-algebra of rank }\mu_C>0.}
\tag{6}
$$

These conclusions hold for the analytic germs as well. An isolated point of the special fiber admits a finite local representative of the relative Hilbert map after analytic shrinking. Flatness descends from the completed local rings and is open. Shrink once more so that the nearby Hilbert points parameterize smooth curves avoiding the relative singular locus; these are open conditions and hold at $[C]$. This proves (1).

A relatively ample line bundle exists on the locally trivial deformation after shrinking: extend an ample line bundle by the Picard lifting theorem and use openness of ampleness. Thus the relative Hilbert space used here is available in the projective family. The proof can also be phrased with the analytic Douady space.

For any extended line bundle $M$, its degree on the universal family is locally constant. In particular,

$$
D_{p(t)}\cdot C_t=D\cdot C=0.
\tag{7}
$$

Equation (7) does not require nefness of every nearby $D_b$.

## Only two normal types can require ramification

There is an elementary refinement of (4) which does not require the full classification of vector bundles on an elliptic curve. Suppose that $N$ has a nonzero section. Saturate its image to obtain a line subbundle $L\subset N$. The section implies $\deg L\ge0$, while semistability gives $\deg L\le0$. Thus $L\simeq\mathcal O_C$, the section has no zero, and the determinant gives

$$
0\longrightarrow\mathcal O_C\longrightarrow N\longrightarrow\mathcal O_C\longrightarrow0.
\tag{8}
$$

Since $\operatorname{Ext}^1(\mathcal O_C,\mathcal O_C)\simeq\mathbf C$, either (8) splits or its middle term is the unique nontrivial extension $F_2$. Hence exactly the following possibilities occur:

| Normal bundle condition | $k=h^0(N)=h^1(N)$ | Central Hilbert germ |
| --- | ---: | --- |
| $H^0(N)=0$ | $0$ | One reduced point; $\mu_C=1$ |
| $N\simeq F_2$ | $1$ | $\operatorname{Spec}\mathbf C[[x]]/(x^{\mu_C})$, with $\mu_C\ge2$ |
| $N\simeq\mathcal O_C^{\oplus2}$ | $2$ | An Artin complete intersection in two variables |

In the first case (1) is an isomorphism of germs, so $C$ extends uniquely as an embedded curve. In the other two cases the finite flat cover can be ramified or nonreduced. There is no multiplicity bound from $k\le2$: even one equation $x^m$ can have arbitrary finite colength. These local algebra models do not assert that every such multiplicity occurs in the endpoint geometry.

The classical semiregularity map supplies no extra obstruction cancellation here. On the smooth crepant source $X$, the curve has the same normal bundle, and the codimension-two semiregularity map has target

$$
H^1(C,N)\longrightarrow H^3(X,\Omega_X^1)=0.
\tag{9}
$$

The target is zero by Serre duality and $H^0(X,T_X)=0$ for a strict Calabi–Yau threefold. The target and definition of the map are given in [Iacono–Manetti, introduction](https://arxiv.org/pdf/1112.0425#page=1). Thus semiregularity does not remove the cases $k=1,2$; the finite-flat argument retains their obstructed Hilbert structure.

## A conditional consequence for the restriction of the nef divisor

The finite cover provides a genuine family of restrictions

$$
\mathcal L=\mathcal O_{\mathcal C}(D),
\qquad [\mathcal L_t]\in\operatorname{Pic}^0(C_t).
\tag{10}
$$

On a connected smooth analytic open subset of the reduced cover, the following elementary dichotomy applies to any holomorphic section of a family of elliptic curves: either its Betti coordinates are locally constant, or it takes torsion values arbitrarily close to every point where the Betti differential is nonzero. To prove this, choose local periods $1,\tau(t)$ with $\operatorname{Im}\tau>0$ and a holomorphic logarithm $z(t)$ of the section. There are unique real-valued functions $a,b$ such that

$$
z=a+b\tau.
$$

Differentiation gives

$$
da+\tau\,db=dz-b\,d\tau.
\tag{11}
$$

The right side is a complex-linear one-form at every point. The real-linear map $(u,v)\mapsto u+\tau v$ is an isomorphism $\mathbf R^2\to\mathbf C$, so (11) makes the real rank of $d(a,b)$ either zero or two. At a rank-two point, the Betti map has open image in $\mathbf R^2$, which meets $\mathbf Q^2$ densely. Those rational pairs are exactly torsion values. The general use of Betti maps for torsion specialization is discussed in [André–Corvaja–Zannier, introduction and §3](https://arxiv.org/abs/1802.03204); (11) is the complete local argument needed in relative dimension one.

Consequently, if the nearby divisors satisfy hypotheses forcing every restriction in (10) to remain nontorsion on an analytic open family, then

$$
\boxed{[D_{p(t)}|_{C_t}]\text{ has locally constant Betti coordinates.}}
\tag{12}
$$

The proviso is essential. The endpoint theorem gives nontorsion at the central fiber; the persistence proof alone does not propagate the vanishing and $1$-ampleness hypotheses used to exclude torsion. Nontorsion at very general parameters would not suffice for (12): the torsion parameters can lie in a countable union of proper loci. In particular, dense torsion specialization can be compatible with all those parameters lying in an exceptional set where nefness or another endpoint hypothesis fails. Conversely, locally constant irrational Betti coordinates are possible on a small analytic family, including a constant elliptic curve with a fixed nontorsion line bundle. Therefore (12) is a precise remaining alternative, not a contradiction.

## Algebraic families force the flat alternative to be isotrivial

There is a stronger conditional conclusion when the family of restrictions is algebraic over a global base. Let $S$ be a smooth connected complex quasi-projective variety, let $\pi:E\to S$ be an elliptic scheme, and let $\sigma:S\to E$ be a globally defined holomorphic section. In the intended application $E=\operatorname{Pic}^0(\mathcal C/S)$ and $\sigma=[\mathcal L]$ are algebraic. Suppose that the Betti differential of $\sigma$ vanishes on a nonempty analytic open subset of $S$.

Then either $\sigma$ is a torsion section, or, after a connected finite étale base change,

$$
\boxed{(E,\sigma)\simeq(E_0\times S,\ p\times\operatorname{id}_S),
\qquad p\in E_0(\mathbf C)\text{ nontorsion}.}
\tag{13}
$$

In particular, a nonconstant $j$-invariant and a nontorsion section force a nonzero Betti differential on a dense analytic open set. The section then takes torsion values densely in $S$ for the usual topology.

Here is a monodromy proof. The local Betti coordinates are real analytic, and the transitions between their differentials are locally constant integral matrices. Vanishing of the differential on one analytic open subset therefore propagates across connected $S$ by the real-analytic identity theorem. Thus $\sigma$ is globally flat as a section of the real torus local system.

If $j$ is nonconstant, the monodromy group

$$
\Gamma\subseteq\operatorname{SL}_2(\mathbf Z)
$$

has finite index by [Lvovski, Corollary 4.5 in the current preprint](https://arxiv.org/pdf/1705.02129#page=12), numbered Corollary 4.4 in the published article. His statement applies to a proper smooth family of genus-one curves over a smooth connected complex algebraic base; the family need not have a section.

The finite-index statement can also be seen directly here. Take a finite étale cover giving a full level-$N$ structure for $N\ge3$, and use the resulting algebraic classifying map to the modular curve $Y(N)$. Choose a smooth algebraic curve in the base on which that map is nonconstant. Its map to $Y(N)$ is generically finite and becomes finite étale after deleting finitely many points. The image of its fundamental group consequently has finite index in $\pi_1(Y(N))=\Gamma(N)$, and hence in $\operatorname{SL}_2(\mathbf Z)$. This image is contained in the monodromy of the original family.

A global flat section has a monodromy-fixed value $v=(a,b)$ in $\mathbf R^2/\mathbf Z^2$. Finite index implies that $\Gamma$ contains powers of both standard unipotent matrices:

$$
\begin{pmatrix}1&n\\0&1\end{pmatrix},
\qquad
\begin{pmatrix}1&0\\m&1\end{pmatrix}
\qquad(n,m>0).
$$

Their fixed-point equations give $nb\in\mathbf Z$ and $ma\in\mathbf Z$. Thus $a,b\in\mathbf Q$, and $\sigma$ is a torsion section. This proves that a nontorsion flat section forces $j$ to be constant.

When $j$ is constant, a connected finite étale cover supplying full level $N\ge3$ makes the elliptic scheme constant: its classifying map to $Y(N)$ has image in the finite fiber over the fixed $j$-value and therefore has point image. On this cover, flat Betti coordinates make $\sigma$ a single constant point. This proves (13).

Finally, if $j$ is nonconstant and $\sigma$ is not a torsion section, its Betti differential cannot vanish on any nonempty analytic open subset. Its nonzero locus is therefore dense and open. Equation (11) makes its rank two there, and the rational-value argument proves density of torsion parameters. This conclusion does not require any nefness assertion.

To apply this refinement to the finite cover in (1), one needs an algebraic family over a connected smooth quasi-projective base whose analytification contains the family under consideration as an open germ. A smaller analytic slice of an algebraic family is insufficient: flatness on that slice need not propagate to the ambient algebraic base. Over a small analytic disc with nonconstant period $\tau$, the holomorphic section $z=a+b\tau$ with fixed irrational $(a,b)$ is a concrete flat nontorsion example. Thus neither the local finite-flat persistence theorem nor formal extension of the Picard classes alone supplies the algebraic-global hypothesis in this section.

Even when that hypothesis and nonconstant $j$ are available, dense torsion specialization does not itself give abundance. One still needs a torsion parameter at which the hypotheses excluding torsion remain valid. The isotrivial family with constant nontorsion restriction is the remaining algebraic alternative when an analytic open family excludes torsion.

## Scope

Every smooth-locus null curve now persists across the full small locally trivial deformation germ after finite base change, even when it has infinitesimal embedded deformations and a nonreduced isolated Hilbert point. The argument provides neither an effective divisor in a multiple of $D$ nor a positive-dimensional family of distinct null curves inside one fixed threefold. It does not treat a null curve contained in the singular locus, where the regular-embedding obstruction calculation above need not apply.

To turn this into an abundance contradiction, it would suffice to retain the hypotheses excluding torsion restrictions on a deformation neighborhood and force a nonzero Betti differential of (10). In an algebraic global family, nonconstant $j$ forces such a differential unless the restriction section is torsion. An isotrivial family with a constant irrational restriction remains compatible with the argument, so persistence by itself does not complete that step.
