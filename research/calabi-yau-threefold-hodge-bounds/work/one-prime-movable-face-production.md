# Movable face production with one exceptional prime

Date: 2026-10-25. Status: new relative movable-cone calculation and conditional global face-production theorem, pending separate mathematical review. With one exceptional prime, a directed program can produce the joint conic contraction without assuming its face in advance. The theorem retains explicit smooth-transverse wall and ordinary outside-fibre hypotheses; the earlier orthogonality result does not establish those hypotheses.

## Result

Let $f:X\to Y$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold, with fibres of dimension at most one. Suppose $E$ is its only exceptional prime. Assume $E$ is a smooth rational conic surface, its vertical curves are exactly the curves of $E$ contracted by $f$, and it has $N_0$ simple line-pair fibres. The degree-eight scroll has $N_0=0$; the smooth primitive degree-seven case has $N_0=1$.

There is a finite projective $(-E)$-directed flop program over $Y$ ending at

$$
f_*:X_*\longrightarrow Y,
\qquad -E_*\text{ nef over }Y.
\tag{1}
$$

Impose the following geometric condition on such a program: at every negative step, its contracted curves are ordinary $(-1,-1)$-curves outside the current surface, meeting it transversely once each on distinct smooth ruling fibres. Then $E_*$ is still a smooth rational conic surface, with

$$
N=N_0+k,\qquad E_*^3=8-N,
\tag{2}
$$

where $k$ is the total number of ordinary curves flopped in the program. Every remaining $f_*$-contracted curve outside $E_*$ is disjoint from $E_*$.

Suppose, in addition, that the fibres of $f_*$ outside $E_*$ are ordinary small-resolution fibres: they are pairwise disjoint $(-1,-1)$-curves over distinct nodes. Then further projective flops, all disjoint from $E_*$, produce a factor

$$
X'\xrightarrow{g}Z\longrightarrow Y
\tag{3}
$$

whose exceptional locus is the unchanged conic surface $E_*$ together with some disjoint ordinary curves $R_j$, and such that

