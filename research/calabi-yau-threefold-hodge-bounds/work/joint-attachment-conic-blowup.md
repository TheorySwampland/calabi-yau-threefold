# Joint attachment and the conic blowup

Date: 2026-10-25. Status: new geometric criterion, pending separate mathematical review. A projective joint contraction of a smooth rational conic surface and ordinary transverse attachments automatically becomes the reduced-centre conic blowup after the attachments are flopped. A separate simultaneous small face for the attachment curves is unnecessary. Four attachments to a degree-eight scroll give an actual controlled removal. For a degree-seven divisor already admitting a primitive contraction, two attachments suffice by the degree-five discriminant theorem.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a carried full-ring morphism $f:X\to Y$ whose fibres have dimension at most one. Suppose a rational relative nef divisor exposes a projective contraction

$$
X\xrightarrow{q}Z\longrightarrow Y
\tag{1}
$$

with the following properties.

* The entire exceptional locus of $q$ is $E\cup C_1\cup\cdots\cup C_m$.
* The surface $E$ is smooth and rational, with a conic ruling $p:E\to\mathbf P^1$ having $N_0$ simple line-pair fibres. The curves of $E$ contracted by $q$ are precisely the vertical curves of this ruling.
* Each $C_i$ is a smooth rational $(-1,-1)$-curve outside $E$, the $C_i$ are pairwise disjoint, and each meets $E$ transversely at one point $x_i$.
* The points $x_i$ lie on distinct smooth ruling fibres.

There is a finite sequence of projective ordinary flops over $Z$ after which the induced morphism

$$
g:X^+\longrightarrow Z
\tag{2}
$$

has entire exceptional locus

$$
E^+=\operatorname{Bl}_{x_1,\ldots,x_m}E.
\tag{3}
$$

The curve $C=g(E^+)$ is smooth and isomorphic to $\mathbf P^1$, the target has canonical hypersurface singularities, and

$$
\boxed{g\simeq\operatorname{Bl}_{C}Z.}
\tag{4}
$$

The induced conic bundle has exactly

$$
N=N_0+m,\qquad (E^+)^3=K_{E^+}^2=8-N
\tag{5}
$$

simple reducible fibres. Consequently $N\ge4$ places this actual projective contraction in the scope of [free conic smoothing](free-conic-smoothing.md) and [free conic null-prime decrease](free-conic-null-prime-decrease.md). It admits an actual projective smoothing with

$$
\Delta h^{1,1}=-\rho,\qquad
\Delta h^{2,1}=2N-2-\rho,\qquad
\Delta S\ge-4,
\quad \rho=\rho(X^+/Z),
\tag{6}
$$

and the sufficiently general carried smooth fibre has at least one fewer null prime. The established high-minimum transport hypotheses preserve the carried Hilbert polynomial and the actual minimum greater than $48$.

Thus $N_0=0,m\ge4$ applies to a degree-eight scroll, and $N_0=1,m\ge3$ applies to a smooth degree-seven conic surface. No independence or dependence assumption on the attachment classes is required in this degree-at-most-four range.

If the original degree-seven divisor admits a primitive type-III contraction, the threshold improves to $m=2$. Its actual degree-five target is automatically nonresonant, has relative rank two or three, and loses at most two in the Hodge sum. The proof is given below.

## The joint face is the actual global hypothesis

Condition (1) asks for an exposed face whose geometric exceptional support is precisely the stated surface and curves. If $F$ is the ruling class, a concrete formulation is a rational $f$-nef class $B$ with

$$
BF=BC_1=\cdots=BC_m=0,
\tag{7}
$$

and with no other zero curves outside the vertical curves of $E$ and the $C_i$. Relative semiampleness then gives $q$. The [relative Fano-type argument](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target) applies to this crepant projective birational setting.

