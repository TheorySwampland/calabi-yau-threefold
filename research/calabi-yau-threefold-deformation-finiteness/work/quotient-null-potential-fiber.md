# Connected pseudoconcave potential fibers

Date: 2026-10-14. Status: a new maximum-gluing argument proves that every fiber of the continuous null-potential quotient is connected and satisfies the local maximum principle for plurisubharmonic functions. Finite-area fibers are analytic curves. Consequently, four smooth admissible potential observables never have independent differentials. No local connectedness or holomorphic quotient is assumed.

## Setting

Use the actual residual setting and the notation of [the potential algebra](quotient-null-potential-algebra.md) and [the continuous potential quotient](quotient-null-potential-quotient.md). Fix one interior class \(D\). The space \(\mathcal V\) consists of bounded potential differences between bounded positive currents in a common class \(cD\), allowing all \(c>0\) and additive constants. It is a real vector lattice. Put
\[
\mathcal V_c=\mathcal V\cap C(X,\mathbb R),\qquad
\mathcal A_c=\overline{\mathcal V_c}^{\|\cdot\|_\infty},
\]
\[
\pi:X\longrightarrow Q,
\qquad \mathcal A_c=\pi^*C(Q,\mathbb R).
\tag{1}
\]
A fiber \(K=\pi^{-1}(q)\) is the set on which every member of \(\mathcal V_c\) takes its value at any fixed point of \(K\).

The accepted input from the quotient theorem is that every \(K\) supports a nonzero positive closed curve current of the fixed Chern class. In particular, \(K\) cannot be contained in a coordinate neighborhood: if it were, a strictly plurisubharmonic coordinate function on a neighborhood of \(K\) would have strictly positive pairing with that current, contrary to Stokes. This assertion uses a cutoff equal to one near the compact support.

The proof below does not assume that a bounded positive representative of \(D\) has continuous potentials. Only the differences used in \(\mathcal V_c\) are continuous.

## A barrier separating a fiber from a compact set

**Lemma.** Let \(K=\pi^{-1}(q)\), let \(A\subset X\setminus K\) be compact, and let \(c\in\mathbb R\), \(L>c\). There exists \(b\in\mathcal V_c\) with
\[
b|_K=c,\qquad b\ge c\text{ on }X,\qquad b>L\text{ on }A.
\tag{2}
\]

**Proof.** Fix \(x\in K\). For every \(z\in A\), the defining equivalence relation supplies \(v_z\in\mathcal V_c\) with \(v_z(z)\ne v_z(x)\). By continuity this inequality persists, with a positive lower bound for its absolute value, on a neighborhood of \(z\). Compactness gives finitely many such functions \(v_1,\ldots,v_N\) whose neighborhoods cover \(A\). Therefore
\[
s=\sum_{j=1}^N|v_j-v_j(x)|\in\mathcal V_c,
\qquad s|_K=0,\qquad \min_A s>0.
\tag{3}
\]
Choose \(M>0\) with \(M\min_A s>L-c\), and take \(b=c+Ms\). The vector-lattice property gives (2). If \(A=\varnothing\), take \(b=c\). \(\square\)

Every such barrier has its own positive background: by the definition of \(\mathcal V\), there are bounded positive currents \(P,Q_b\in c_bD\), for some \(c_b>0\), such that
\[
dd^cb=Q_b-P.
\tag{4}
\]
The background \(P\) is chosen after the barrier. It is not required to be the canonical current or any previously fixed representative.

## A local modification that remains admissible

Let \(U\subset X\) be open, with compact boundary, and let \(u\) be continuous and plurisubharmonic on a neighborhood of \(\overline U\). Suppose \(b\in\mathcal V_c\) and
\[
u<b\quad\text{on a neighborhood of }\partial U.
\tag{5}
\]
Define
\[
w=\begin{cases}
\max\{u-b,0\},&\text{on }U,\\
0,&\text{on }X\setminus U.
\end{cases}
\tag{6}
\]
Then
\[
\boxed{w\in\mathcal V_c.}
\tag{7}
\]

Indeed choose \(P,Q_b\) as in (4). If \(p\) is a bounded psh local potential of \(P\), then \(p+b\) is a bounded psh potential of \(Q_b\), and \(p+u\) is psh where \(u\) is defined. On \(U\), the current
\[
Q_b+dd^cw
\]
has local potential
\[
p+b+w=\max\{p+b,p+u\}.
\tag{8}
\]
It is positive and bounded. Near \(\partial U\) this potential equals \(p+b\), by (5), so it glues to \(Q_b\) outside \(U\). Thus \(w\) is a bounded difference of positive currents in the same class \(c_bD\). Equation (5) also makes \(w\) globally continuous. This proves (7), even when \(p\) itself is only bounded.

