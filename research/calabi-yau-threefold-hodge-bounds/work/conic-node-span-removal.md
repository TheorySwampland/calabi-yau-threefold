# Conic smoothing with isolated nodes in the fibre span

Date: 2026-10-25. Status: new geometric deduction from the mixed free-deformation calculation, small factorialization, and terminal Calabi–Yau smoothing, pending separate mathematical review. Extra isolated ordinary curves do not prevent an actual full smoothing when their numerical classes lie in the span of the conic fibres. The conclusion concerns the original target, not merely a smoothable partial resolution.

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume

$$
\operatorname{Exc}(g)=E\sqcup R_1\sqcup\cdots\sqcup R_M,
\tag{1}
$$

where $E$ is a smooth rational conic bundle over $C\simeq\mathbf P^1$, the $R_j$ are pairwise disjoint ordinary $(-1,-1)$ curves disjoint from $E$, and their images are distinct ordinary double points $q_j$ outside $C$. Near $C$, assume $g$ is the blowup of the reduced curve in the canonical hypersurface target. Let $N$ be the number of simple line-pair fibres of $E\to C$, and put

$$
d=E^3=8-N\le4,\qquad
V_E=\operatorname{span}_{\mathbf Q}\{[\ell]:\ell\text{ is a component of a fibre of }E\to C\}
\subset N_1(X)_{\mathbf Q}.
\tag{2}
$$

Suppose the additional curves satisfy

$$
\boxed{[R_j]\in V_E\quad\text{for every }j.}
\tag{3}
$$

Then $Z$ has an actual projective smoothing to a smooth strict Calabi–Yau threefold. Moreover one can choose that smoothing so that its first free conic section is nonzero at every marked fibre and has only simple zeros elsewhere.

Writing $\rho=\rho(X/Z)$, every actual nearby smooth fibre $T$ has

$$
\boxed{
\Delta h^{1,1}=-\rho,\qquad
\Delta h^{2,1}=2N-2+M-\rho,\qquad
\Delta S=2N-2+M-2\rho\ge M-4\ge-4.
}
\tag{4}
$$

The proof uses the [mixed conic and isolated-node free-lifting theorem](conic-isolated-node-free-lifting.md), which establishes

$$
T\operatorname{Def}(Z)\twoheadrightarrow
H^0\bigl(C,K_C^2(D)\bigr),\qquad
\dim\operatorname{Def}(Z)=h^{2,1}(X)+2N-2+M-\rho,
\tag{5}
$$

and smoothness of this deformation base. Here $D$ is the reduced degree-$N$ discriminant divisor. These statements include the outside node contributions; they are not obtained by applying the one-divisor tangent formula unchanged.

The numerical span condition is essential to the proof below. It does not mean that the individual outside curves can already be contracted by separate projective small faces. Constructing an appropriate factor of a larger contraction is a separate geometric step.

## Start with an actual free conic deformation

Choose a section

$$
s\in H^0(C,K_C^2(D))
\tag{6}
$$

which is nonzero at all marked points and has simple zeros elsewhere. Its degree is $N-4\ge0$, so such sections exist. Lift it using (5) and integrate the tangent vector in the smooth deformation base. This gives a projective one-parameter deformation

$$
\pi:\mathcal Z\longrightarrow\Delta,
\qquad \mathcal Z_0=Z.
\tag{7}
$$