The assertion does not infer (7) from pairwise commuting walls. The explicit cone in [the attachment obstruction](independent-nodal-attachment-obstruction.md#pairwise-faces-need-not-form-a-common-face) explains that distinction. Nor does (7) require that the curves $C_i$ alone form a simultaneous small face. The successive flop construction below works without that additional assumption.

## Successive attachment flops

Run a $(-E)$-directed relative minimal-model program over $Z$. The relative Fano-type and finite-chamber statements give existence within projective models. Initially

$$
(-E)F=2,\qquad (-E)C_i=-1.
\tag{8}
$$

Every old simple conic component has $(-E)$-degree one. All $q$-contracted curves are either these vertical curves or the specified external curves. Hence a negative extremal ray contracts a nonempty subset of the $C_i$, and is small. Its components are disjoint ordinary curves, so its flop is an ordinary flop at each of those curves.

The ordinary flop of an external $(-1,-1)$-curve meeting a smooth divisor transversely once replaces that divisor by its blowup at the attachment point. This follows directly from the common resolution: blowing up the threefold curve meets the strict transform of the divisor in the exceptional curve of the surface point blowup; the other contraction leaves that surface point blowup as the transformed divisor. The new flopped curve lies inside the transformed surface, and the old smooth ruling fibre becomes a reduced line pair.

For the attachment $C_i$, its two new components have classes

$$
A_i=-[C_i],\qquad B_i=F+[C_i],
\qquad A_i+B_i=F.
\tag{9}
$$

Both components have intersection $-1$ with the transformed divisor, by adjunction on the blown-up surface. Thus $-E$ has positive degree one on them. The remaining external curves are disjoint from the performed flops and retain degree $-1$ for $-E$.

At every stage the only negative curves for the directed program are therefore remaining external attachments. If any remain, at least one negative extremal ray exists, since every contracted curve class is generated by the vertical components and the remaining attachments. Each step removes at least one attachment from the external list. After at most $m$ such steps, all have been flopped and the entire exceptional locus is the smooth surface (3). Its conic fibres are reduced, and $-E^+$ has positive degree on every fibre component. Relative ampleness follows, for example from the relative cone criterion on this finite polyhedral cone.

The disjointness and distinct-fibre assumptions are used here: they prevent later flops from changing an already created conic pair or introducing a more complicated fibre. No statement for tangential, intersecting, or repeated-fibre attachments is being made.

## A reduced-centre blowup criterion

The following argument applies more generally to a projective crepant morphism $g:W\to Z$ from a smooth Calabi–Yau threefold when its entire exceptional locus is one smooth conic surface $S$, its ruling fibres are reduced, and $-S$ is $g$-ample. It does not assume relative Picard number one.

For every $a\ge1$, relative Kawamata–Viehweg vanishing gives

$$
R^1g_*\mathcal O_W(-aS)=0.
\tag{10}
$$

Push forward $0\to\mathcal O_W(-S)\to\mathcal O_W\to\mathcal O_S\to0$. Since $g_*\mathcal O_W=\mathcal O_Z$, (10) gives a surjection $\mathcal O_Z\twoheadrightarrow g_*\mathcal O_S$. The Stein curve of the map from the normal surface $S$ is normal. The surjection embeds this Stein curve as the reduced image $C\subset Z$. It follows that $C$ is smooth, rather than merely having a smooth normalization. The ruling identifies it with $\mathbf P^1$, and

$$
g_*\mathcal O_W(-S)=I_C.
\tag{11}
$$

Put $L=\mathcal O_W(-S)$. Adjunction identifies $\mathcal O_S(S)=\omega_S$, so $L|_S$ is the relative anticanonical conic line bundle up to a line bundle from $C$. Its restriction has degree two on a smooth fibre and degree one on each component of a line pair. The direct image $p_*(L|_S)$ is locally free of rank three and its evaluation generates $L|_S$; this is the complete plane-conic system on each fibre.

The exact sequence $0\to L^2\to L\to L|_S\to0$ and (10) make

$$
I_C\longrightarrow p_*(L|_S)
\tag{12}
$$

surjective. Therefore the evaluation $g^*I_C\to L$ is surjective along $S$ by Nakayama's lemma, and it is an isomorphism away from $S$. In particular

$$
I_C\mathcal O_W=\mathcal O_W(-S).
\tag{13}
$$

For a closed point $c\in C$, the maximal ideal of $c$ is generated by $I_C$ and a lift of a local parameter of the now smooth $C$. Equation (13) shows that the scheme fibre $g^{-1}(c)$ is exactly the reduced conic fibre of $S\to C$.

Choose local generators of $I_C$ and use (13) to define $j:W\to\mathbf P_Z^r$. By (12), its restriction to every exceptional fibre is the complete conic embedding, possibly followed by a linear embedding into a larger projective space. Every other fibre is one reduced point. Thus $j$ is fibrewise a closed immersion. It is proper and quasi-finite, hence finite. The cokernel of $\mathcal O_{\mathbf P_Z^r}\to j_*\mathcal O_W$ vanishes after restriction to every base fibre; finite pushforward commutes with that restriction, and Nakayama's lemma makes the cokernel zero. Hence $j$ is a closed immersion.

The reduced integral image of $j$ is the closure of the graph over $Z\setminus C$. The Rees construction of $\operatorname{Bl}_C Z$, using the same generators of $I_C$, is precisely that graph closure. This proves $W\simeq\operatorname{Bl}_C Z$, including its scheme structure. It proves more than saying that $W$ is the normalization of that blowup.

## The hypersurface and the local model

The target $Z$ is Gorenstein canonical and $g$ is crepant. Every divisor over $Z$ with discrepancy zero already occurs on the smooth source: a divisor exceptional over a smooth threefold has positive discrepancy. The only exceptional prime here is $S$, whose centre is the curve $C$. Thus every exceptional valuation centred at a closed point of $Z$ has positive discrepancy.

By Reid's criterion, $Z$ is compound Du Val everywhere and hence locally a hypersurface. The exact criterion and its application to arbitrary partial contractions are recorded in [the cDV ample-model note](minimum-selector-cdv-ample-model.md#reids-criterion-applies-at-the-special-point-itself), with a primary reference to [Prokhorov, Theorem 2.2](https://arxiv.org/pdf/math/0312012#page=3). No minimum-volume assumption is used in this discrepancy argument.

The blowup identification also recovers the required local equation. Near a simple reducible conic fibre, straighten the smooth centre as the parameter axis of an ambient smooth fourfold. The transverse quadratic term has rank two. The parameterized analytic Morse lemma gives the equation $xy-z^2h(z,t)=0$. Since the conic discriminant has a simple zero, $h(0,t)$ has a simple zero; replace $t$ by $h(z,t)$. The equation becomes

$$
xy-tz^2=0.
\tag{14}
$$

Away from the marked fibres the corresponding equation is the product transverse $A_1$ model. Thus the target and blowup satisfy the precise local hypotheses of the free conic theorem. These conclusions follow from the joint contraction and the ordinary attachment geometry, rather than being extra local-model assumptions.

## Two attachments suffice for a primitive degree-seven divisor

Assume $N_0=1$, $m=2$, and that the original surface $E$ admits a primitive type-III contraction. Write the old reducible fibre as $A_0+B_0=F$. Primitivity and the intersections $EA_0=EB_0=-1$, $EF=-2$ give the numerical equality on the ambient threefold

$$
[A_0]=[B_0]=F/2.
\tag{15}
$$

The joint contraction has vertical curve span $\langle F,[C_1],[C_2]\rangle$, so its relative rank is at most three. It is at least two: a positive multiple relation between $F$ and an effective $C_i$ would contradict their opposite intersections with $E$, whereas a negative multiple relation contradicts an ample class. The attachment flops preserve this relative rank.

For the final degree-five conic, write its three pairs as $A_i=F/2+v_i$, $B_i=F/2-v_i$. Equation (15) and (9) give

$$
v_0=0,\qquad
v_i=-[C_i]-F/2\ne0\quad(i=1,2).
\tag{16}
$$

If $\rho=2$, the three coefficient directions are $(0,a,b)$ with $a,b\ne0$. They cannot be a signed triple $(\pm1,\pm1,\pm1)$ up to a common scalar. If $\rho=3$, the vectors $v_1,v_2$ are independent, and the unique relation among $v_0,v_1,v_2$ is $(1,0,0)$. Every signed sum of its coordinates is nonzero. These are exactly the two nonresonance tests in [the degree-five discriminant theorem](degree-five-conic-discriminant-smoothing.md#result).

Thus the actual target has a full projective smoothing. Together with [degree-five null-prime decrease](degree-five-conic-null-prime-decrease.md), its change is

$$
e_T\le e-1,\qquad
(\Delta h^{1,1},\Delta h^{2,1},\Delta S)
=
\begin{cases}
(-2,2,0),&\rho=2,\\
(-3,1,-2),&\rho=3.
\end{cases}
\tag{17}
$$

This refinement uses the original primitive numerical relation (15). Without that hypothesis, the general smooth degree-seven criterion remains three attachments via the free conic theorem. As throughout the note, the stated joint contraction and transverse incidence assumptions are required.

## Consequence and limit

Under the carried minimum-selector assumptions, a joint face of the stated kind with $N_0+m\ge4$ is an actual removal of one null prime, at Hodge-sum cost at most four. Starting with at most five null primes, these removals remain within the existing total cost twenty budget.

The primitive degree-seven refinement gives a removal already with two attachments, at cost at most two, within that same budget.

The unresolved general implication is now the existence of the appropriate joint projective face, or an alternative eligible contraction when that face is absent. The theorem does not control an exposed face with additional exceptional divisors, extra external curves of a different local type, singular or nonnormal surfaces, or attachments on an existing degenerate fibre. The local blowup identification is closed in the stated smooth transverse scope; those broader existence and incidence questions remain open.

The subsequent [one-prime movable-face theorem](one-prime-movable-face-production.md) removes the initial joint-face hypothesis in a specific global scope. With only one exceptional prime, a smooth transverse $(-E)$ program absorbs attachments until $-E$ is nef; then all outside curves are disjoint from the surface. If those outside fibres are ordinary, another relative divisor exposes exactly the conic fibre span. The mixed conic-and-node theorem then gives an actual removal when at least four simple conic fibres have accumulated.
