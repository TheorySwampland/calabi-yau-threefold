# Projective canonicalization from a proper Moishezon model

Date: 2026-10-28. Status: new globalization theorem with proof below, pending separate mathematical review. This continues from d178348. It makes an actual analytic change of the smooth source usable in the projective boundedness argument, without assuming that the changed source is projective. The lower field and normal-closure field remain unchanged.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $K\subset F$ be a finite subfield of degree $e\le M$ with a rationally connected projective model. Let $L/K$ be its normal closure, with

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F).
\tag{1}
$$

Assume that there exists an **actual smooth compact Moishezon threefold** $X^+$ and a bimeromorphic map

$$
X\dashrightarrow X^+
\tag{2}
$$

which is an isomorphism outside analytic subsets of codimension at least two on both sides. Identify its field of meromorphic functions with $F$. Assume that the finite analytic normalization

$$
q^+:Z^+=\operatorname{Norm}_L(X^+)\longrightarrow X^+
\tag{3}
$$

has canonical singularities. The hypothesis concerns the whole proper normalization, not only a chosen local germ or the canonical model of $L$.

**Theorem.** Under these assumptions, $X$ is birationally and Hodge bounded in terms of $M$, and $\operatorname{vol}(L)$ is bounded in terms of $M$.

If $\kappa(L)=3$, there are normal **projective** varieties

$$
Y_{\rm can},\qquad T=Y_{\rm can}/H,\qquad Q=Y_{\rm can}/G,
\tag{4}
$$

with the following properties:

* $Y_{\rm can}$ is the canonical model of $L$ and is the finite normalization of $T$ in $L$.
* $T$ has $K_T=0$ Cartier and canonical singularities; every prime divisor of $T$ is represented by a prime divisor on the original projective $X$.
* $T\to Q$ is finite of degree $e$, and $Q$ is rationally connected.
* If $\Delta$ is the branch boundary of $\operatorname{Norm}_L(X)\to X$, then, after a common Veronese,

$$
\boxed{T=\operatorname{Proj}R(X,\Delta).}
\tag{5}
$$

Thus the conclusion includes an actual projective source model with canonical normalization and the same degree-$e$ lower field. Projectivity or Kählerness of $X^+$ and $Z^+$ is not a hypothesis. The theorem also does not require $q(L)>0$; it applies to an operation constructed in the residual $q(L)=0$ sector.

## Category and canonical form

The small bimeromorphism (2) transfers the nowhere-zero three-form $\Omega_X$ to a nowhere-zero holomorphic three-form $\Omega^+$ on $X^+$. Indeed, it extends across the omitted codimension-two subset by Hartogs extension for a line-bundle section. Its zero set would be a divisor, but there is no divisorial zero on the common open set. Hence

$$
K_{X^+}\simeq\mathcal O_{X^+}.
\tag{6}
$$

The finite normalization in (3) is compact and Moishezon: its meromorphic field is the finite extension $L/F$, of transcendence degree three. It carries the regular $H$-action, and its analytic quotient by $H$ is $X^+$. No regular action of the full group $G$ on $Z^+$ or $X^+$ is assumed.

There is a smooth projective modification

$$
a:W\longrightarrow Z^+.
\tag{7}
$$

This is the projective-modification theorem for compact Moishezon spaces, from [Moishezon, *Resolution theorems for compact complex spaces with a sufficiently large field of meromorphic functions*, 1967](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=2594&wshow=paper), combined with resolution of singularities. The map in (7) is holomorphic; the domain is an ordinary smooth projective algebraic threefold. Further resolutions needed below can be taken projective over $W$.

For sufficiently divisible $m$, canonicality gives

$$
\boxed{H^0(W,mK_W)=H^0(Z^+,\omega_{Z^+}^{[m]}).}
\tag{8}
$$

For one inclusion, a pluriform regular on $Z^+$ pulls back regularly because the exceptional discrepancies are nonnegative. For the other, a regular pluriform on $W$ has no pole at any codimension-one point of normal $Z^+$ and hence extends as a reflexive pluriform. This is the usual canonical extension argument and works in the analytic category. It uses canonicality, not merely klt singularities.

