# K3 interface propagation

Date: 2026-10-27. Status: a new derived scope extension of the recorded K3-chain obstruction, pending separate mathematical review. The statement concerns connected SNC threefolds with smooth projective components and trivial dualizing sheaf. It does not prove that every strict projective Calabi–Yau threefold admits such a degeneration.

## Statement

Let

\[
X_0=\bigcup_{v\in I}V_v
\]

be a connected proper simple normal crossing complex threefold. Assume that every irreducible component \(V_v\) is smooth and projective and that \(\omega_{X_0}\simeq\mathcal O_{X_0}\). If one connected component of one double intersection \(V_v\cap V_w\) is a smooth K3 surface, then:

* Every connected double surface is a smooth K3 surface.
* There are no triple intersections.
* Every component has at most two connected double surfaces in its boundary.
* The dual graph is a finite path or cycle, with one edge for each connected double surface, including parallel edges.
* All double K3 surfaces are mutually isomorphic along the path or cycle.

If \(X_0\) has a component with exactly one double boundary, the graph is a path. If \(X_0\) is the central fiber of a projective semistable degeneration whose smooth fibers satisfy \(H^1(\mathcal O)=0\), the graph is also a path.

Thus the hypotheses “all double surfaces are K3” and “no triple intersections” in the earlier [multicomponent gluing argument](multicomponent-gluing.md) are automatic once a single smooth K3 double surface occurs. One cannot attach a mixed-boundary or triple-intersection network to such a K3 interface while retaining the displayed smooth-component SNC and log Calabi–Yau hypotheses.

## Source

