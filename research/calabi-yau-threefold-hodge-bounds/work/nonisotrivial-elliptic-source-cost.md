# A source cost for a varying elliptic singularity

Date: 2026-10-25. Status: new source-side restriction, pending separate mathematical review. A nonisotrivial simple elliptic singular curve on an actual coordinate target must be supplied either by a positive base curve whose transverse parameter ideal has length at least four, or by a nonrational transverse singularity of the normalized graph over a closed source point. There are at most two positive curve centres of the first kind in the accepted residual budget. This is a localization and cost theorem, not a Cartier-index bound or a construction of a Calabi–Yau source for the preceding obstruction target.

## Setting

Use the actual-relation hypotheses of [null-curve nonplane charge](null-curve-nonplane-charge-bound.md). The smooth strict Calabi–Yau source has a free birational minimum selector $H=f^*A_Z$ with crepant cDV ample model $Z$. The six coordinate sections have no fixed divisor, and the coordinate image $T\subset Q^4$ is a normal threefold. Positive-degree base curves are generically lci; the canonical full-evaluation excess is zero. Let

$$
\pi:W\longrightarrow Z,\qquad g:W\longrightarrow T
\tag{1}
$$

be the normalized coordinate graph. Thus $W$ is normal, $\pi$ is birational, $g$ is generically finite, and $W\to Z\times T$ is finite onto the closed graph. In particular, on every fibre of $\pi$, the coordinate map $g$ is finite onto its image.

For an integral base curve $C\subset Z$, put

$$
R_C=\mathcal O_{Z,\eta_C},\qquad
m_C=\ell(R_C/I_ZR_C),\qquad a_C=A_ZC.
\tag{2}
$$

Such a curve is generically in the smooth locus of $Z$, by the no-fixed-divisor argument in the cited source note. Hence $R_C$ is a regular local surface ring and $I_ZR_C$ is a parameter ideal. All these curve centres have positive $A_Z$-degree; null curves upstairs are represented by point centres on $Z$. The accepted base-cycle and residual identities give

$$
s=\sum_Cm_Ca_C\le11.
\tag{3}
$$

Let $\Gamma\subset\operatorname{Sing}T$ be an integral curve contained in a target plane, whose generic transverse surface singularity is simple elliptic. After shrinking $\Gamma$, a resolution of the target has an exceptional surface

$$
E\longrightarrow\Gamma
\tag{4}
$$

with smooth genus-one fibres. Assume that its $j$-invariant is nonconstant. No section of this genus-one family is assumed.

## Result

At least one of the following occurs.

* A prime divisor of the normalized graph has source centre a positive base curve $C$, has coordinate image $\Gamma$, and dominates $E$ after taking a common resolution. Its transverse ideal satisfies
  $$
  I_ZR_C\subset\mathfrak m_{R_C}^2,\qquad m_C\ge4.
  \tag{5}
  $$
* There is a curve $B\subset W$ mapping to a closed point $p\in Z$ and finitely onto $\Gamma$, such that the normal local surface ring $\mathcal O_{W,\eta_B}$ does not have a rational singularity.

The point $p$ in the second alternative may lie on a positive base curve. It need not be an isolated component of the coordinate base.

The first alternative can use only the set of source curves satisfying (5). Their total reduced polarization degree obeys

$$
\boxed{\sum_{C:\,I_ZR_C\subset\mathfrak m_{R_C}^2}a_C
\le\left\lfloor\frac{s}{4}\right\rfloor\le2.}
\tag{6}
$$

In particular there are at most two such curve centres. This does not bound the number of exceptional divisors or target curves supplied by one centre.

Consequently, if every relevant point-fibre curve of $W$ has rational transverse singularity and every positive transverse base ideal contains a regular parameter, then no nonisotrivial simple elliptic target curve can occur. The regular-parameter condition includes every generically reduced base curve and every parameter ideal of length at most three.

## A divisor covering the elliptic exceptional surface

Resolve the target over a dense open subset of $\Gamma$, and normalize that resolution in the finite extension $\mathbf C(W)/\mathbf C(T)$. This normalization is finite over the target resolution. Therefore some prime divisor above $E$ dominates $E$. On a common resolution $Y$ of this normalization and $W$, let $G$ be its strict transform. Thus

$$
G\longrightarrow E
\tag{7}
$$

is dominant and generically finite. Its geometric generic fibre over $\Gamma$ contains a curve mapping finitely onto the elliptic fibre of $E$. Such a curve has positive genus.

Let $B$ be the centre of $G$ on $W$. Since $g(G)=\Gamma$, the centre has dimension one or two. A point centre on $W$ cannot map onto $\Gamma$.

Suppose first that $B$ is a curve and $\mathcal O_{W,\eta_B}$ is a rational surface singularity. Localizing the resolution $Y\to W$ at $\eta_B$, and then passing to an algebraic closure of its residue field, makes the relevant components exceptional curves of a rational surface singularity. They have geometric genus zero and cannot map nonconstantly to the elliptic fibre in (7). This is a contradiction.

