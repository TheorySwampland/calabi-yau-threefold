# Rigidity of the reduced-zero parity tie

Date: 2026-10-28. Status: new same-cover pencil rigidity and fixed-frame exhaustion, with proofs below, pending separate mathematical review. This continues from `d178348`. It rules out several proposed ways to leave the actual reduced-zero tie; it does not rule out a genuinely new cubic subfield outside the existing frame.

## Result

Retain the strict smooth projective Calabi–Yau source $X$ and the third quadratic extension

$$
M=F(\sqrt f),\qquad F=\mathbf C(X),
$$

from [optimized-cover-selection.md](optimized-cover-selection.md). Assume that the parity pole divisor is big and that the half-branch operation in [parity-selector-descent.md](parity-selector-descent.md) has reached the reduced-zero case:

$$
\operatorname{div}(f)=Z-D,
\qquad D,Z\text{ reduced},\qquad
D\sim Z\sim H,
\tag{1}
$$

where $H$ is integral, big, movable, and section-atomic:

$$
h^0(X,H-C)\le1
\quad\text{for every nonzero effective divisor }C.
\tag{2}
$$

The actual minimum selector in the nonfibred residual class has (2). Set $V=\operatorname{vol}(H)$. The reduced branch divisor of the fixed extension is $B=D+Z$, and its specific half-branch line bundle is $\mathcal O_X(H)$.

**Theorem A.** Any other square-class representative $f'=g^2f$, with $g\in F^*$, whose pole divisor is reduced and belongs to $|H|$, has the form

$$
\boxed{f'=cf\quad\text{or}\quad f'=c/f,
\qquad c\in\mathbf C^*.}
\tag{3}
$$

Thus the fixed quadratic extension supplies exactly one unoriented reduced-pole pencil in this linear class. When $H$ is the minimum selector, it is the only such minimum pencil. This statement allows arbitrary square-class representatives, not merely the canonical ratios previously constructed.

If $\rho(X)=1$ and $H$ attains the minimum positive integral movable volume, the same conclusion holds for **every** reduced-pole representative of volume $V$. No assumption that $\operatorname{Pic}(X)$ is torsion free is necessary; the proof uses numerical primitivity, not an identification of Picard group with Picard number.

**Theorem B.** Vary all regular anti-invariant canonical forms on a smooth model of $M$. Their squared ratios to the pulled-back source form have either pole divisor $D$ or $Z$, or pole divisor $D+Z\sim2H$. In the last case the zero divisor is even and the integral half-branch operation returns the old class $H$:

$$
\boxed{\text{the resulting selector volumes are }V\text{ or }8V,
\text{ and the }8V\text{ case returns to }H.}
\tag{4}
$$

This exhausts the squared ratios to the source form of all smooth-model anti-invariant canonical forms, even when the finite normalization is noncanonical. Extra canonical forms therefore do not supply an unexamined minimum representative of this fixed quadratic extension.

The two disjoint $S_3$ closures also provide no additional cubic target through their existing group action. For their fixed rational field $A$, the interval of intermediate fields is exactly

