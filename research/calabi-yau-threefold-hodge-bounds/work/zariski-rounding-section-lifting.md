# Zariski rounding and section lifting

Date: 2026-10-25. Status: fractional-boundary singularities and arbitrary integral resolution-exceptional corrections are removed from the lifting obstruction; the deductions await separate mathematical review. When the moving Noether–Lefschetz generators all descend modulo such curves, every nef series has canonical degree at least half the canonical volume, and the actual moving-curve gonality satisfies $M^2\le4\operatorname{gon}(C)$. Positive-degree base-curve terms remain outside this conclusion.

## Surface vanishing

Let $T$ be a smooth complex projective surface, let $P$ be an integral nef and big divisor, and let $Q$ be integral and nef. Suppose $R=P-Q$ is big, with Zariski decomposition

$$
R=A+N,
\qquad A\text{ nef and big},\quad N\ge0.
\tag{1}
$$

Set $Z_0=\lfloor N\rfloor$ and $\Delta=\{N\}$. Then, for every integer $j\ge0$,

$$
\boxed{
H^1\bigl(T,K_T+R-Z_0+jP\bigr)=0.
}
\tag{2}
$$

There is no hypothesis on the singularities of the pair $(T,\Delta)$ or on the intersections of the components of $N$.

Here is the multiplier-ideal proof. Put

$$
L_j=K_T+R-Z_0+jP=K_T+A+\Delta+jP.
$$