[Filipazzi–Svaldi, *On the connectedness principle and dual complexes for generalized pairs*, arXiv:2010.08018v3, Theorem 1.1](https://arxiv.org/html/2010.08018v3#S1.Thmtheorem1.1) says that a disconnected non-klt fiber of a relatively log-trivial generalized pair has exactly two connected components; its dlt model is generalized plt near that fiber and is birational to a standard \(\mathbb P^1\)-link after an étale base change. Apply the theorem over \(\operatorname{Spec}\mathbb C\), with zero moduli part. Since the pairs below are already smooth SNC and hence dlt, their identity maps are dlt models. The étale change of the algebraically closed point has no effect.

The original three-dimensional plt assertion also follows from [Hacon–Han, *On a connectedness principle of Shokurov–Kollár type*, arXiv:1801.01801v2, Theorem 1.2](https://arxiv.org/pdf/1801.01801). The standard-link birational identification is used in the same scope as [the existing link note](multicomponent-link.md).

## Local propagation

For a component \(V\), let \(B\) be its full reduced double boundary. Adjunction for the SNC variety gives

\[
K_V+B\sim0.
\tag{1}
\]

Suppose one boundary component \(S\subset B\) is a smooth K3 surface. Write \(B=S+T\), where \(T\) is the sum of all other boundary components. Further adjunction gives

\[
K_S+T|_S\sim0.
\]

As \(K_S\sim0\), the effective Cartier divisor \(T|_S\) is linearly trivial. An effective linearly trivial divisor on a connected projective variety is zero: its section is a constant after trivializing the line bundle, and a nonzero constant has no zero divisor. Therefore

\[
S\cap T=\varnothing.
\tag{2}
\]

The SNC hypothesis ensures that any nonempty intersection of two distinct boundary surfaces is a divisor on each; thus equation (2) excludes all triple intersections involving \(S\), including any possible zero-dimensional contact.

If \(T=0\), the component \(V\) is a one-boundary endpoint. If \(T\ne0\), its entire boundary is disconnected, so Theorem 1.1 applies to the smooth dlt pair \((V,B)\). It has two connected boundary components and is plt. In a smooth SNC pair with reduced boundary, two meeting boundary components give discrepancy \(-1\) on the blowup of their codimension-two intersection, so plt forces all boundary components to be pairwise disjoint. It follows that \(T\) itself is a single smooth connected irreducible surface, say \(S'\).

The standard \(\mathbb P^1\)-link identifies \(S\) and \(S'\) birationally. By disjointness and (1), adjunction also gives \(K_{S'}\sim0\). A smooth projective surface birational to a K3 surface and with trivial canonical bundle is itself a K3 surface; both surfaces are minimal, so their birational map is an isomorphism. Consequently

\[
B=S+S',\qquad S'\simeq S,
\tag{3}
\]

and these two surfaces are disjoint.

## Global propagation

Start with the assumed K3 double surface \(S=V_v\cap V_w\), interpreted as one connected component if that intersection is disconnected. Apply the local argument to both adjacent threefold components. Every outgoing double surface is either absent or is another K3 isomorphic to \(S\). Repeating this argument propagates along every edge reachable from the initial one.

The central fiber has finitely many components. Its incidence graph is connected because \(X_0\) is connected, and distinct components of an SNC variety cannot meet only in a lower-dimensional locus without a double surface. Thus every component and every double surface is reached. All vertices have degree at most two, every boundary is a disjoint union of one or two K3 surfaces, and no triple stratum survives. A finite connected graph with an edge and all vertex degrees at most two is a path or a cycle. If any vertex has degree one, it is a path.

This argument does not assume projectivity of the whole reducible variety. Projectivity of each \(V_v\) suffices for the connectedness theorem and the surface argument.

## Excluding a cycle in a projective smoothing

For completeness, suppose \(X_0\) is the reduced SNC central fiber of a projective semistable degeneration. The absence of triple intersections gives

\[
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\bigoplus_v\mathcal O_{V_v}
\longrightarrow\bigoplus_e\mathcal O_{S_e}
\longrightarrow0.
\]

All components and double surfaces are connected, so the cokernel of the degree-zero restriction map is \(H^1(\Gamma,\mathbb C)\). The cohomology sequence therefore injects

\[
H^1(\Gamma,\mathbb C)\hookrightarrow H^1(X_0,\mathcal O_{X_0}).
\]

Semistable Hodge base change, equivalently the Du Bois cohomology invariance already used in [the chain note](multicomponent-gluing.md), gives \(h^1(X_0,\mathcal O_{X_0})=h^1(X_t,\mathcal O_{X_t})\). A smooth fiber with \(H^1(\mathcal O)=0\) thus excludes the cycle. For the Bini–Favale application, its initial one-boundary component already excludes the cycle, so this additional family argument is unnecessary.

## Construction consequence

Suppose a connected SNC log Calabi–Yau central fiber with smooth projective components contains a Bini–Favale component \((Y_n,D_n)\), with its full double boundary equal to its smooth anticanonical K3 \(D_n\). Ordinary blowups along smooth curves in that boundary are permitted as in the earlier chain note. No hypothesis on the other double-surface types or on triple intersections is imposed.

The propagation theorem forces the entire central fiber into the smooth disjoint-K3 chain class. If there is a semistable smoothing with smooth total space, the normal-bundle matching required in the existing [section transport](multicomponent-gluing.md) and [big cap obstruction](big-cap-obstruction.md) holds. Their conclusions give

\[
4n+2=L_n^2\le72,
\qquad n\le17.
\]

The arbitrary-link [divisor budget](link-divisor-budget.md) and [conic bound](link-conic-bound.md) then give their established finite set of smoothing Hodge pairs in the same Bini–Favale construction scope, allowing arbitrary chain length and arbitrary smooth internal links.

Accordingly, adjoining triple intersections or non-K3 double surfaces elsewhere in an SNC log-trivial completion cannot evade the existing obstruction: those additions are impossible once the unchanged K3 interface is retained.

## Limit

The theorem requires the central dualizing sheaf to be trivial. A general semistable model of a Calabi–Yau degeneration can carry nonzero vertical discrepancies and need not satisfy this condition. Passing to a minimal dlt model can introduce singular components and quotient differentials, outside the present smooth SNC proof. The theorem also does not address modifications that replace the initial K3 by a reducible or non-K3 boundary, or a smoothing whose total space is singular and has not been put in this precise form.

There is still no construction of an unbounded sequence of smooth strict projective Calabi–Yau threefolds, and no unrestricted Hodge bound follows.