$$
\boxed{[A,F]=\{A,K,K',F\},\qquad
\operatorname{Aut}(F/A)=1.}
\tag{5}
$$

Changing the reflection-pair stabilizer and transporting its conjugate Calabi–Yau field back recovers $K$ or $K'$. An arbitrary alternative identification only adds a birational automorphism of the source. In Picard rank one that automorphism is regular and preserves intrinsic branch and pole complexity.

These are genuine restrictions on representative and field production. They do not prove a bound for $V$, a bound for branch singularities, or the existence of a better relative parametrization $A$.

## Input and scope

[ENTRY.md](../ENTRY.md) was reread in full for this continuation. The preceding parity note proves the actual integral half-branch descent when the zero divisor has an even part and the half-branch class is movable. Here that even part is zero, so its class is exactly $H$.

Section atomicity is the explicit input (2), supplied for a minimum by [the source selector result](selector-extraction-bridge.md#atomicity-gives-the-geometric-condition). The movable spectrum uses the [cone convention](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md); the system of an arbitrary integral movable class need not itself be free. No accepted 2026 theorem is re-audited.

The field and representation input is the actual $S_3\times S_3$ frame established in [optimized-cover-selection.md](optimized-cover-selection.md#the-third-quadratic-cover). The third quadratic cover is not assumed to be a normal closure of another cubic rationally connected quotient.

## One unoriented pencil in a fixed square class

Let $D'=(f')_\infty$ be reduced and linearly equivalent to $H$. At every prime valuation of smooth $X$, a reduced pole has odd order. Since $f'$ and $f$ define the same square class, that prime must be a branch prime of $M/F$. Thus

$$
D'\le B=D+Z.
\tag{6}
$$

The divisor $D'$ is nonzero. It shares a prime with $D$ or $Z$. If it shares a nonzero divisor $C$ with $D$ and is not equal to $D$, the distinct members $D',D\in|H|$ provide two independent sections of $H-C$, contradicting (2). Hence it equals $D$. The same argument applies to $Z$. Therefore

$$
D'=D\quad\text{or}\quad D'=Z.
\tag{7}
$$

The odd part of the zero divisor is consequently the complementary branch divisor. For example, if $D'=D$, write

$$
(f')_0=Z+2E',\qquad E'\ge0.
$$

A zero and a pole divisor are linearly equivalent, so $D\sim Z+2E'$. Since $D\sim Z$, the effective divisor $2E'$ is linearly trivial and must vanish on projective $X$. Thus $(f')_0=Z$ and $\operatorname{div}(f')=\operatorname{div}(f)$. Their ratio is a nonzero constant. The other case gives $\operatorname{div}(f')=-\operatorname{div}(f)$. This proves (3).

The two ratios define the same pencil up to exchanging its basis vectors. The theorem is stronger than a statement about rational linear combinations: it allows every multiplication by a square in $F$, yet produces no new minimum pencil in $|H|$.

## Picard rank one with torsion retained

Assume $\rho(X)=1$ and that $H$ attains $\mu_{\mathrm{mov}}(X)=V$. Let $h_0$ generate the positive numerical Cartier lattice, the image of $\operatorname{Pic}(X)$ in $N^1(X)$. It is represented by a line bundle whose numerical class is a positive multiple of an ample class, so that line bundle is ample. Every positive integral numerical class is $mh_0$, with $m\ge1$. Consequently

$$
\mu_{\mathrm{mov}}(X)=h_0^3,
\qquad [H]=h_0.
\tag{8}
$$

Every prime divisor on smooth $X$ has numerical class $m_Ph_0$ with a positive integer $m_P$. Indeed it is Cartier, and its intersection with the square of an ample divisor is positive. An effective divisor of numerical class $h_0$ must therefore be one prime with coefficient one.

In particular $D$ and $Z$ in (1) are distinct reduced prime divisors. Any reduced pole divisor $D'$ of volume $V$ also has numerical class $h_0$. Equation (6) now makes $D'$ either $D$ or $Z$, regardless of which torsion twist might initially have represented its line bundle. An additional even zero part is impossible by numerical positivity, exactly as above. Thus (3) holds for every minimum-volume reduced-pole representative.

The argument does not assume $\operatorname{Pic}(X)=\mathbf Z[H]$. In higher Picard rank, Theorem A deliberately fixes the linear class; equality of volumes alone does not identify line bundles or numerical classes.

## All anti-invariant canonical forms give the same alternatives

Let $q:Z_M\to X$ be the finite normalization in $M$. Its trace algebra is

$$
q_*\mathcal O_{Z_M}
=\mathcal O_X\oplus\mathcal O_X(-H),
$$

with multiplication section $b\in H^0(X,2H)$ having divisor $D+Z$. The cover is a normal Gorenstein double cover. Canonical duality identifies the anti-invariant summand of $q_*\omega_{Z_M}$ with $\mathcal O_X(H)$; this is the same quadratic-cover calculation used in [the canonical-normalization note](cubic-residual-bound.md#the-cubic-branch-criterion).

A regular canonical form on a smooth resolution is regular at every prime of $Z_M$. Its anti-invariant part therefore gives an injective linear map into $H^0(X,H)$. Equality of these spaces is not asserted when $Z_M$ is noncanonical.

Let $s$ be the section corresponding to one nonzero regular anti-invariant form, and put $S=\operatorname{div}(s)\in|H|$. In a rational trivialization, its ratio to the pulled-back source form is $s/\sqrt b$. Its square $f_s\in F$ satisfies

$$
\operatorname{div}(f_s)=2S-D-Z.
\tag{9}
$$

Atomicity now exhausts the possibilities. If $S$ shares any prime with $D$, then $S=D$; if it shares one with $Z$, then $S=Z$. Otherwise it has no common prime with their union. Hence

| Section divisor | Pole divisor of $f_s$ | Zero divisor | Half-branch class |
| --- | --- | --- | --- |
| $S=D$ | $Z\sim H$ | $D$ | $H$ |
| $S=Z$ | $D\sim H$ | $Z$ | $H$ |
| $S\ne D,Z$ | $D+Z\sim2H$ | $2S$ | $(D+Z)-S\sim H$ |

The source volume in the third row is $\operatorname{vol}(2H)=8V$. Removing its even zero part returns $H$. The first two rows are precisely the two orientations of the same pencil from Theorem A.

At least the prescribed original anti-invariant form is available. The table does not assume that both endpoint sections, or every section of $H$, extend to the smooth model. Restricting to the actual extendable subspace can only remove entries; it cannot add a new outcome. This proves Theorem B without a canonical-singularity assumption on $Z_M$.

## Exhaustion of the existing cubic field frame

Use the notation

$$
G=G_1\times G_2\simeq S_3\times S_3,
\qquad H=H_1\times H_2\simeq C_2\times C_2,
\qquad F=P^H,
$$

for the common normal closure $P/A$ of the two cubic replacements. The original and replacement targets are

$$
K=P^{H_1\times G_2},\qquad
K'=P^{G_1\times H_2}.
\tag{10}
$$

The preceding optimized-selection theorem already proves that these are the only intermediate cubic targets containing $A$. Since $[F:A]=9$, any nontrivial proper intermediate field would have this degree. Thus the entire interval is the four-element diamond in (5).

There is also no hidden source automorphism over $A$. A transposition subgroup of $S_3$ is self-normalizing, so

$$
N_G(H)=N_{G_1}(H_1)\times N_{G_2}(H_2)=H.
$$

The normal-closure formula for automorphisms of an intermediate field gives

$$
\operatorname{Aut}(F/A)=N_G(H)/H=1.
\tag{11}
$$

Every order-four subgroup of $G$ is a Sylow two-subgroup, hence one of the nine conjugates $gHg^{-1}$. Its fixed field is $g(F)$, a conjugate copy of the source field. Its two cubic targets are $g(K),g(K')$. Transporting this copy back by $g^{-1}$ returns exactly $K,K'$. Different transports induced by elements of $G$ differ by an element of $N_G(H)=H$ and therefore act trivially on $F$.

If an arbitrary $\mathbf C$-isomorphism $g(F)\to F$ is used instead, it differs from this canonical transport by an element $\alpha\in\operatorname{Bir}(X)$. The targets are then $\alpha(K),\alpha(K')$. Their degrees and normal-closure canonical volumes are unchanged. In Picard rank one, a birational self-map of smooth $K$-trivial $X$ is small and preserves its ample numerical ray. The strict transform of an ample line bundle is ample, so the map is an isomorphism by its section ring. Thus $\operatorname{Bir}(X)=\operatorname{Aut}(X)$ in this case, and such transports also preserve intrinsic branch and pole complexity.

Choosing another reflection stabilizer therefore supplies conjugate presentations, not an additional cubic subfield on the fixed source beyond these symmetry orbits. This conclusion is restricted to the existing $G$-action and does not exclude a new cubic field arising from a different relative parametrization or additional global geometry.

## What a secondary complexity can accomplish

For the fixed third cover, the branch divisor $B$ is unchanged by square-class replacement. Among reduced-pole representatives in the minimum class, Theorem A fixes the unordered pair $\{D,Z\}$ and its pencil. Therefore an isomorphism-invariant complexity built from that branch pair, its discrepancies, its unoriented base ideal, or the cover's canonical volume is constant on this operation. An orientation-sensitive complexity can choose between $D$ and $Z$ once; it produces no third state. In Picard rank one both poles are irreducible, so their component count is already one.

Using every available anti-invariant canonical form in the ratio-to-source construction only adds the third row of the table, followed by a return to the same half-branch class. It supplies no strict secondary improvement at fixed volume among representatives of this cover.

Ratios of two different anti-invariant forms deserve a separate qualification. They equal ratios of their sections of $H$, and can produce different pencils in $|H|$. Such a ratio is an element of $F$; it does not represent the original quadratic square class in general. Passing to its square root would choose a different quadratic extension, and no cubic rationally connected quotient is supplied by this change. In the minimum-selector setting these pencils still have the same trace class, volume, and general-type generic surface by [selector-pencil-support.md](selector-pencil-support.md). The rigidity theorem does not deny their existence; it identifies the additional field-construction step they still require.

At fixed $A$, there are only the two cubic candidates $K,K'$. Selecting the better value of any proposed strict complexity stops after at most one change in that frame. Allowing ties gives no descent principle: the algebraic interchange can simply return to the earlier candidate. This is a statement about the set of choices, not a claim that the canonical-pencil recipe is automatically available in both directions with the same parameters.

Neither interchange is a birational dynamical system on $X$. The replacement $f\mapsto1/f$ changes a generator of the same quadratic field; it is not an $F$-automorphism sending $\sqrt f$ to its inverse. Likewise $K\leftrightarrow K'$ is not an $A$-automorphism of $F$, by (11). Repeating these operations cannot be converted into an infinite-automorphism argument.

## Remaining production requirement

The reduced-zero endpoint is rigid under a larger class of operations than previously checked: every minimum reduced-pole representative of the fixed square class, every smooth-model anti-invariant canonical form of that cover, and every reflection-conjugate presentation in the fixed $S_3\times S_3$ frame are accounted for above.

A productive next move must genuinely change the relative field $A$, construct a new cubic field outside the existing frame, or add a construction that converts a different section ratio into an admissible cover or a different integral movable class. A secondary branch or pole invariant alone does not provide that move.

There is a precise restriction if one seeks a new cubic field whose normal closure is the same $M$. If its canonical squared ratio has reduced poles in the minimum class, Theorem A forces that ratio to be $cf$ or $c/f$. The required order-three automorphism of $M$ must therefore lift the standard cubic Möbius action on this already fixed canonical pencil, up to rescaling and inversion. A change of coordinate on the pencil does not produce that automorphism of the threefold field. The existing $S_3\times S_3$ action supplies no such extra action through the fixed frame, but a genuinely new global symmetry is not ruled out.

No such new field or class, and no uniform bound for the surviving minimum volume, is proved here.
