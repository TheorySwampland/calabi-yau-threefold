# Node period obstruction for a mixed small target

Status: complete scoped derivation, pending independent review. Batch 27, 2026-10-16. The global smoothability criterion used here is Namikawa's theorem, not a new theorem attributed to this exploration. The new application combines its precise quotient relation space, a direct period proof valid at arbitrary contact order, and the completed quadratic Milnor bound to constrain mixed transitions and classify moduli gain one.

## Statement

Let $f:X\to Y$ be a projective small crepant resolution, where $X$ is a smooth projective strict Calabi–Yau threefold and $Y$ has isolated cDV singularities. Let $C_1,\ldots,C_{N_0}$ be the exceptional curves over its ordinary double points. Let $E_1,\ldots,E_{n_1}$ be all irreducible exceptional curves over the other singular points, and put

\[
V_1=\operatorname{span}_{\mathbf Q}\{[E_a]\}
\subset H_2(X,\mathbf Q),\qquad
\overline C_i=[C_i]\bmod V_1.
\]

Then $Y$ admits a projective smoothing if and only if

\[
\boxed{
\sum_{i=1}^{N_0}a_i\overline C_i=0
\quad\text{for some }a_i\in\mathbf Q\setminus\{0\}.
}
\tag{1}
\]

When there are no nodes the condition is empty and smoothability follows. When there are nodes, (1) is a full-support relation among the projected node classes. It does not require a relation among the node classes alone in $H_2(X)$, and it does not require nonzero coefficients at every nonnodal component.

In particular, if even one node occurs, the full exceptional relation space has positive dimension:

\[
\boxed{n-r\ge1,\qquad n=N_0+n_1,\quad
r=\dim\operatorname{span}\{[C_i],[E_a]\}.}
\tag{2}
\]

Consequently a target containing a node and having globally independent exceptional components is not smoothable, regardless of the other locally smoothable cDV germs. With exactly one node, the criterion is simply $[C_1]\in V_1$.

For an actual smoothing $X'$, put $g=h^{2,1}(X')-h^{2,1}(X)$. If $g=1$, exactly one of the following occurs:

* every singularity is a node, and the entire exceptional configuration is one circuit, with $N_0=r+1$;
* there is one singular point with $(n,\mu)=(1,3)$, analytically $uv=z^2+t^4$, and $r=1$;
* there is one ordinary-triple suspension $uv=zt(z+t)$, with $(n,\mu,r)=(2,4,2)$.

In particular, a gain-one transition cannot mix nodes and nonnodes. The first alternative allows the actual 53-node circuit with $r=52$. The last alternative is realized by [the toric prism transition](toric-prism-ordinary-triple-transition.md).

## Primary global criterion

