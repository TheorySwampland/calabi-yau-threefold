# A small Serre curve for a minimum selector

Date: 2026-10-25. Status: new deduction from minimum-selector section exclusion and the nef Bogomolov inequality, pending separate mathematical review. The argument includes null effective divisors, nonreduced curves and reflexive Serre sheaves. It does not construct a subcanonical thickening of an arbitrary curve.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef-big representative of the minimum positive integral movable volume. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

Suppose a rank-two reflexive sheaf has an actual Serre sequence

$$
0\longrightarrow\mathcal O_X\xrightarrow{\sigma}\mathcal E
\longrightarrow\mathcal I_D(H)\longrightarrow0,
\tag{2}
$$

where $D$ is a nonempty pure Cohen–Macaulay curve. Thus $\det\mathcal E=H$ and $c_2(\mathcal E)=[D]$. Write $f=H[D]$.

**Theorem.** If $h^0(X,\mathcal E)\ge3$, then

$$
\boxed{4f\ge V.}
\tag{3}
$$

No avoidance of the null primes is required. In particular a nonempty Serre curve entirely supported on them is excluded under the section hypothesis.

If $D$ is locally a complete intersection and

$$
\omega_D\simeq\mathcal O_D(H),\qquad h^0(D,\mathcal O_D)=1,
\tag{4}
$$

the Serre bundle exists and has $h^0(\mathcal E)\ge r-f/2$. Consequently every nonempty curve in (4) satisfies (3) whenever $V\ge48$. Connectedness of a nonreduced curve is not substituted for the structure-sheaf condition.

## Minimum-specific section exclusion

The accepted [divisor-section exclusion](minimum-selector-positive-prime-degree.md#restriction-to-an-arbitrary-prime) states

$$
h^0(X,H-B)\le1\qquad\text{for every nonzero effective divisor }B.
\tag{5}
$$

This includes null divisors. The accepted [mixed-intersection minimum](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) also gives

$$
H^2B<V\quad\Longrightarrow\quad h^0(X,B)\le1.
\tag{6}
$$

Indeed, two sections would produce a nonzero integral moving part $M$. It is big in the nonfibred branch and satisfies $H^2M\ge V$. The fixed part is effective and $H$ is nef, contradicting $H^2B<V$. No nefness of $B$ is assumed.

## The unstable quotient

If $4f<V$, then

$$
\bigl(4c_2(\mathcal E)-c_1(\mathcal E)^2\bigr)H=4f-V<0.
\tag{7}
$$

The nef Bogomolov inequality used in [the minimum-pencil argument](minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel) makes $\mathcal E$ slope unstable for $H^2$. A saturated rank-one subsheaf is reflexive, hence a line bundle on the smooth threefold. Write its destabilizing sequence as

$$
0\longrightarrow\mathcal O_X(H-B)\longrightarrow\mathcal E
\longrightarrow\mathcal I_Z(B)\longrightarrow0,
\qquad b=H^2B<V/2,
\tag{8}
$$

where $Z$ has codimension at least two and may be empty.

The composition of $\sigma$ with the quotient in (8) is nonzero. Otherwise $\sigma$ factors through a section of $\mathcal O_X(H-B)$. Its positive degree $H^2(H-B)>V/2$ forces a nonempty divisorial zero. Saturation makes the inclusion a subbundle at the generic point of every prime divisor, so $\sigma$ would also have a divisorial zero. This contradicts the torsion-free quotient in (2).

Thus $B$ has a nonzero section. If its effective divisor is nonzero, (5), (6) and (8) give

$$
h^0(X,\mathcal E)
\le h^0(X,H-B)+h^0(X,\mathcal I_Z(B))
\le2,
\tag{9}
$$

contrary to the hypothesis. This handles the null-divisor case as well.

If the projected section has zero divisor, $\mathcal O_X(B)\simeq\mathcal O_X$. A nonzero global section of $\mathcal I_Z$ is then a nonzero constant, so $Z=\varnothing$. The composition $\mathcal O_X\xrightarrow{\sigma}\mathcal E\to\mathcal O_X$ is an isomorphism up to a scalar. It splits off the Serre section itself, and its quotient is the line bundle $\mathcal O_X(H)$. Equation (2) would make $\mathcal I_D(H)$ invertible, impossible for a nonempty codimension-two curve. This proves (3).

No normalization of $D$ enters the proof. The finite singularities of $\mathcal E$ do not affect its absence of divisorial zeros or the saturation argument.

## Subcanonical corollary

Under (4), nef-big vanishing and duality give

$$
H^2(X,\mathcal O_X(-H))=H^1(X,\mathcal O_X(H))^*=0.
\tag{10}
$$

Hartshorne–Serre therefore lifts the unit trivialization of $\omega_D(-H)$ to (2), with $\mathcal E$ locally free. This is the same construction used in [the elliptic-ribbon calculation](elliptic-line-ribbon-normal-bundle.md).

For the Gorenstein curve in (4), Riemann–Roch and duality give

$$
2p_a(D)-2=f,\qquad h^0(D,\omega_D)=p_a(D)=f/2+1.
\tag{11}
$$

Restriction of sections and $H^1(X,\mathcal O_X)=0$ imply

$$
h^0(X,\mathcal E)=1+h^0(X,\mathcal I_D(H))
\ge1+r-h^0(D,\omega_D)=r-f/2.
\tag{12}
$$

If $V\ge48$ and $f<V/4$, Miyaoka nonnegativity $c\ge0$ gives

$$
r-f/2>V/6-V/8=V/24\ge2.
\tag{13}
$$

Thus the integer $h^0(\mathcal E)$ is at least three, contradicting the theorem. This proves the corollary.

For example, an $H$-subcanonical ribbon of degree two with $h^0(\mathcal O_D)=1$ cannot exist in the established large-volume source range. Producing such a ribbon remains a separate geometric task: a proposed conormal quotient does not by itself remove the nilpotent Picard obstruction, and a first-order ribbon does not automatically extend to higher thickenings.