For the connectedness argument below, \(u\) is constant, so (8) works on an arbitrary open \(U\); a single coordinate chart is unnecessary.

## Connectedness

**Theorem.** Every fiber of \(\pi\) is connected. Thus \(\pi\) is a monotone continuous map, in the topological sense of having connected fibers.

**Proof.** Suppose \(K=K_1\sqcup K_2\), where \(K_1,K_2\) are disjoint nonempty compact sets. Choose an open set \(U\) with
\[
K_1\subset U,\qquad \overline U\cap K_2=\varnothing,
\qquad \partial U\cap K=\varnothing.
\]
Apply the barrier lemma to \(A=\partial U\), with \(c=0\) and \(L=2\). It gives \(b=0\) on \(K\) and \(b>2\) on \(\partial U\). Continuity provides a boundary collar where \(b>1\).

Use the modification (6) with the constant psh function \(u=1\). The resulting \(w\in\mathcal V_c\) satisfies
\[
w|_{K_1}=1,\qquad w|_{K_2}=0.
\]
This contradicts the definition of a fiber. \(\square\)

No local connectedness of \(K\), of its intersections with coordinate balls, or of the supports of its Chern currents enters this proof.

## The local maximum principle

**Theorem.** Let \(K=\pi^{-1}(q)\). If \(U\) is a relatively compact open subset of a coordinate neighborhood and \(u\) is continuous and psh on a neighborhood of \(\overline U\), then
\[
\sup_{K\cap\overline U}u\le\sup_{K\cap\partial U}u
\tag{9}
\]
whenever \(K\cap U\ne\varnothing\). In particular, the boundary intersection is nonempty.

**Proof.** Suppose that \(x\in K\cap U\) satisfies
\[
\sup_{K\cap\partial U}u<c<u(x).
\tag{10}
\]
When the boundary intersection is empty, choose any \(c<u(x)\). The compact set
\[
A=\{z\in\partial U:u(z)\ge c\}
\]
is disjoint from \(K\). Choose \(L>\max_{\partial U}u\) and use the barrier lemma to obtain \(b\in\mathcal V_c\) with \(b=c\) on \(K\), \(b\ge c\) everywhere, and \(b>L\) on \(A\).

On \(A\) one has \(b>u\); on its complement in \(\partial U\), one has \(b\ge c>u\). The continuous function \(b-u\) therefore has a strictly positive minimum on the compact boundary. It remains positive on a boundary collar, so (6) applies.

The new function \(w\in\mathcal V_c\) has \(w(x)=u(x)-c>0\). But \(K\) is not contained in the coordinate neighborhood containing \(\overline U\), by the Chern-current input above. Choose \(y\in K\setminus\overline U\); then \(w(y)=0\). This contradicts constancy of \(w\) on \(K\) and proves (9). \(\square\)

Decreasing local smooth psh regularization extends (9) to upper semicontinuous psh functions. A strict boundary gap persists under this regularization: on a compact boundary the suprema of a decreasing sequence of upper semicontinuous functions decrease to the supremum of its limit. Thus every point of every fiber belongs to a local maximum set, rather than only points in the support of a selected Chern current.

## A neighborhood Liouville property

**Corollary.** Every continuous psh function defined on a neighborhood of an entire fiber \(K\) is constant on \(K\). The same holds for every holomorphic function defined on such a neighborhood.

**Proof.** If a continuous psh function \(u\) is nonconstant on \(K\), choose \(c\) strictly between its minimum and maximum there. Take an open neighborhood \(U\) of \(K\) whose closure lies in the domain of \(u\). Its boundary is disjoint from \(K\). The barrier lemma gives \(b=c\) on \(K\) and \(b>u\) on a neighborhood of \(\partial U\). The modification (6) is then a continuous admissible difference with
\[
w|_K=(u-c)_+.
\]
This is nonconstant, a contradiction. If the domain of \(u\) is all of \(X\), constancy follows directly from the psh maximum principle on the compact connected manifold. Apply the first assertion to the real and imaginary parts of a holomorphic function to obtain the second. \(\square\)

The local maximum property also passes to every closed union of fibers: at a point of that union apply (9) to its individual fiber, whose boundary intersection is contained in the boundary intersection of the union. In particular, every common level set of finitely many members of \(\mathcal A_c\) is a local maximum set. This assertion does not say that such a union is connected.

## The precise pseudoconcavity convention