[Namikawa, *Stratified local moduli of Calabi–Yau threefolds*, Theorem 2.5](https://archive.mpim-bonn.mpg.de/3412/1/preprint_1995_6.pdf#page=12) applies to a projective threefold with terminal singularities and trivial canonical bundle. It resolves only the ordinary double points, allowing that partial resolution to be nonprojective. Smoothability is equivalent to a relation among the resulting exceptional node curves with every coefficient nonzero.

The sufficient direction, with the more general isolated canonical hypersurface hypothesis, is also [Friedman–Laza, *Deformations of singular Fano and Calabi–Yau varieties*, Corollary 5.10(ii)](https://arxiv.org/pdf/2203.04823#page=44). Their Remark 5.11 explicitly identifies Namikawa's terminal statement as an equivalence. Thus there is a primary all-order global theorem here; an arbitrary local smoothing or a partial-support relation is not being substituted for it.

To express that theorem on the fixed smooth projective $X$, let $Y^\sharp\to Y$ be the analytic partial small resolution at the nodes alone. It is obtained by retaining the chosen local resolutions there and gluing to $Y$ away from those points. The map $X\to Y^\sharp$ collapses exactly the nonnodal exceptional fibers. Those fibers are connected configurations with $H_1=0$. The homology sequence of this quotient therefore gives

\[
H_2(Y^\sharp,\mathbf Q)
\simeq H_2(X,\mathbf Q)/V_1.
\tag{3}
\]

Namikawa's criterion becomes (1) over $\mathbf C$. The kernel is defined over $\mathbf Q$, and a vector space over an infinite field cannot be a union of its finitely many coordinate hyperplanes. Thus full support over $\mathbf C$ is equivalent to full support over $\mathbf Q$.

The smoothing can be made projective. Rational singularities give $H^2(Y,\mathcal O_Y)=H^2(X,\mathcal O_X)=0$, so an ample line bundle on $Y$ extends over a sufficiently small smoothing disk and remains ample. Strict Calabi–Yau vanishings and the trivial canonical bundle persist. No projectivity of $Y^\sharp$ is needed for this conclusion.

## Direct period proof of necessity

The following proof explains why arbitrary contact order at the nodes does not evade (1) or (2).

Choose disjoint compact resolved Milnor neighborhoods $U_p\subset X$, with links $L_p=\partial U_p$, and let $M$ be their common exterior. Each $U_p$ retracts onto its exceptional curve configuration and has the homology of a wedge of $n_p$ two-spheres. In particular, $H^3(U_p)=0$, and the inclusion induces $H_2(L_p,\mathbf Q)\simeq H_2(U_p,\mathbf Q)$. These are the local topological facts in [cdv-small-transition-loss.md](cdv-small-transition-loss.md).

The Mayer–Vietoris sequence contains

\[
H^3(M,\mathbf C)
\longrightarrow\bigoplus_pH^3(L_p,\mathbf C)
\xrightarrow{\partial}H^4(X,\mathbf C).
\tag{4}
\]

By Poincaré duality on each oriented five-dimensional link and on $X$, the map $\partial$ identifies, up to a fixed orientation sign on each summand, with

\[
\bigoplus_p H_2(U_p,\mathbf C)\longrightarrow H_2(X,\mathbf C),
\tag{5}
\]

the inclusion map on exceptional curve classes. One can also obtain this identification from the relative sequence for $(X,M)$ and excision; it is not a comparison of unrelated bases.

Suppose $\mathcal Y\to\mathbb D$ is an actual smoothing of $Y$. After shrinking, its smooth fibers carry a relative holomorphic volume form $\Omega_t$ whose central value generates $\omega_Y\simeq\mathcal O_Y$. Indeed the family is Gorenstein, and $H^1(Y,\omega_Y)=0$ lets this central section extend; its zero locus misses the central fiber and hence misses all nearby fibers after shrinking. The exteriors of the Milnor neighborhoods form a smooth family with boundary and can be identified with $M$.

The restricted form $\Omega_t|_M$ is closed. Its link classes therefore lie in the kernel of (4), producing a relation in (5). It remains to check that its node coordinates do not vanish.

At a node, the holomorphic Morse lemma with parameters writes the family as

\[
z_1^2+z_2^2+z_3^2+z_4^2=a_p(t),
\qquad a_p(0)=0,
\tag{6}
\]

with $a_p(t)\ne0$ on a sufficiently small punctured disk. The form is a holomorphic unit times the residue form of (6). If $\gamma_p(t)$ is its vanishing three-sphere, scaling $z=\sqrt{a_p(t)}\,x$ gives

\[
\int_{\gamma_p(t)}\Omega_t
=a_p(t)\bigl(c_p(t)+O(a_p(t))\bigr),
\qquad c_p(0)\ne0.
\tag{7}
\]

The constant is nonzero because the residue form integrates nontrivially over the real sphere in the standard smooth quadric. Odd terms in the holomorphic unit integrate to zero; higher even terms contribute higher powers of $a_p(t)$. Thus (7) is nonzero for every sufficiently small $t\ne0$.

At a node, $H_3(L_p,\mathbf Q)\to H_3(F_p,\mathbf Q)$ is an isomorphism, so this nonzero period is exactly the nonzero coordinate of the link cohomology class. Consequently the relation in (5) has a nonzero coefficient at every node, proving necessity of (1) after quotienting by $V_1$.

In particular, if $a_p(t)=t^{m_p}u_p(t)$ with $m_p>1$ and $u_p(0)\ne0$, the period vanishes to order $m_p$ but is still nonzero on the punctured disk. The proof does not replace a higher-order smoothing by its possibly zero first-order tangent vector, and it does not assume that the monodromy is a primitive transvection.

## Sharpened nonnodal budget

Write

\[
d=n-r,\qquad D=\sum_{p\text{ nonnode}}\frac{\mu_p-n_p}{2}.
\]

The actual-transition identity is

\[
g=d+D.
\tag{8}
\]

The completed local results give $D\ge s_1$, $n_1\le2D$, and $\mu_1\le4D$, where $s_1$ counts nonnodes and $\mu_1$ is their total Milnor number. Set $\varepsilon=1$ if at least one node occurs, and $\varepsilon=0$ otherwise. Equation (2) gives $d\ge\varepsilon$. Hence

\[
\boxed{
s_1\le g-\varepsilon,\qquad
n_1\le2(g-\varepsilon),\qquad
\mu_1\le4(g-\varepsilon).
}
\tag{9}
\]

For a forward chain of actual projective small transitions, with arbitrary smooth projective deformations and flops between steps, let $G$ be the total increase of $h^{2,1}$ and let $m_0$ count the stages whose targets contain a node. Then

\[
\boxed{
\sum_js_{1,j}\le G-m_0,\quad
\sum_jn_{1,j}\le2(G-m_0),\quad
\sum_j\mu_{1,j}\le4(G-m_0).
}
\tag{10}
\]

Every mixed stage costs at least two units of deformation dimension: one from a genuine exceptional relation forced by its nodes and one from its nonnodal Milnor excess. This strengthens the preceding terminal budget without assuming any global deformation to nodes.

## Gain-one classification

Suppose $g=1$. If a node occurs, (2) and (8) force $d=1$ and $D=0$. Every singular point is therefore a node, and its full relation space is one-dimensional. By (1) its generator has full support, so no proper subset supports a relation: the entire configuration is one circuit. There is no bound on its size from this argument, consistently with [the actual 53-node example](schoen-fifty-three-node-circuit.md).

If no node occurs, every singularity contributes a positive integer to $D$. Equation (8) forces exactly one singular point, $D=1$, and $d=0$. Thus $r=n$ and $\mu=n+2$. The quadratic inequality $\mu\ge n^2$ forces $n\le2$.

For $n=2$, one has $\mu=4$, and [the completed local classification](cdv-root-milnor-bound.md) identifies the ordinary-triple suspension.

For $n=1$, one has $\mu=3$. The same elementary Jacobian estimate used there excludes Hessian rank at most one: after splitting off its nondegenerate quadratic part, a residual function in at least three variables with order at least three has Milnor number at least seven. Thus the equation has cA form $uv-f(z,t)$. The link calculation gives two branches of $f$. Their product formula is

\[
\mu(f)+2-1=\mu(f_1)+\mu(f_2)+2I(f_1,f_2)=4.
\tag{11}
\]

If either branch were singular, its Milnor number would be at least two and its intersection with the other branch at least two, contradicting (11). Both branches are smooth and their intersection multiplicity is two. This is the plane tacnode, analytically $z^2+t^4=0$, yielding the second case in the statement.

Their Hodge-sum losses are respectively $r-1$ for the node circuit, zero for the tacnode suspension, and one for the ordinary-triple suspension. Thus a gain-one loss exceeding one must be an entire nodal circuit; a hidden collection of independent nonnodal components cannot produce it.

## Projected circuit reduction

The quotient in (1) gives a precise version of the remaining circuit problem for arbitrary mixed targets. It is a quotient of actual exceptional curve homology, not a purported projective partial contraction.

Let $s=\dim V_1$, let $t$ be the rank of the projected node classes, and put

\[
c=n_1-s,\qquad k=N_0-t.
\]

Then

\[
r=s+t,\qquad d=c+k,\qquad g=c+k+D.
\tag{12}
\]

Assume the relation kernel of the projected node classes is spanned by vectors whose supports have size at most $b$. Projected classes may vanish; such a class is a one-element circuit. By (1), a basis chosen from those spanning vectors must cover every node coordinate. Thus

\[
N_0\le bk,\qquad t\le(b-1)k.
\]

Also $s=n_1-c\le2D-c$, so

\[
\boxed{
r\le(b-1)k+2D-c
\le\max\{2,b-1\}\,g.
}
\tag{13}
\]

For a family of actual mixed transitions with such a uniform bound $b$, put $B=\max\{2,b-1\}$. Along any forward chain in the family,

\[
\rho(X_0)\le\rho(X_m)+B\bigl(h^{2,1}(X_m)-h^{2,1}(X_0)\bigr).
\tag{14}
\]

Hence terminal bounds $(\rho,h^{2,1})\le(R,H)$ imply starting rank at most $R+BH$. The global period theorem supplies full support; a uniform support bound $b$ remains an additional geometric hypothesis. The 53-node circuit requires $b\ge53$ when applied to that entire relation space and satisfies (13) with equality $r=52g$.

No claim is made that the projected configurations in (13) can be contracted separately by a projective morphism. The analytic partial resolution used by Namikawa may be nonprojective. This distinction prevents the criterion from silently reintroducing an unjustified primitive factorization or a global nodal refinement.

## Remaining problem

The result excludes independent mixed node configurations and isolates all gain-one nonnodal transitions. It also shows that every stage containing nodes spends a relation dimension in addition to its nonnodal Milnor cost. It does not bound the sizes of actual projected node circuits, nor the integral complexity of their monodromy. The complementary [integral monodromy bound](nodal-integral-monodromy-bound.md) controls the node count by an explicit normalized integral determinant for actual nodal transitions, but leaves that determinant unbounded. These are the remaining global quantities capable of producing large rank with small moduli gain.