The left side of (8) is the intrinsic canonical ring of the function field $L$. Its finite generation and projective canonical model in the general-type case are the accepted canonical-model inputs already used in [cubic-residual-bound.md](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer). Every element of $G$ acts on this intrinsic ring, so $G$ acts regularly on $Y_{\rm can}$. This is where the construction returns to the projective category.

## No divisor is extracted from the analytic model

Assume $\kappa(L)=3$. The following argument includes the zero-discrepancy case; positivity of exceptional discrepancy alone would not suffice for canonical $Z^+$.

Choose a smooth projective common model of (7) and $Y_{\rm can}$, still denoted $W$, and let $P$ be the strict transform of a prime divisor on $Y_{\rm can}$. Suppose its center $C$ on $Z^+$ has codimension at least two. Write

$$
a_P=A_{Z^+}(P)-1\ge0.
$$

Take $m$ sufficiently divisible that $mK_{Z^+}$ is Cartier near the generic point of $C$ and $mK_{Y_{\rm can}}$ is very ample. The complete systems are identified by (8). Since $P$ is a prime on the canonical model, some section has vanishing order zero at its generic point.

Let $\tau$ be a local generator of $\omega_{Z^+}^{[m]}$ near the generic point of $C$. Every global section is locally $h_j\tau$ with $h_j$ holomorphic. Its pullback order at $P$ is

$$
v_P(h_j)+m a_P.
\tag{9}
$$

If $a_P>0$, (9) is positive for every section, contradicting the basepoint-free system on the canonical model.

If $a_P=0$, choose a section $h_0\tau$ whose order in (9) is zero. Then $h_0$ is a unit at the generic point of $C$: every function vanishing on $C$ has positive value for the valuation centered there. The residues of all ratios $h_j/h_0$ on $P$ therefore belong to the residue field $\mathbf C(C)$. The canonical system restricted to $P$ has image of dimension at most

$$
\dim C\le1.
$$

But the very ample system on $Y_{\rm can}$ embeds its prime divisor with a two-dimensional image. This is again a contradiction.

We have proved

$$
\boxed{\text{every prime divisor of }Y_{\rm can}
\text{ is represented on }Z^+.}
\tag{10}
$$

The proof makes no claim that the original analytic flop is projective, and uses no Hodge invariance for a non-Kähler intermediate manifold.

## A projective Calabi–Yau trace of the source

Finite morphisms preserve the dimension of prime-divisor centers. A prime in (10) therefore restricts to a prime divisor on $X^+$ under $Z^+\to X^+$. The small bimeromorphism (2) identifies that valuation with a prime divisor on $X$.

Now form the projective finite quotients in (4). For every prime divisor on $T$, choose a prime above it on $Y_{\rm can}$. Its restriction to $F$ is represented on $X$ by the preceding paragraph. Therefore

$$
\boxed{X\dashrightarrow T\text{ is a birational contraction extracting no divisor}.}
\tag{11}
$$

The rational volume form $\Omega_X$ has order zero at every prime of $T$. It consequently defines the canonical divisor

$$
K_T=0,
\tag{12}
$$