For clarity, (9) implies the \(p=1\) definition used by [Dinh–Lawrence, Definition 2.1, p. 319](https://afst.centre-mersenne.org/item/10.5802/afst.1051.pdf#page=4). Take a relatively compact local domain \(U\), a holomorphic map \(f\) from a neighborhood of \(\overline U\) to \(\mathbb C\), and put
\[
\Gamma=f(K\cap\partial U).
\]
For every polynomial \(p\), apply (9) to the smooth psh function \(|p\circ f|^2\). It follows that
\[
f(K\cap U)\subset\widehat\Gamma,
\tag{11}
\]
where \(\widehat\Gamma\) is the one-variable polynomial hull. For a compact subset of \(\mathbb C\), this hull is the complement of the unbounded component \(\Omega_\infty\) of \(\mathbb C\setminus\Gamma\). Hence
\[
f(K\cap U)\cap\Omega_\infty=\varnothing.
\tag{12}
\]
This is exactly their required image condition for \(1\)-pseudoconcavity. Both the condition and the analyticity conclusion used below are local, so coordinate neighborhoods suffice. The local-maximum terminology also agrees with [Bianchi–Mongodi, Definition 2.9 and Theorem 2.11](https://people.cs.dm.unipi.it/bianchi/papers/General_Levi_BM.pdf#page=5).

## Finite-area fibers are exceptional

**Corollary.** If a fiber \(K\) has locally finite two-dimensional Hausdorff measure, then it is a compact complex analytic set of pure dimension one.

Indeed apply [Dinh–Lawrence, Corollary 3.8, pp. 326–327](https://afst.centre-mersenne.org/item/10.5802/afst.1051.pdf#page=11) with \(p=1\) and the compact exceptional set empty. Its hypotheses are the pseudoconcavity established in (12) and the stated local measure bound.

The quotient theorem supplies a countable set \(Q_{\mathrm{alg}}\subset Q\) containing every value whose fiber is contained in a proper analytic subset: any supported Chern current then contains one of the countably many null algebraic curves. Therefore
\[
q\notin Q_{\mathrm{alg}}
\quad\Longrightarrow\quad
\mathcal H^2|_{\pi^{-1}(q)}
\text{ is not locally finite everywhere.}
\tag{13}
\]
In particular, no such fiber has finite total area. This does not assert that its Hausdorff dimension is strictly greater than two; infinite two-dimensional measure alone does not imply that.

## Four smooth observables cannot be independent

**Theorem.** If \(v_1,\ldots,v_4\in\mathcal A_c\cap C^\infty(X,\mathbb R)\), then
\[
\boxed{\operatorname{rank}_{\mathbb R}d(v_1,v_2,v_3,v_4)\le3
\quad\text{at every point of }X.}
\tag{14}
\]
In particular, this holds for four smooth members of \(\mathcal V\).

**Proof.** Write \(F=(v_1,\ldots,v_4)\). Each coordinate factors continuously through \(Q\). Suppose \(dF\) has rank four somewhere. The submersion theorem gives a nonempty open set \(O\subset\mathbb R^4\) contained in \(F(X)\). Sard's theorem implies that almost every \(t\in O\) is a regular value of the global map \(F\).

For such a \(t\), the level set \(F^{-1}(t)\) is a nonempty compact smooth real surface. It has finite two-dimensional Hausdorff measure: finitely many relatively compact smooth coordinate graphs cover it, and each graph has bounded area density on its compact parameter domain. Every quotient fiber meeting this level set is contained in it, because \(F\) factors through \(\pi\). Such a fiber has locally finite \(\mathcal H^2\), so the previous corollary makes it a compact analytic curve. Its quotient value belongs to \(Q_{\mathrm{alg}}\).

Write \(F=\overline F\circ\pi\). We have proved
\[
\{t\in O:t\text{ is a regular value of }F\}
\subset\overline F(Q_{\mathrm{alg}}).
\tag{15}
\]
The right side is countable; the left side has full measure in a nonempty open subset of \(\mathbb R^4\). This contradiction proves (14). \(\square\)

No smoothness of \(\pi\) or of \(Q\), and no local connectedness of its fibers, was used. The theorem concerns smooth observables already in the intrinsic algebra. It does not provide a smoothing operation preserving that algebra or bound the topological dimension of \(Q\).

## Limit of the promotion

The new maximum-gluing mechanism upgrades the entire fiber, not just a selected current support: fibers are connected and pseudoconcave, and finite-area fibers are analytic. The rank obstruction identifies a missing regularity property of any proposed four-dimensional smooth quotient.

Connectedness and pseudoconcavity alone do not supply analytic disks as a local conclusion. [Harz–Shcherbina–Tomassini](https://arxiv.org/abs/1006.1059) construct pseudoconcave Wermer-type sets with no nonconstant analytic disk; [their subsequent Lemma 6.2](https://arxiv.org/html/1405.2250#S6) proves that the parameters can be chosen so that these sets are connected. Those noncompact examples do not realize the residual Calabi–Yau hypotheses. Neither locally finite fiber area nor sufficiently many smooth admissible coordinates has been established here. A holomorphic tangent distribution and identification of the canonical square remain open.