Nadel vanishing gives $H^1(T,\mathcal O_T(L_j)\otimes\mathcal J(T,\Delta))=0$, because $A+jP$ is nef and big. Every coefficient of $\Delta$ is less than one, so the quotient $\mathcal O_T/\mathcal J(T,\Delta)$ is supported at finitely many points. Its first cohomology therefore vanishes. The exact sequence for the multiplier ideal gives (2). This is the surface specialization of [Fujino, Theorems 3.4.2 and 3.5.3, printed pp. 61–63](https://www.math.kyoto-u.ac.jp/~fujino/foundation1.pdf#page=73).

Equivalently, $R-Z_0+jP=\lceil A+jP\rceil$, so (2) follows from the surface rounding theorem of Sakai, recorded in [Enokizono, Proposition 4.8](https://arxiv.org/pdf/2007.06519#page=14).

In particular, a nontrivial multiplier ideal introduces no loss in (2). Automatic klt singularities need not be established to apply the lifting argument.

## Integral correction

The following finite procedure can reduce the correction below $Z_0$:

1. Set $D_0=R-Z_0$.
2. If a prime component $C$ of the current effective integral correction $Z_i$ satisfies $D_iC>0$, set $Z_{i+1}=Z_i-C$ and $D_{i+1}=D_i+C$.
3. Stop when no such component remains.

At most the sum of the coefficients of $Z_0$ steps occur. Write the output as $Z$ and $D=R-Z$. Then

$$
0\le Z\le\lfloor N\rfloor,
\qquad DC\le0\quad\text{for every component }C\subset Z,
\tag{3}
$$

and

$$
\boxed{
H^1\bigl(T,K_T+R-Z+jP\bigr)=0
\quad\text{for every }j\ge0.
}
\tag{4}
$$

For completeness, the vanishing survives each removal directly. Adjunction gives

$$
0\longrightarrow\mathcal O_T(K_T+D_i+jP)
\longrightarrow\mathcal O_T(K_T+D_i+C+jP)
\longrightarrow\omega_C\otimes\mathcal O_C(D_i+jP)
\longrightarrow0.
\tag{5}
$$

The integral curve $C$ is Cartier on smooth $T$, hence Gorenstein. Curve duality identifies the first cohomology of the last term with the dual of $H^0(C,\mathcal O_C(-D_i-jP))$. This space is zero because $(D_i+jP)C\ge D_iC>0$. Induction from (2) proves (4), including singular components $C$.

This procedure is the construction of the integral negative part in [Enokizono, Theorem 3.5 and Remark 3.17](https://arxiv.org/pdf/2007.06519#page=10). The direct argument above is sufficient for (3)–(4); no assertion that $D$ itself is nef is needed.

## Actual ambient lifting

Retain the actual source: $X$ is a smooth projective Calabi–Yau threefold, $H$ is its nef-big minimum selector, $S\in|H|$ is an actual Du Val section, and $\rho:T\to S$ is a smooth resolution. Assume that the full-ring contraction $h:X\to Y$ has fibers of dimension at most one. Put

$$
P=\rho^*K_S,\qquad V=P^2=H^3.
$$

Let $Q$ be integral and nef with $h^0(T,Q)\ge2$ and $f=PQ<V/2$. The [Zariski budget](rational-negative-curve-effective-lifting.md#zariski-correction-budget) applies to $R=P-Q$: it is big, and, writing $n=PN$ and $a=Q^2$,

$$
n\le V-f-\sqrt{V(V-2f+a)}<V-f.
\tag{6}
$$

Choose either $Z=\lfloor N\rfloor$ or the smaller correction produced above.

**Lifting theorem.** The corrected class $Q+Z$ cannot be an ambient restriction even modulo an arbitrary integral resolution-exceptional divisor:

$$
\mathcal O_T(Q+Z)\simeq\rho^*(B|_S)\otimes\mathcal O_T(E),
\qquad B\in\operatorname{Pic}(X),
\qquad E\text{ integral and }\rho\text{-exceptional}.
\tag{7}
$$

The coefficients of $E$ may have either sign. No nefness of $Q+Z$ is needed.

To prove this, assume (7) and put $G=H-B$. Then $R-Z=\rho^*(G|_S)-E$. For $j\ge0$, set

$$
\mathcal F_j=
\rho_*\bigl(\omega_T\otimes\rho^*((G+jH)|_S)\otimes\mathcal O_T(-E)\bigr).
$$

This sheaf is torsion-free of rank one and agrees with $\omega_S\otimes(G+jH)|_S$ away from finitely many points. Since $S$ is normal and Gorenstein, its double dual is exactly that line bundle. Thus $\mathcal F_j$ injects into this line bundle with a quotient of finite support.

The Leray edge map injects $H^1(S,\mathcal F_j)$ into the vanishing group in (4). The finite quotient also has vanishing first cohomology, so the sheaf exact sequence gives

$$
H^1\bigl(S,(G+(j+1)H)|_S\bigr)=0
\quad(j\ge0).
\tag{8}
$$

The successive divisor sequences for $S$ therefore inject $H^2(X,G)$ into $H^2(X,G+kH)$. For sufficiently large $k$ divisible by a semiample index, the latter group vanishes: $R^2h_*\mathcal O_X(G)=0$ by the fiber-dimension bound, and relative Serre vanishing kills the remaining terms of total degree two in the Leray spectral sequence. Consequently $H^2(X,G)=0$.

Calabi–Yau Serre duality yields $H^1(X,B-H)=0$, so ambient restriction to $B|_S$ is surjective. The torsion-free sheaf $\rho_*\mathcal O_T(Q+Z)$ has double dual $B|_S$, again because $E$ lies over finitely many points. Consequently

$$
H^0(X,B)\twoheadrightarrow H^0(S,B|_S)
\hookleftarrow H^0(T,Q+Z).
\tag{9}
$$

Thus every section in the right-hand subspace has an ambient extension. Since $Z\ge0$, that subspace has at least two sections. Orthogonality $PE=0$ gives

$$
0<H^2B=P(Q+Z)\le f+n<V.
\tag{10}
$$

The strict positivity follows from $PQ>0$: a nontrivial nef class with at least two sections cannot be orthogonal to the nef-big $P$. Removing the fixed divisor of $B$ gives a nonzero integral movable class of mixed degree below $V$, contrary to the [minimum mixed-degree inequality](minimum-selector-linear-pencil-transfer.md#the-mixed-degree-of-every-movable-divisor). This proves the theorem.

## Automatic production from the Picard group

Suppose every line bundle on $T$ is an ambient restriction modulo an integral $\rho$-exceptional divisor; equivalently,

$$
\operatorname{Pic}(T)
=\operatorname{im}\!\left(\operatorname{Pic}(X)\to\operatorname{Pic}(T)\right)
+\sum_{E_i\text{ contracted by }\rho}\mathbf Z[E_i].
\tag{11}
$$

Then (7) automatically holds for the integral class $Q+Z$. The lifting theorem proves

$$
\boxed{
Q\text{ integral and nef},\quad h^0(T,Q)\ge2
\quad\Longrightarrow\quad PQ\ge V/2.
}
\tag{12}
$$

No condition on the genus or singularities of a component of $N$ or $Z$ occurs in (12).

There is a concrete actual scope for (11). Apply the [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md) to a very general moving surface on the base principalization $\pi:W\to X$. If the complete base of $|H|$ is finite, the restrictions of all $\pi$-exceptional divisors lie over points of $S$. If, in addition, every curve contracted by the moving morphism on $T$ is contracted by $\rho$, all the remaining Noether–Lefschetz generators are also $\rho$-exceptional. This gives (11) integrally.

In particular, (11) holds when $|H|$ is free and the full-ring model is small. A very general $S$ avoids the finitely many images of the full-ring exceptional curves. Its restricted $H$ is ample, so the degree-one morphism contracts no curve on $S$; the moving Noether–Lefschetz theorem gives $\operatorname{Pic}(X)\simeq\operatorname{Pic}(S)$. Further point resolutions add only the exceptional generators in (11).

## The actual moving-curve gonality

Assume (11). Let $M$ be the actual free canonical moving divisor on $T$, and let $C\in|M|$ be a smooth integral member. Write

$$
d=M^2>0,\qquad p=PM\le V,\qquad k=\operatorname{gon}(C).
$$

Then

$$
\boxed{M^2\le4\operatorname{gon}(C).}
\tag{13}
$$

Indeed, if $d>4k$, the [actual Lazarsfeld–Mukai instability construction](minimum-selector-linear-pencil-transfer.md#the-surface-kernel-needs-only-its-positive-cone) produces an integral divisor $Q$ with two independent sections and no fixed component. Thus $Q$ is nef. The divisor $M-2Q$ lies in the positive cone containing $P$, so

$$
0<P(M-2Q)=p-2PQ.
$$

Consequently $PQ<p/2\le V/2$, contradicting (12). This argument uses the actual kernel series and does not require its members to be connected or its square to vanish.

## Remaining descent boundary

Only the combined class $Q+Z$ must descend modulo integral resolution-exceptional curves in (7). Neither separate descent of $Q$ and $Z$ nor a sign condition on the exceptional difference is required. This complements the exact residual-section equality in [exceptional correction and residual descent](exceptional-correction-residual-descent.md).

For the general nonfree source, base divisors over curves and moving-map-contracted curves that map onto curves of $S$ need not be $\rho$-exceptional. The reflexive-hull argument removes only discrepancies over finitely many points. It also requires the ambient surface class to be Cartier, as provided by (7) or (11). These remaining terms are not erased by rounding. No unrestricted Hodge bound is asserted.
