# K3 double locus forces two components

Date: 2026-10-14. Status: proved for the projective semistable format stated below, over an algebraic curve or an analytic disc. This removes the proposed extension from two Fano-derived components to an arbitrary tree of such components. In fact, the tree hypothesis can be omitted. It does not prove that an arbitrary Calabi–Yau threefold admits this degeneration format.

## Statement

Let \(f:\mathcal X\to B\) be a projective flat family of relative dimension three with connected fibers, where \(B\) is either a smooth connected complex algebraic curve or a complex analytic disc. Fix \(0\in B\), and suppose that, after shrinking around \(0\):

* The total space \(\mathcal X\) is smooth, the fibers away from \(0\) are smooth, and the central fiber \(Z=\sum_{i=1}^N Y_i\) is a reduced simple normal crossing divisor.
* The smooth fibers \(X_t\) have \(\omega_{X_t}\simeq\mathcal O_{X_t}\).
* Every component satisfies \(H^2(Y_i,\mathcal O_{Y_i})=H^3(Y_i,\mathcal O_{Y_i})=0\).
* Every connected component of every nonempty double intersection \(Y_i\cap Y_j\) is a K3 surface.

Then \(N=2\), and \(S=Y_1\cap Y_2\) is one connected K3 surface. In particular, no triple or quadruple intersection occurs. Moreover,

\[
S\in|-K_{Y_i}|\quad(i=1,2),
\qquad
\omega_{\mathcal X/B}\simeq\mathcal O_{\mathcal X}
\]

locally around the central fiber. Here the anticanonical assertion refers to the divisor \(S\) on each of the two different components.