For completeness, the genus assertion follows directly from rationality. On a resolution over the local affine surface, $H^1(\mathcal O_Y)=0$. For an exceptional integral curve $A$, the sequence for $\mathcal O_Y(-A)\subset\mathcal O_Y$ gives $H^1(\mathcal O_A)=0$, because the resolution has fibres of dimension at most one and hence $H^2(\mathcal O_Y(-A))=0$. In characteristic zero, the same vanishing holds after the relevant separable residue-field extension.

It follows that a curve centre $B$ for (7) must have nonrational transverse singularity.

## A later resolution cannot create the curve-centred alternative

Suppose such a curve $B\subset W$ dominates a curve $C\subset Z$. Then

$$
R_C\subset\mathcal O_{W,\eta_B}
\tag{8}
$$

is a birational local extension of normal two-dimensional rings, essentially of finite type. The first ring is regular, hence rational. Rationality persists under this kind of normal surface modification, by [Stacks Project, Lemma 54.8.4](https://stacks.math.columbia.edu/tag/0BG0). Thus the second ring is rational as well, contrary to the preceding paragraph. This argument does not need the lci or reduced hypothesis on the curve ideal.

Therefore a curve centre $B$ for (7) lies over a closed point of $Z$. The finite graph property in (1) then makes $B\to\Gamma$ finite. This is exactly the second alternative of the theorem.

It remains to consider a divisorial centre on $W$. Write it as $F$. Its image on $Z$ cannot be a divisor: because $\Gamma$ lies in a target plane, the three independent linear equations of that plane would vanish along the corresponding source prime. This contradicts the minimum-selector divisor-section exclusion $h^0(H-D)\le1$.
Nor can $\pi(F)$ be a point: the finite graph property preserves the dimension of $F$ on a point fibre, whereas its coordinate image is the curve $\Gamma$. Consequently $\pi(F)=C$ is a positive base curve. The divisor $F$ is a Rees divisor of its transverse parameter ideal. The generic coordinate fibre is a line, so in this case $\Gamma$ itself is a line.

## A regular parameter forces constant elliptic moduli

Suppose the transverse ideal contains an element of order one. After completion and a change of regular parameters, it has the form

$$
\widehat{I_ZR_C}=(x,y^m)
\quad\text{in}\quad K[[x,y]],\qquad K=\mathbf C(C),\qquad m=m_C.
\tag{9}
$$

Indeed, quotienting by its regular parameter leaves a discrete valuation ring, in which the second generator is a unit times $y^m$.

The normalized blow-up of (9) has one Rees component. Its valuation has weights $(m,1)$; its residue coordinate is $x/y^m$. The map given by the two generators to the coordinate projective line has degree one. The six original generators induce a linear identification of this projective line with their generic coordinate line. Since $F$ has the fixed global image $\Gamma$, it follows that

$$
\mathbf C(F)=\mathbf C(C)(t),
\qquad
F\dashrightarrow\Gamma\text{ is the projection to }t.
\tag{10}
$$

Thus $F$ is birational over $\Gamma$ to $\overline C\times\Gamma$, where $\overline C$ is the smooth projective model of $C$.

If $F$ dominates $E$ as in (7), general elliptic fibres $E_t$ receive nonconstant maps from this same fixed curve $\overline C$. Choosing a point of $\overline C$ makes every such map induce a surjection

$$
\operatorname{Jac}(\overline C)\longrightarrow E_t.
\tag{11}
$$

A fixed complex abelian variety has only countably many elliptic quotients up to isomorphism: the rational homology subspace of its kernel determines a quotient up to isogeny, there are only countably many such rational subspaces, and each complex elliptic isogeny class is countable. Hence the set of possible $j(E_t)$ is countable. A nonconstant algebraic map from an integral complex curve to the $j$-line has uncountable image. Therefore $j(E_t)$ must be constant, a contradiction.

The same argument applies whenever the relevant Rees component has coordinate degree one over its generic ruling fibre; (9) is a simple sufficient condition covering every curvilinear transverse parameter ideal, regardless of its length.

We conclude that any source curve supplying the first alternative must have no order-one element in its ideal. For a parameter ideal generated by two elements in $\mathfrak m^2$, the colength is at least four. One elementary proof is that colength three would force the ideal to equal $\mathfrak m^2$, because $\ell(R/\mathfrak m^2)=3$; but $\mathfrak m^2$ needs three minimal generators in a regular local surface ring. This proves (5). Summing against the positive integers $a_C$ in (3) proves (6).

## Relation to finite-cover descent

A finite surjective morphism from a variety with rational singularities to a normal variety forces rational singularities downstairs: the normalized trace splits $\mathcal O_T\to g_*\mathcal O_W$, and the splitting criterion applies. See [Kovács, *A characterization of rational singularities*, Theorem 1 and its following trace remark](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf).

This excludes a finite map from a smooth source onto a simple elliptic transverse germ. It does not exclude the actual rational coordinate map. The normalized graph may have a curve fibre over the target, and it may itself have nonrational transverse singularities on curves over closed source points. The theorem above separates these two possibilities and assigns the first a positive base-cycle cost. Rationality of the smooth source alone does not establish rationality of every normalized graph.

## A point ideal realizes the remaining graph phenomenon

The point alternative cannot be discarded merely because the source is smooth. The following construction is a general local mechanism; it supplies no Calabi–Yau selector or rank-six quadric relation.

Take homogeneous plane cubics $f,g$ whose pencil has nine distinct transverse base points and nonconstant $j$-invariant. In the regular local ring of the origin of $\mathbf A^3$, set

$$
I=(f,g)+\mathfrak m^4.
\tag{12}
$$

Blow up the origin. Its exceptional divisor is $\mathbf P^2$, and the weak transform of $I$ has the local form $(\bar f,\bar g,t)$, with $t$ a local equation of that divisor. Its base is exactly the nine reduced points. Blow up these nine points to obtain a smooth $Y$. Let $E$ be the strict transform of the original plane and let $F_1,\ldots,F_9$ be the new exceptional planes. Direct division by the exceptional equations gives

$$
I\mathcal O_Y=\mathcal O_Y(-3E-4\textstyle\sum_iF_i),
\qquad L:=\mathcal O_Y(-3E-4\textstyle\sum_iF_i).
\tag{13}
$$

Writing $h$ for the plane class and $e_i$ for the nine exceptional curves on $E=\operatorname{Bl}_9\mathbf P^2$, one has

$$
L|_E=3h-\sum_i e_i,
\qquad L|_{F_i}=\mathcal O_{\mathbf P^2}(1).
\tag{14}
$$

The first restriction is the cubic elliptic pencil. The second contracts no curve. The map from $Y$ to the normalized blow-up $W_I$ therefore contracts precisely the elliptic-pencil fibres on $E$ and acquires a curve of nonrational transverse singularities over the original source point. On a general fibre $C$, the exceptional normal degree is

$$
E|_E=-h-\sum_i e_i,
\qquad E C=-3-9=-12.
\tag{15}
$$

Thus a generic transverse resolution has a single smooth elliptic exceptional curve of self-intersection $-12$. It is a simple elliptic singularity, and its elliptic moduli vary with the cubic pencil. The canonical calculation is also explicit:

$$
K_Y=2E+4\sum_iF_i,
\qquad K_Y+E=-L.
\tag{16}
$$

The right side descends from the normalized blow-up, giving discrepancy $-1$ and a Gorenstein transverse singularity.

Three generators already suffice. Choose a homogeneous quartic $q$ nonzero at all nine pencil base points, and put $J=(f,g,q)$. This is a parameter ideal: its three homogeneous generators have no common projective zero. On $E$, the divided transforms of $f,g$ generate the elliptic pencil. On every $F_i$, the divided transforms of $f,g,q$ are three independent linear coordinates; the nonzero value of $q$ provides the radial coordinate. Therefore $J\mathcal O_Y=I\mathcal O_Y$. Their pullbacks agree on every further model, so the valuative criterion gives the same integral closures of all powers, and hence the same normalized blow-up. Thus a bound of six on the number of local generators alone does not remove this phenomenon.

The construction has nine plane Rees divisors and imposes no quadric relation on its coordinate system. Actual target incidence, finite covering degree, and the Calabi–Yau minimum-selector identities remain additional conditions. The example establishes only that a smooth source point can support exactly the nonrational graph phenomenon in the theorem.

## Effect on the cubic obstruction

For the [explicit two-plane target](cubic-noncartier-kernel-obstruction.md), the exceptional elliptic family is

$$
Y^2+Y=X^3+tX^2,
\qquad
j(t)=\frac{4096t^6}{-16t^3-27},
\tag{17}
$$

so its moduli vary. Its singular line lies in both marked planes. Any actual source realization satisfying the stated selector hypotheses must therefore use one of the two alternatives proved here. A generic reduced base curve, or even a transverse ideal $(x,y^m)$ of arbitrarily large length, cannot alone supply the required exceptional elliptic family.

This does not force the non-Cartier kernel to become torsion. Ideals contained in $\mathfrak m^2$ still cost only a bounded part of $s$, and the theorem does not bound the nonrational graph singularity over a point. Isotrivial simple elliptic centres are also outside the varying-moduli argument. Those are the remaining geometric possibilities, rather than an inference of Cartier descent from the finite plane matrix.

The [point-Jacobian continuation](point-elliptic-jacobian-branch-bound.md) gives an exact additional cost when every target singular component has linear span at most $\mathbf P^3$, as for the recorded target. An effective source Jacobian $R_X\in|H|$ satisfies $v_F(R_X)=q_F+r_FA_T(E)-A_X(F)$; above a discrepancy-zero elliptic valuation this forces $q_F\ge A_X(F)$. The ordinary homogeneous-pencil mechanism has $a^2$ plane Rees branches, and the two planes through its image line give $a^2\le2e\le16$. These are restrictions, not an exclusion or a global Calabi–Yau construction.

The independent [canonical moving-volume theorem](canonical-moving-volume-bound.md) now bounds the entire actual high-Chern minimum-selector branch considered here, and extends to $c_2(X)H\ge2H^3-8$. The local alternatives above remain structural possibilities but are no longer obstacles to that branch's Hodge bound.