$$
N_1(X'/Z)_{\mathbf Q}=V_{E_*},
\qquad [R_j]\in V_{E_*},
\qquad \rho(X'/Z)=\dim V_{E_*}\le N+1.
\tag{4}
$$

Here $V_{E_*}$ denotes the ambient numerical span of the conic fibre components. Near the image of $E_*$, the map $g$ is the blowup of the reduced smooth rational centre in a canonical hypersurface target.

If $N\ge4$, [the conic-and-node span theorem](conic-node-span-removal.md) gives an actual full projective smoothing of $Z$, with

$$
\Delta S=2N-2+M-2\rho\ge M-4\ge-4,
\tag{5}
$$

where $M$ is the number of retained nodes. The [mixed specialization theorem](conic-node-null-prime-decrease.md) gives null-prime decrease in the carried minimum setting. Consequently failure of every eligible removal forces $N\le3$ in this stated one-prime scope. The [residual pattern theorem](one-prime-conic-residual-pattern-bound.md) then bounds the active conic vertical rank by four and the fixed-target surface patterns by twenty-seven; it does not bound the full outside nodal rank.

This supplies a projective face by a global relative program. It does not replace the geometric wall assumptions by a purely numerical cone condition.

## The movable cone only sees generic divisorial fibres

We first record a general fact that also applies when $f$ has several exceptional primes $E_1,\ldots,E_e$. For each prime, choose the numerical class $\gamma_i$ of a generic geometric fibre component, or the sum of its monodromy orbit. Multiplying a class by a positive integer makes no difference to the inequalities below. Then

$$
\boxed{
\overline{\operatorname{Mov}}(X/Y)
=\{D\in N^1(X/Y)_{\mathbf R}:D\gamma_i\ge0\ (1\le i\le e)\}.
}
\tag{6}
$$

If a relative linear system has negative degree on one generic fibre component, every relative section vanishes on that component. As it moves through its exceptional prime, that prime is fixed. Thus every relative movable divisor satisfies the displayed inequalities.

Conversely, let a rational Cartier class $D$ have strictly positive degree on all these generic components. At the generic point of each singular image curve, the transverse morphism is the minimal resolution of a rational double point. Positivity on its exceptional curves makes $D$ relatively ample there. Relative ampleness is open on the base, so a sufficiently divisible multiple is generated near the generic point of every exceptional prime. Away from the exceptional locus, the evaluation map is already an isomorphism. Its failure to generate therefore has codimension at least two. Such $D$ is relatively movable.

For a rational class satisfying weak inequalities, add $\epsilon B$ with $B$ relatively ample and let positive rational $\epsilon$ tend to zero. This proves (6) for the closed movable cone. In particular the argument does not require a boundary class itself to be generated on the starting model.

The $e$ generic orbit classes are independent. On a transverse ADE surface, the orbit sums have negative-definite intersection matrix, obtained by restricting the negative-definite ADE form to their independent orbit-sum vectors. Pairing them against the corresponding exceptional divisors is therefore nondegenerate. Distinct image curves give separate blocks. Hence the cone (6) has lineality space

$$
\{D:D\gamma_1=\cdots=D\gamma_e=0\}
\tag{7}
$$

of codimension $e$. This is a description of the support of the entire relative flop fan, not of a particular nef chamber.

The [relative Fano-type construction and BCHM finite generation](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target) make every rational class in (6) nef on a projective small modification over $Y$. Its directed program has only flops. Thus (6) is an actual global projectivity statement; it supplies more than the local restricted-root fan or an arbitrary rational cone.

## The negative surface program

In the one-prime setting, let $F$ be a smooth ruling fibre. By adjunction,

$$
EF=-2,
\qquad
\overline{\operatorname{Mov}}(X/Y)=\{D:DF\ge0\}.
\tag{8}
$$

The class $-E$ is in the interior of this halfspace. The preceding relative finite-generation statement therefore gives the finite program (1). It cannot contract the divisor $E$, because its generic ruling has positive $(-E)$-degree. There is no other exceptional prime, so every step is small.

Under the stated transverse ordinary-wall hypothesis, each step blows up the surface at the corresponding attachment points. If an attachment has class $C$, the new conic pair has classes

$$
A=-C,\qquad B=F+C,
\qquad (-E^+)A=(-E^+)B=1.
\tag{9}
$$

The old simple conic components also have $(-E)$-degree one, and the generic fibre has degree two. Thus the directed program never subsequently contracts one of these internal components. Its next negative step, if any, is another external attachment on a still smooth fibre. Formula (2) follows.

At the nef endpoint, let $C$ be an irreducible contracted curve not contained in $E_*$. Since $E_*$ is effective Cartier,

$$
E_*C\ge0,
\qquad
(-E_*)C\ge0.
\tag{10}
$$

Both degrees are zero. Restricting the defining section of $E_*$ to the integral curve $C$ gives an effective divisor of degree zero, hence no intersection points. Therefore $C\cap E_*=\varnothing$.

This disjointness is a consequence of the nef endpoint, rather than a hypothesis on the original attachments. Fibre connectedness also implies that these outside curves map away from the curve $f_*(E_*)$: a fibre containing a conic fibre in $E_*$ and an outside component would otherwise be disconnected.

## Produce the face with precisely the required curve span

Retain the ordinary outside-fibre hypothesis at the endpoint. Let $\beta_1,\ldots,\beta_s$ be the numerical classes of its outside ordinary curves, and put

$$
V=V_{E_*}\subset N_1(X_*/Y)_{\mathbf Q}.
\tag{11}
$$

Choose a rational class $D\in V^\perp$ such that

$$
D\beta_j\ne0\quad\text{whenever }\beta_j\notin V.
\tag{12}
$$

This is possible by avoiding finitely many proper rational hyperplanes. If $V=N_1(X_*/Y)_{\mathbf Q}$, take $D=0$; then there are no classes to avoid. Since $F\in V$, the class lies on the boundary of the actual movable halfspace (8).

Run a $D$-directed program over $Y$. Every conic component has degree zero, so each negative extremal ray is supported on some of the outside ordinary curves. These curves are pairwise disjoint and disjoint from $E_*$. Their ordinary flops change their classes to their negatives and leave the conic surface, all its fibre classes, and all other outside curves unchanged. Each flopped curve becomes $D$-positive. After finitely many such flips of sign, $D$ is nef.

Relative base point freeness gives (3). Its zero curves are precisely the conic fibre components and the outside nodes whose original classes belong to $V$. Therefore the span of all contracted curves is exactly $V$, proving (4). This operation requires no separate projective face for the original outside curves and no numerical relation among the original attachments.

The target has one curve of singularities and the retained isolated nodes. The map near the curve has only the smooth conic surface as exceptional locus, with $-E_*$ relatively ample. The [reduced-centre blowup criterion](joint-attachment-conic-blowup.md#a-reduced-centre-blowup-criterion) applies on this neighbourhood. The [crepant discrepancy criterion](minimum-selector-cdv-ample-model.md#reids-criterion-applies-at-the-special-point-itself) makes the target compound Du Val everywhere. These verify the geometric hypotheses of the mixed conic smoothing theorem, rather than assuming them as an additional face property.

## Why the ordinary outside curves no longer obstruct the transition

An outside node with class outside $V$ has been removed from the selected face, by (12). Every retained node has class in $V$. This is the numerical condition used by [the span-removal theorem](conic-node-span-removal.md): after a free conic deformation, a projective small factorialization cannot resolve any retained node without a divisor class that is zero on $V$ but nonzero on that node. The resulting contradiction proves an actual full smoothing.

The [mixed free-lifting calculation](conic-isolated-node-free-lifting.md) includes all retained nodes in its deformation dimension and Hodge formula. Since a rational conic bundle with $N$ simple reducible fibres has vertical curve space of dimension at most $N+1$, equation (4) gives the cost in (5). There is no bound on $M$, and none is needed: retained nodes increase the Hodge-sum change.

Under the carried nonfibred high-minimum hypotheses, these flops and the actual smoothing retain the established polarization transport. With one original null prime the successful transition removes it. More generally this theorem can be used at a one-prime relative factor whose hypotheses and carried-data conditions have been verified; it does not construct that factor from an arbitrary configuration of several null primes.

## Exact remaining geometric condition

The construction closes face production when the negative program remains in the smooth transverse attachment category and the endpoint's outside fibres are ordinary. It does not prove that all remaining nonzero-intersection ordinary curves meet $E$ once, that their intersections are transverse, or that they avoid existing singular fibres. An ordinary flop meeting $E$ with higher multiplicity can change the surface's normality, so omitting this condition would change the argument.

Likewise, the [nonordinary-face orthogonality theorem](nonordinary-small-face-orthogonality.md) permits nonordinary outside fibres disjoint from $E$; it does not turn them into nodes. The multi-prime movable cone (6) also need not contain $-E_i$: that class can be negative on another prime's generic fibre. Extending the result across these incidence and multi-prime cases remains necessary for an unrestricted elimination theorem.

The [reduced-fibre transversality theorem](reduced-fibre-attachment-transversality.md) removes the higher-multiplicity and tangency possibilities when a smooth centre parameter lifts and the scheme fibre has only constant global functions. It still permits attachment to a singular fibre, including its node. For a primitive degree-seven node attachment, [the conditional neutral repair](degree-seven-node-attachment-neutral-repair.md) closes a two-step transition once the resulting common ray is actually contracted to two ordinary nodes. Neither result alone removes the full smooth-fibre or global exposure condition above.

For a normal divisor with generically connected fibres, the stronger [ordinary-flop conductor formula](ordinary-flop-centre-conductor-cost.md) assigns every external ordinary wall of degree $k=EC$ the exact Stein-algebra loss $(k^3-k)/6$, bounded by the normalization defect of its image centre. A smooth centre therefore forces $k=1$ without a reduced-fibre hypothesis. The total centre defect is not uniformly bounded here, and attachment to an old singular fibre remains a separate issue.