The component cohomology hypothesis holds if each \(Y_i\) is obtained from a smooth Fano threefold by a finite sequence of blowups along smooth centers. Kodaira vanishing gives \(H^q(\mathcal O)=0\) for \(q>0\) on the Fano threefold. For a blowup \(b:Y'\to Y\) of smooth varieties along a smooth center, \(Rb_*\mathcal O_{Y'}\simeq\mathcal O_Y\), so these groups are preserved. For the latter identity, take \(a=0\) in [Stacks Project, Lemma 50.17.1](https://stacks.math.columbia.edu/tag/0FUC), and use the vanishing of the higher structure-sheaf cohomology of the projective-space fibers of the exceptional divisor.

No Picard-rank hypothesis on either the general fiber or a component is used. The vanishings \(H^1(\mathcal O_{X_t})=H^2(\mathcal O_{X_t})=0\) in the strict Calabi–Yau convention are also unnecessary. Relative canonical triviality and relative minimality are not assumed.

## Cohomology proof

For \(0\le p\le3\), let

\[
Z^{[p]}=\coprod_{i_0<\cdots<i_p}Y_{i_0}\cap\cdots\cap Y_{i_p},
\]

with disconnected intersections included as disjoint unions. The alternating restriction maps form an exact resolution

\[
0\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_{Z^{[0]}}
\longrightarrow\mathcal O_{Z^{[1]}}
\longrightarrow\mathcal O_{Z^{[2]}}
\longrightarrow\mathcal O_{Z^{[3]}}
\longrightarrow0.
\]

Exactness is local in the SNC coordinates \(z_1\cdots z_r=0\). It reduces, monomial by monomial, to the augmented cochain complex of the simplex on the coordinate hyperplanes containing that monomial. Thus its hypercohomology spectral sequence is

\[
E_1^{p,q}=H^q(Z^{[p]},\mathcal O_{Z^{[p]}})
\Longrightarrow H^{p+q}(Z,\mathcal O_Z).
\]

Let \(e\) be the number of connected double surfaces. Since a K3 surface has \(h^2(\mathcal O)=1\),

\[
E_1^{1,2}\simeq\mathbb C^e.
\]

Every differential entering or leaving this term vanishes:

* The incoming \(d_1\) has source \(E_1^{0,2}=0\), by the component hypothesis.
* The outgoing \(d_1\) has target \(E_1^{2,2}=0\), since triple strata are curves.
* The outgoing \(d_2\) has target \(E_2^{3,1}=0\), since quadruple strata are points.
* For \(r\ge3\), the outgoing target has \(p=1+r\ge4\), outside the resolution. For \(r\ge2\), an incoming source has negative \(p\).

Consequently

\[
E_\infty^{1,2}=E_1^{1,2}\simeq\mathbb C^e,
\qquad
e\le h^3(Z,\mathcal O_Z).
\tag{1}
\]

This is a statement about a graded piece of the filtration on \(H^3\); it does not require degeneration of the whole spectral sequence at \(E_1\).

In the algebraic case, smooth and normal crossing varieties have Du Bois singularities. Du Bois's proper flat base-change theorem therefore makes every \(R^qf_*\mathcal O_{\mathcal X}\) locally free and compatible with base change. See [Du Bois, Théorème 4.6 and Exemple 4.7, printed page 69](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf#page=30); [Friedman–Laza, Theorem 1.1](https://arxiv.org/pdf/2205.04729#page=1) is a modern formulation near a Du Bois fiber.

For a projective family over an analytic disc, the same structure-sheaf cohomology constancy follows by taking \(p=0\) in [Steenbrink, *Mixed Hodge Structure on the Vanishing Cohomology*, Corollary 2.10, printed page 536](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/steenbrink2.pdf#page=7). Its setup in [§2.1, printed page 533](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/steenbrink2.pdf#page=5) is a smooth total space projective over the unit disc, smooth away from the central normal crossing fiber; in the reduced semistable case the degree-zero relative logarithmic differential sheaf is \(\mathcal O\). Thus, in either setting,

\[
h^3(Z,\mathcal O_Z)
=h^3(X_t,\mathcal O_{X_t})
=h^0(X_t,\omega_{X_t})
=1.
\tag{2}
\]

The last two equalities use Serre duality, canonical triviality, and connectedness of \(X_t\).

The dual graph has \(N\) vertices and \(e\) edges, counting each connected double surface separately. It is connected, hence \(e\ge N-1\). Equations (1)–(2) imply \(N\le2\). If \(N=1\), then \(Z=Y_1\) and the component hypothesis gives \(h^3(Z,\mathcal O_Z)=0\), contradicting (2). Thus \(N=2\) and \(e=1\), as asserted.

The same argument, before imposing the K3 condition, gives the useful inequality

\[
\sum_{S\subset Z^{[1]}} h^2(S,\mathcal O_S)
\le h^3(X_t,\mathcal O_{X_t})
\tag{3}
\]

whenever \(H^2(Y_i,\mathcal O_{Y_i})=0\). The sum is over connected double surfaces. Thus the theorem controls double surfaces with positive geometric genus; it does not bound additional surfaces with geometric genus zero.

## Elementary tree proof

For the original tree question, an Euler-characteristic argument avoids the Du Bois theorem entirely. More generally, assume there are no triple intersections, every component has \(\chi(\mathcal O_{Y_i})=1\), and every connected double surface is K3. The short resolution

\[
0\longrightarrow\mathcal O_Z
\longrightarrow\bigoplus_i\mathcal O_{Y_i}
\longrightarrow\bigoplus_{S\subset Z^{[1]}}\mathcal O_S
\longrightarrow0
\]

gives

\[
\chi(\mathcal O_Z)=N-2e.
\]

Euler characteristic is constant in a proper flat algebraic family, by [Stacks Project, Lemma 36.32.2](https://stacks.math.columbia.edu/tag/0B9T); the analytic semistable family also has this property by the structure-sheaf cohomology constancy above. Serre duality in odd dimension gives \(\chi(\mathcal O_{X_t})=0\) when \(\omega_{X_t}\simeq\mathcal O_{X_t}\). Hence \(N=2e\). Connectedness gives \(e\ge N-1\), so \(N\le2\); the equation excludes \(N=1\), leaving \(N=2,e=1\).

For a tree, \(e=N-1\), and the calculation is simply

\[
0=\chi(\mathcal O_Z)=N-2(N-1)=2-N.
\]

A tree has no triple intersection because such an intersection would produce a triangle in its dual graph. This elementary argument only requires the stated Euler characteristics, not the stronger component cohomology vanishings in the full SNC theorem.

## Relative canonical distinction

Work over the local curve base, and suppose the generic fiber has trivial canonical bundle. A nowhere vanishing generic volume form determines a rational section of the relative dualizing line bundle, whose divisor is vertical:

\[
\omega_{\mathcal X/B}\simeq
\mathcal O_{\mathcal X}\!\left(\sum_i a_iY_i\right).
\]

Multiplication of the form by the local parameter shifts all \(a_i\) by the same integer, since \(\sum_iY_i=\operatorname{div}(t)\). This is the generic-form construction in [Mustaţă–Nicaise, §4.2.2](https://arxiv.org/pdf/1212.6328#page=19). Over an analytic disc, one can instead choose a local generator of the rank-one sheaf \(f_*\omega_{\mathcal X/B}\): its local freeness and base change follow by relative duality from the constancy of \(R^3f_*\mathcal O_{\mathcal X}\) used above. On a smooth fiber the resulting nonzero section of its trivial canonical bundle has no zeros, so the divisor of the relative section is again vertical with integral coefficients.

Write \(D_{ij}=Y_i\cap Y_j\), interpreted as a divisor on \(Y_i\), and \(D_i=\sum_{j\ne i}D_{ij}\). Since \(Y_i|_{Y_i}\sim-D_i\), adjunction yields

\[
K_{Y_i}+D_i
\sim\sum_{j\ne i}(a_j-a_i)D_{ij}.
\tag{4}
\]

Thus generic canonical triviality alone does not justify replacing the right side by zero. If the relative canonical bundle is trivial, all coefficients can be taken equal and (4) becomes \(K_{Y_i}+D_i\sim0\).

Under the theorem's component and double-surface hypotheses, however, the already proved two-component conclusion forces relative triviality. Write

\[
\operatorname{div}(\omega)=aY_1+bY_2,
\qquad r=b-a\in\mathbb Z.
\]

Equation (4) now reads

\[
K_{Y_1}\sim(r-1)S,
\qquad
K_{Y_2}\sim(-r-1)S.
\tag{5}
\]

Serre duality and \(H^3(\mathcal O_{Y_i})=0\) give \(h^0(K_{Y_i})=0\). If \(r\ge1\), the first divisor in (5) is effective, including the zero divisor when \(r=1\), contradicting \(h^0(K_{Y_1})=0\). If \(r\le-1\), the second divisor is effective and gives the same contradiction on \(Y_2\). Integrality leaves only \(r=0\). Therefore \(K_{Y_i}\sim-S\) on both components, and

\[
\omega_{\mathcal X/B}\simeq
\mathcal O_{\mathcal X}(a(Y_1+Y_2))
\simeq\mathcal O_{\mathcal X}
\]

over the local base. This proves the additional assertion in the statement. Neither a positivity theorem for canonical divisors nor a relative minimal-model hypothesis is needed.

For comparison, if relative triviality is assumed from the outset, adjunction on a K3 double surface \(S\subset D_i\) gives

\[
0\sim(K_{Y_i}+D_i)|_S
=K_S+(D_i-S)|_S
=(D_i-S)|_S.
\]

The last divisor is effective and is supported on triple curves. A nonzero effective divisor on a projective surface cannot be linearly trivial, so there are no triple curves. The boundaries \(D_i\) are therefore disjoint unions of K3 surfaces. If \(H^2(Y_i,\mathcal O_{Y_i})=0\), the sequence

\[
0\longrightarrow\omega_{Y_i}
\longrightarrow\mathcal O_{Y_i}
\longrightarrow\mathcal O_{D_i}
\longrightarrow0
\]

and Serre duality imply that \(H^0(\mathcal O_{Y_i})\to H^0(\mathcal O_{D_i})\) is surjective. A nonempty \(D_i\) is consequently connected. Each vertex has valency one, so a connected reducible fiber has two components. This is a valid log-adjunction proof with the extra relative triviality hypothesis; the cohomology proof above establishes the two-component conclusion without that hypothesis.

There is also a useful local consequence of (4) when triple intersections are absent. Restriction to a K3 double surface \(S\subset D_{ij}\) gives

\[
N_{S/Y_i}^{\otimes(a_j-a_i)}\simeq\mathcal O_S.
\]

The Picard group of a K3 surface has no torsion. Hence a nontrivial normal bundle forces \(a_j=a_i\). This observation does not remove the need to discuss vertical twists when a normal bundle is trivial.

## Blowup example

Let \(X\) be a smooth connected projective Calabi–Yau threefold. Blow up a point \((p,0)\) in the trivial family \(X\times\mathbb A^1\), and denote the exceptional divisor by \(E\). The resulting total space is smooth; its general fiber is still \(X\), and its central fiber is

\[
\operatorname{Bl}_pX\ \cup_{\mathbb P^2}\ \mathbb P^3.
\]

This is a projective semistable family. For example, in one blowup chart,

\[
(z_1,z_2,z_3,t)=(x,xv_2,xv_3,xv_4),
\qquad t=xv_4,
\]

so the central divisor is reduced SNC. The general blowup construction and its central divisor are recorded in [Stacks Project, §42.53, parts (1), (3)–(6)](https://stacks.math.columbia.edu/tag/0FBG).

The blowup center has codimension four in the total space, hence

\[
\omega_{\operatorname{Bl}_{(p,0)}(X\times\mathbb A^1)/\mathbb A^1}
\simeq\mathcal O(3E).
\]

The coefficient can also be read directly from

\[
dz_1\wedge dz_2\wedge dz_3\wedge dt
=x^3\,dx\wedge dv_2\wedge dv_3\wedge dv_4.
\]

Its restriction to \(E\simeq\mathbb P^3\) is \(\mathcal O_{\mathbb P^3}(-3)\), so the relative canonical bundle is nontrivial despite generic canonical triviality. This is also the codimension-four case of [Mustaţă–Nicaise, Example 4.1.6](https://arxiv.org/pdf/1212.6328#page=18).

The example has a \(\mathbb P^2\) double surface and a component birational to \(X\), so it does not satisfy the theorem's K3-double and component-cohomology hypotheses. It isolates the logical distinction in (4).

## Consequence for the exploration

Allowing three or more Fano-derived components while keeping every connected double surface K3 cannot enlarge this projective semistable degeneration class: the cohomology theorem forces the central fiber back to two components. This applies even when the proposed dual complex contains cycles or higher simplices. The integer-weight argument then shows that their unique double K3 is anticanonical on both components, recovering the log Calabi–Yau condition without adding it as an assumption.

A broader degeneration program must therefore change at least one substantive condition, for example allow double surfaces with geometric genus zero or components with nonzero \(H^2(\mathcal O)\). This topology result does not settle the separate issue of sequential or intersecting blowup centers on the two surviving components, and it supplies no universality theorem for arbitrary Calabi–Yau threefolds.