which is Cartier. On a common resolution with smooth $X$, it is regular, so every divisorial valuation over $T$ has log discrepancy at least one. Thus $T$ is canonical. This is the source-volume argument in [the nonextracting-model lemma](cubic-residual-bound.md#a-nonextracting-calabiyau-model).

The subgroup inclusion gives a finite map

$$
p:T\longrightarrow Q,
\qquad\deg p=[G:H]=e.
\tag{13}
$$

Its target has function field $K$ and is rationally connected. Both $T$ and $Q$ are projective because they are finite quotients of the projective canonical model. Also $Y_{\rm can}\to T$ is finite and normal with function field $L$, so it is exactly $\operatorname{Norm}_L(T)$. This proves the asserted projective canonicalization.

## Identification with the original branch ring

There is a second description that makes the projective endpoint concrete. Let

$$
\Delta^+=\sum_D\left(1-\frac1{r_D}\right)D
$$

be the branch boundary of $Z^+\to X^+$. Since the two smooth source models have the same prime-divisor valuations, $\Delta^+$ is the strict transform of the original branch boundary $\Delta$ on $X$.

The actual invariant volume form $(q^+)^*\Omega^+$ identifies, for divisible $m$,

$$
H^0(Z^+,mK_{Z^+})^H
=H^0(X^+,\mathcal O_{X^+}(m\Delta^+)).
\tag{14}
$$

There is no character twist in this identification: the chosen rational volume form is $H$-invariant. The identity can also be checked directly by the prime-divisor inequalities for an invariant rational coefficient in $F$.

Normality identifies sections of a divisor line bundle with meromorphic functions satisfying those inequalities. Smallness gives exactly the same inequalities on $X$ and $X^+$, hence

$$
\boxed{
H^0(X^+,m\Delta^+)=H^0(X,m\Delta)
}
\tag{15}
$$

inside their common meromorphic field. The right side is algebraic because $X$ is projective. Combining (8), (14), and (15) proves equality of graded rings after a common Veronese:

$$
\boxed{R(L,K_L)^H=R(X,\Delta).}
\tag{16}
$$

Taking Proj proves (5).

In the general-type case $\Delta$ is big by the existing branch identity $\kappa(X,\Delta)=\kappa(L)$. For a small positive rational $\epsilon$, the pair $(X,\epsilon\Delta)$ is klt. The supplied ordinary MMP and abundance theorems therefore construct the same ample model by a nonextracting projective adjoint program starting from $X$. These are the 2026-09-24 inputs at commit 1581d4c, [ordinary MMP Corollary cor:ordinary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) and [log abundance Theorem thm:main](../input/openai/log-abundance/sections/introduction.tex), applied directly to the effective rational boundary $\epsilon\Delta$.

Consequently the endpoint need not be accessed by a projective version of the specific analytic flop. The intrinsic branch ring on the original projective source produces it.

## Uniform bound after globalization

The remainder is the existing bounded-norm mechanism, now applied to the projective $T$ constructed above. At a prime of $Q$, with ramification and residue degrees $r_i,f_i$ in $F/K$, the norm boundary satisfies

$$
\gamma=1-\frac1e\sum_i f_i,
\qquad
0\le\gamma\le1-\frac1e,
\qquad
e(K_Q+\Gamma)\sim0.
\tag{17}
$$

Every positive coefficient is at least $1/e$, and the valuation formula gives

$$
A_{Q,\Gamma}(v)
=\frac1e\sum_i f_iA_T(w_i)\ge\frac1e.
\tag{18}
$$

Thus $(Q,\Gamma)$ lies in the rationally connected $1/M$-lc log Calabi–Yau class with a fixed positive coefficient lower bound. In the general-type case $\Gamma\ne0$: its support equals the full closure's branch support by faithfulness of the action on $G/H$, and a vanishing boundary would force the canonical class upstairs to be torsion.

[Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6, arXiv:1804.09127v2](https://arxiv.org/pdf/1804.09127v2) supplies a bounded marked model $Q'$ isomorphic in codimension one. Normalizing $Q'$ in $F$ preserves the property that every prime is represented on $X$. Transferring a bounded very ample divisor from this finite cover gives an integral big movable divisor on $X$ with uniformly bounded volume. The inherited movable-volume theorem yields birational and Hodge boundedness.

The marked branch support also bounds the canonical volume of $Y_{\rm can}$: the full branch boundary minus $\Gamma$ is effective and lies in that bounded support, and $|G|\le M!$. This is exactly the argument in [the canonical-normalization volume bound](cubic-residual-bound.md#bounding-the-normal-closure-volume-itself), starting at the projective finite map (13).

If $\kappa(L)\le2$, the previously proved [non-general-type normal-closure theorem](non-general-type-normal-closure.md) already bounds the source, and the canonical volume is zero. This completes the theorem without imposing a Kodaira-dimension assumption on its statement.

## A finite algebraic test for the same endpoint

The companion [adjoint-contraction criterion](nonklt-adjoint-contraction.md) gives a test on the original projective source. Choose $N$ divisible enough that $N\Delta$ is Cartier and the Veronese ring $R(X,N\Delta)$ is generated in degree one. Let $\mathfrak b_N$ be the full base ideal of $|N\Delta|$, and let $\mathcal I_N$ be the canonical-extension ideal from [branch-pluricanonical-ideal.md](branch-pluricanonical-ideal.md).

Then

$$
\boxed{\mathfrak b_N\subseteq\mathcal I_N}
\tag{19}
$$

is sufficient to identify the invariant canonical ring with the full branch ring. Degree-one generation and multiplicativity of the extension ideals propagate this one containment to every degree in the Veronese. The resulting projective $T=\operatorname{Proj}R(X,\Delta)$ has canonical normalization in $L$ and supplies the same boundedness conclusion.

The actual Moishezon operation in the theorem automatically satisfies (19), by (16). Thus the analytic construction has a concrete algebraic output: the branch system's base orders already absorb the pluricanonical extension defect. The full base ideal, including orders over curves and points, is required; checking only fixed prime components is insufficient.

The finite test does not assert that arbitrary non-klt branch data satisfy (19). In particular, if $\Delta$ is already semiample, its sufficiently divisible base ideal is the unit ideal, and (19) forces the original normalization to be canonical. In that case the branch-adjoint contraction alone cannot repair a pre-existing defect.

## Actual source operation and remaining scope

The [ordinary rational-center cubic construction](zero-irregularity-cubic-centre.md) supplies (16) directly under its stated global branch hypotheses. Its negative normal-bundle calculation forces every relevant global branch-line-bundle section to vanish to the order needed for extension of a pluriform on the normalized blowup. Consequently the entire reflexive canonical ring of the original double normalization equals the canonical ring of a smooth projective model, even though that original normalization can be non-klt. This is stronger than the invariant containment (19).

The canonical-ring-to-quotient step is then entirely projective. Pass to an **even Veronese** in the double-cover case; the natural deck character in odd pluricanonical degrees must not be omitted. The invariant ring is $R(X,B)$ with its grading rescaled, so its Proj is also $\operatorname{Proj}R(X,B/2)$. The small-klt-multiple $B$-MMP constructs this nonextracting projective $T$. The intrinsic $S_3$-action on the full canonical ring gives $T=Y_{\rm can}/H$, $Q=Y_{\rm can}/S_3$, and the finite degree-three map (13). Thus the actual cubic sector does not depend on proving projectivity of an individual flop.

The same companion construction also provides an actual analytic source canonicalization by Atiyah flops at its specified ordinary rational branch curves. Its local operation, global compact gluing, and branch behavior are established there. Its resulting proper smooth Moishezon source has canonical finite normalization in the same $L$, so the general theorem above gives an independent globalization. Ordinary multiplicity-two centers may remain when their normalization is canonical; the zero-discrepancy argument explicitly allows this.

No deformation of the branch section, arbitrary replacement of a quadratic extension, or finite enlargement of $L$ is being substituted for the original cubic field. The same $F/K$ and the same $L$ are retained. The newly bounded sector therefore includes actual irregularity-zero noncanonical normalizations to which the companion source operation applies.

This construction does not produce a repair for arbitrary point centers, nonordinary curve centers, or the remaining higher-genus branch geometry. It also supplies no source operation for the free $\lambda=\delta$ selector merely from that numerical condition. In particular, a negative branch intersection used by the rational-curve operation is not automatically present on a Picard-one source with ample branch class.

The unrestricted Hodge bound remains unresolved. The completed mechanisms recover a projective canonical finite quotient from global extension of the branch-ring generators, or from an actual proper Moishezon source change, while preserving the degree and field data.