The local calculation in [the free conic theorem](free-conic-smoothing.md#a-free-section-smooths-the-full-target) applies near $C$ without change: every sufficiently small nonzero fibre is smooth on a neighbourhood of the old conic centre. It makes no assertion yet about the $q_j$.

At an outside node the parameterized Morse lemma writes the deformation as

$$
xy-zw=f_j(\epsilon).
\tag{8}
$$

If $f_j$ is nonzero, the node smooths away from finitely many parameter values. If $f_j\equiv0$, the node persists. After shrinking, the only singularities of the noncentral fibres of (7) are such persistent ordinary double points. In particular those fibres are terminal Gorenstein Calabi–Yau threefolds.

All subsequent constructions may be made after a finite parameter base change. The conic argument is deliberately retained over the algebraic function field $k=\mathbf C(C)$ of the whole centre, rather than over a closed-point analytic disk.

## Small factorialization cannot alter the conic neighbourhood

Let $\mathcal Z'\to\Delta'$ be any finite parameter base change of (7), restricted to the germ at a point above zero. The total space is normal and a local complete intersection. Inversion of adjunction gives a plt pair $(\mathcal Z',Z)$, because the central canonical Gorenstein fibre is klt. Take a projective small $\mathbf Q$-factorialization

$$
\phi:\mathcal W\longrightarrow\mathcal Z'.
\tag{9}
$$

Existence and inversion of adjunction are the same inputs used in [the relative model construction](relative-generic-model-replacement.md#small-factorialization-and-movable-extension): [BCHM, Corollaries 1.4.3 and 1.4.5](https://arxiv.org/pdf/math/0610203#page=10). Since (9) is small, the central fibre $W_0$ is the strict transform of $Z$ and is still the Cartier divisor of the base parameter, with multiplicity one. Crepancy of the pairs and plt adjunction make $W_0$ irreducible, reduced, normal and Gorenstein canonical; its induced map

$$
\phi_0:W_0\longrightarrow Z
\tag{10}
$$

is crepant.

The volume-normalized free section has transverse square class

$$
a_1=\frac{s}{4\omega^2}\in k^*/k^{*2},
\tag{11}
$$

where $\omega$ is a nonzero rational differential on $C$. It has odd valuation at each marked point, hence is nonsquare. At the generic point of $C$, the family has formal equation

$$
xy-z^2+\epsilon a_1+O(\epsilon^2)=0.
\tag{12}
$$

The [free-conic class-group and parafactoriality argument](free-conic-null-prime-decrease.md#cartier-multiples-after-defining-the-generic-divisors) therefore applies after every finite parameter base change. If necessary one makes a further quadratic parameter extension: the completed generic-centre class group is then killed by two, because its split class group is $\mathbf Z$ and the quadratic Galois involution acts by $-1$. The same rational Cartier conclusion descends under the finite extension by norm.

Apply this divisor-by-divisor argument to the pushforward $B$ of a $\phi$-ample Cartier divisor. It makes a multiple of $B$ Cartier at the generic point of $C$. Near $C$, the total family is regular away from the central curve; any remaining failure of Cartierness is therefore confined to finitely many closed points of $C$. Four-dimensional complete-intersection parafactoriality extends the same multiple across those points. Thus $B$ is $\mathbf Q$-Cartier on a neighbourhood of the whole centre.

A projective small birational morphism to a $\mathbf Q$-Cartier locus of its pushed-forward ample divisor is an isomorphism there. Indeed the ample divisor and the pullback of its pushforward agree as rational divisors, since there is no exceptional divisor. Every contracted curve would then have degree zero against a relatively ample class. Consequently

$$
\boxed{\phi\text{ is an isomorphism on a neighbourhood of }C.}
\tag{13}
$$

This argument does not claim factoriality of every closed-point analytic completion. It concerns the actual algebraic divisors on the projective family and uses the nonsquare function on the entire curve.

## The span condition excludes every remaining central modification

Outside $C$ and the $q_j$, the central fibre is smooth. A small projective morphism to a smooth locus is an isomorphism. By (13), the only possible nontrivial part of (10) lies over some of the $q_j$.

A crepant projective birational morphism over an ordinary double point is either an isomorphism or one of its two small resolutions. There is no crepant exceptional divisor over a terminal node. Therefore (10) is small and, if nontrivial, resolves at least one outside node.

Choose a $\phi_0$-ample Cartier divisor $A$ on $W_0$, and take its strict transform $\widetilde A$ on the smooth $X$. This is a Cartier divisor. Near $E$, equation (13) identifies $W_0$ with $Z$, so $\widetilde A$ is the pullback of a Cartier divisor on the target neighbourhood. In particular

$$
\widetilde A\cdot V_E=0.
\tag{14}
$$

Suppose $q_j$ is resolved by (10). The original $X\to Z$ and $W_0\to Z$ use either the same local small resolution at $q_j$ or its ordinary flop. In the first case $\widetilde A\cdot R_j$ is the strictly positive degree of $A$ on the new exceptional $\mathbf P^1$; in the second case it is its negative. Thus

$$
\widetilde A\cdot R_j\ne0.
\tag{15}
$$

Equations (3) and (14) contradict (15). Hence no node is resolved, and $\phi_0$ is an isomorphism everywhere. Properness then removes the nonisomorphism locus of (9) after shrinking the base. We have proved the stronger statement

$$
\boxed{
\text{Every finite parameter base change of (7) is }\mathbf Q\text{-factorial near its central fibre.}
}
\tag{16}
$$

Only the strict-transform intersection calculation was needed. There is no unproved assertion that $X$ already maps to $W_0$, or that arbitrary choices of local small resolutions are simultaneously projective.

## A terminal neighbour produces a full smoothing

The qualification concerning finite base changes in (16) is substantive. Total-space $\mathbf Q$-factoriality by itself is not being used to assert that every complex fibre is $\mathbf Q$-factorial.

First, (16) implies that the geometric generic fibre of (7) is $\mathbf Q$-factorial. A Weil divisor on that fibre is defined after a finite extension of the parameter function field. Normalize the base in that extension and take the horizontal closure of the divisor. Equation (16) makes a multiple of that closure Cartier near the central fibre, hence on the generic fibre. This proves the assertion for every geometric generic Weil divisor.

One may now take a sufficiently general complex fibre which is $\mathbf Q$-factorial and terminal. Equivalently, one can use the generic-factorialization construction in [Gross, *Primitive Calabi–Yau Threefolds*, the proof of Lemma 1.6, pp. 12–13](https://arxiv.org/pdf/alg-geom/9512002#page=12), and then apply the no-modification argument above. The construction of its small total-space morphism uses the cDV local description and applies equally at the additional disjoint nodes. It gives $\mathbf Q$-factorial terminal general fibres after a finite parameter change. The usual very-general-fibre formulation follows by spreading divisor classes in the relative Hilbert schemes; there are only countably many components, and geometric generic factoriality excludes a dominating family of non-Cartier divisor classes.

Let $Q$ be such a nearby fibre. The [Namikawa–Steenbrink smoothing theorem, Theorem 1.3](https://archive.mpim-bonn.mpg.de/id/eprint/3743/1/preprint_1995_81.pdf#page=8), smooths the projective $\mathbf Q$-factorial Calabi–Yau threefold $Q$ with isolated rational hypersurface singularities.

Take a semiuniversal family of $Z$ over the smooth germ $\mathscr B=\operatorname{Def}(Z)$ from (5), shrinking so it remains versal at nearby fibres. The actual deformation of $Q$ to a smooth fibre is then induced locally from this family. Thus its smooth-fibre locus is nonempty. The image of the relative singular locus is a proper closed analytic subset of $\mathscr B$, by properness of the family.

The good free sections in (6) form a nonempty open set, and their tangent preimage is nonempty open by (5). Choose a tangent vector in this set outside the tangent cone of that proper singular-fibre locus. In local smooth coordinates on $\mathscr B$, the corresponding sufficiently short line through the origin gives an actual smoothing of the original $Z$. Its first free section is still good. Extending an ample Cartier bundle gives projectivity, as in the free conic theorem.

This proves full smoothing, rather than only smoothing a central partial resolution. It does not assert that a versal deformation germ of $Q$ embeds in $\mathscr B$; only the classifying map supplied by versality is used.

## Hodge cost

The conic contribution to the virtual Euler difference is $4N-4$. Each outside node with its small exceptional curve contributes another two. Thus, for any actual smooth fibre $T$,

$$
\delta+G=2N-2+M,
\qquad
\delta=h^{1,1}(X)-h^{1,1}(T),\quad
G=h^{2,1}(T)-h^{2,1}(X).
\tag{17}
$$

Cartier Picard extension gives $\delta\le\rho$. Open versality at $T$, applied to (5), gives $G\le2N-2+M-\rho$. These inequalities and (17) force equality in both, proving the equalities in (4).

Every contracted curve class belongs to $V_E$ by (3). Hence

$$
\rho=\dim V_E\le N+1.
\tag{18}
$$

Substituting (18) into (4) gives the claimed bound $\Delta S\ge M-4$. In particular the extra nodes in this numerical span cannot create an unbounded loss. The estimate concerns actual smoothings, whose existence was proved above; it is not a conditional Euler calculation standing in for a deformation construction.

For an arbitrary collection of outside classes, the relative divisor-annihilator construction provides a separate route to (3): after directed flops of disjoint ordinary curves, a divisor vanishing on $V_E$ can retain the classes outside $V_E$ on a projective intermediate target and contract precisely the span-contained ones with $E$. The detailed projective face construction is recorded separately. The present theorem applies once its resulting contraction satisfies (1)–(3).
