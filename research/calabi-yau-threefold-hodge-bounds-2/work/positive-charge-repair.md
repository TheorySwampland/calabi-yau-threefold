# Integral repair at a positive-charge point endpoint

Date: 2026-10-28. Continuation from batch 609cf17.

An actual generated moving system with an isolated E3/E4/E5 contraction admits an integral adjoint repair once its target adjoint is nef and the moving cube exceeds the exceptional cost. For an E5 point, the repaired divisor is nef without any generation hypothesis on twice the target adjoint. A complete system with at least eight sections supplies the positive-cube condition in the single-point case. The construction also works for disjoint point fibres when their actual point ideal is generated.

The new step is a Mori-contraction argument for the rounded index-two divisor. It strengthens the conditional repair in [adjoint-model-production.md](adjoint-model-production.md#integral-repairs-across-a-single-singular-point). It does not assert generation of every adjoint-wall candidate.

## The point endpoint and its exact class

Let $T$ be a smooth projective complex threefold birational to a smooth strict Calabi–Yau threefold. Fix its effective canonical divisor $K_T^\Omega$ from the transported volume form. Let

$$
f:T\longrightarrow Y
$$

be the blowup of a reduced finite set $Q=\{p_1,\ldots,p_s\}$ on a normal projective threefold, an isomorphism outside $Q$. Assume the exceptional divisors $E_i$ are disjoint and each local contraction has type E3, E4, or E5. Write $s_{34}$ and $s_5$ for the respective numbers. The relevant local data are

| Type | Exceptional divisor | Normal bundle | Canonical discrepancy | Exceptional cube |
| --- | --- | --- | --- | --- |
| E3 | smooth quadric | $\mathcal O(-1,-1)$ | $1$ | $2$ |
| E4 | quadric cone with smooth blowup | $\mathcal O_E(-1)$ | $1$ | $2$ |
| E5 | $\mathbf P^2$ | $\mathcal O(-2)$ | $1/2$ | $4$ |

Thus

$$
K_T=f^*K_Y+\sum_i a_iE_i,
\qquad
I_Q\mathcal O_T=\mathcal O_T\!\left(-\sum_iE_i\right),
\qquad
a_i=
\begin{cases}
1,&i\text{ of type E3 or E4},\\
1/2,&i\text{ of type E5}.
\end{cases}
\tag{1}
$$

These are the local contractions in [Clemens–Kollár–Mori, *Higher dimensional complex geometry*, §5.5 and pp. 33–34](https://www.numdam.org/issue/AST_1988__166__1_0.pdf#page=33). In particular $Y$ is rationally Gorenstein, so the pullbacks below are defined.

Let $M_0$ be a globally generated nef-big Cartier divisor on $Y$ and suppose

$$
N_0=K_Y+M_0
\quad\text{is nef}.
\tag{2}
$$

It is big: $K_Y^\Omega=f_*K_T^\Omega$ is effective and $M_0$ is big. Put

$$
M=f^*M_0,\qquad
P=M-\sum_iE_i,\qquad
D=K_T+P.
\tag{3}
$$

Assume for the moment that $P$ is nef and that the morphism of $M_0$ has no positive-dimensional fibre through any $p_i$. Then

$$
\boxed{D\text{ is nef}.}
\tag{4}
$$

If in addition

$$
M_0^3>2s_{34}+4s_5,
\tag{5}
$$

then $(T,D)$ is an admissible smooth integral adjoint pair:

$$
D,\ D-K_T=P
\quad\text{are nef-big Cartier divisors}.
\tag{6}
$$

Their exact classes and cubes are

$$
\boxed{
\begin{aligned}
P^3&=M_0^3-2s_{34}-4s_5,\\
D&=f^*N_0-\frac12\sum_{i\ {\rm of\ type\ E5}}E_i,\\
D^3&=N_0^3-\frac{s_5}{2}.
\end{aligned}}
\tag{7}
$$

The expression $D=K_T+P$ proves integrality on the smooth source. Formula (7) never replaces $D$ by an index-clearing multiple. Also

$$
\operatorname{vol}(K_T+M)=N_0^3.
\tag{8}
$$

Indeed $K_T+M=f^*N_0+\sum a_iE_i$; after clearing denominators, an effective exceptional summand adds no sections over the normal target. Consequently an actual candidate satisfying

$$
\operatorname{vol}(K_T+M)<\nu_{\rm old}
\tag{9}
$$

produces $D^3<\nu_{\rm old}$. If $s_5>0$, even the weak comparison $\operatorname{vol}(K_T+M)\le\nu_{\rm old}$ suffices.

## The ruled-surface calculation

Two elementary surface facts give (4).

Let $F\to B$ be a smooth $\mathbf P^1$-bundle and $H$ a nef-big divisor on $F$. There is at most one irreducible $H$-null curve. The Néron–Severi space has dimension two, and Hodge index makes $H^\perp$ a negative line. Two distinct effective curves in that line would have negative mutual intersection, which is impossible.

Every irreducible negative curve $S$ on $F$ is a smooth section. To see this, let $a=S\cdot\ell$ be its degree over $B$, where $\ell$ is a ruling fibre, and let $g=g(B)$. A vertical irreducible curve has square zero, so $a>0$. The canonical formula for a ruled surface and adjunction give

$$
2p_a(S)-2
=
\left(1-\frac1a\right)S_F^2+a(2g-2).
\tag{10}
$$

Riemann–Hurwitz for the normalization of $S$ and $p_a(S)\ge g(\overline S)$ show that the left side minus $a(2g-2)$ is nonnegative. Since $S_F^2<0$, (10) forces $a=1$. Equality then forces smoothness, and the degree-one map $S\to B$ is an isomorphism.

Now let $F\subset T$ be the ruled exceptional divisor of a smooth-curve Mori contraction, and let $E\subset T$ be an E5 plane. Suppose $M|_F$ is nef-big, $M|_E=0$, and $F\cap E$ is nonempty. The preceding fact gives

$$
E|_F=rS,\qquad F|_E=rS
\tag{11}
$$

for one smooth section $S$ and the same intersection multiplicity $r\ge1$. Write $q=\deg_{\mathcal O_{\mathbf P^2}(1)}S>0$ and $u=S_F^2<0$. The normal bundle of $E$ gives

$$
ru=E\cdot S=-2q.
\tag{12}
$$

Using $K_T|_E=\mathcal O(-1)$ and adjunction first on $F$, then on the plane, gives

$$
u-q+rq^2=2g(S)-2=q^2-3q.
\tag{13}
$$

Substitution of (12) yields

$$
(1-r)(rq^2+2q)=0.
$$

Therefore

$$
\boxed{r=1,\qquad E\cdot\ell=1.}
\tag{14}
$$

This proves the scheme-theoretic multiplicity needed for the index-two calculation.

## Nefness of the integral repair

Suppose $D$ is not nef. Since $D=K_T+P$ and $P$ is nef, the cone theorem gives a $K_T$-negative extremal ray on which $D$ is negative. Its contraction cannot have fibre type: the curves of a general fibre would cover $T$ and have negative intersection with the effective divisor $K_T^\Omega$. For a smooth threefold, the birational possibilities are an E1 ruled divisor or the point types E2–E5. This is the smooth-threefold classification in the cited §5.5.

None of the specified $E_i$ is negative for $D$. Formula (7) restricts to zero on an E3/E4 divisor and to $\mathcal O_{\mathbf P^2}(1)$ on an E5 divisor.

Let $F$ be the exceptional divisor of the negative ray. If $F$ meets no E5 divisor, (7) already makes $D$ nonnegative on its contracted curves. Thus $F$ meets an E5 divisor over some $p_i$. Let $\phi$ be the morphism of $M_0$. The image $f(F)$ is a surface through $p_i$. If $\phi(f(F))$ had dimension at most one, the fibre-dimension theorem would give a positive-dimensional fibre through $p_i$. The assumed finite fibre therefore implies that $M|_F$ is nef and big.

If $F$ is a point-type exceptional divisor, $M|_F$ is ample. This follows directly for a plane and a quadric cone; on a smooth quadric, nefness and positive square force positivity on both rulings. But $F\cap E_i$ contains a curve of $M$-degree zero. This is a contradiction.

It remains that $F$ is an E1 ruled divisor. Every component of every $F\cap E_i$ is $M|_F$-null. By the ruled-surface calculation all these intersections have the same single section as support. Since the $E_i$ are disjoint, $F$ meets at most one of them. That one must be E5. Let $\ell$ be a general ruling fibre. Equations (3) and (14) give

$$
P\cdot\ell=M\cdot\ell-1\ge0,
\qquad
D\cdot\ell=M\cdot\ell-2<0,
$$

because $K_T\cdot\ell=-1$. Integrality forces $M\cdot\ell=1$, and hence $D\cdot\ell=-1$. But then

$$
f^*N_0\cdot\ell
=
D\cdot\ell+\frac12E_i\cdot\ell
=-\frac12,
\tag{15}
$$

contradicting (2). This proves (4).

Mixed intersections of pulled-back divisors with the point exceptional divisors vanish, and different $E_i$ do not meet. Thus (1) gives every formula in (7). Under (5), $P$ is nef with positive cube, hence big. Since $D=P+K_T^\Omega$, it is big as well. This also proves the E5 positive-cube condition for $D$ without assuming $N_0^3>1/2$ separately.

## A source-generated single-point sector

Here the generation, Cartier-descent, finite-fibre, and cube requirements come from one actual source system.

Suppose $M$ is a globally generated big Cartier divisor on smooth $T$, and the connected-fibre morphism in the Stein factorization of its complete map is

$$
f:T\longrightarrow Y,
$$

where $f$ is one of the single E3/E4/E5 contractions above. Let $j:Y\to\phi_M(T)$ be the finite part. Then

$$
M=f^*M_0,\qquad M_0=j^*\mathcal O_{\phi_M(T)}(1)
\tag{16}
$$

with $M_0$ ample, generated, and Cartier. Thus its morphism has finite fibres. This uses the actual source system; no Cartier descent of a merely numerical class is presumed.

For one point, ordinary generation and the finite-fibre condition already prove that $P=M-E$ is nef. For a curve outside $E$ with nonconstant image, choose a hyperplane through $\phi_{M_0}(p)$ avoiding the image of that curve. Its pullback contains $E$ and bounds the curve's $E$-intersection by its $M$-degree. An $M$-null curve meeting $E$ would give a positive-dimensional target fibre through $p$, which is excluded. On $E$, the restriction $P|_E=-E|_E$ is ample.

Let $r=h^0(T,M)=h^0(Y,M_0)$. The complete image is a nondegenerate threefold in $\mathbf P^{r-1}$. The elementary degree bound gives

$$
M_0^3=\deg(\phi_{M_0})\deg(\phi_{M_0}(Y))
\ge r-3.
\tag{17}
$$

The degree bound is stated, for example, as $(*)$ in [Eisenbud–Green–Hulek–Popescu, *Small Schemes and Varieties of Minimal Degree*, p. 1](https://eisenbud.github.io/papers/pdfs/2006-002.pdf#page=1).

Consequently, under the actual target condition $K_Y+M_0$ nef,

$$
\boxed{
h^0(T,M)\ge8
\quad\Longrightarrow\quad
D=K_T+M-E
\text{ is an admissible integral repair}.
}
\tag{18}
$$

For E3/E4 alone, six sections suffice. Its cube equals $\operatorname{vol}(K_T+M)$ in these two types and is smaller by $1/2$ in type E5. Combining (18) with (9) gives an actual strict decrease from a previously attained adjoint minimum. Thus an endpoint satisfying all these source-generated hypotheses is excluded at that minimum.

The hypothesis that the connected-fibre map is exactly the displayed point contraction matters. Global generation of $M$ alone permits additional positive-dimensional fibres and does not establish (18).

## A simultaneous point-ideal certificate

For several points, assume the actual sheaf

$$
I_Q\otimes\mathcal O_Y(M_0)
\quad\text{is globally generated}.
\tag{19}
$$

Pulling its evaluation map to $T$ and using (1) makes $P$ globally generated. Condition (19) also gives the needed finite fibres at every $p_i$.

More explicitly, let $\Lambda$ be the projective linear span of $\phi_{M_0}(Q)$. Then

$$
\boxed{
I_Q\otimes\mathcal O_Y(M_0)\text{ is generated}
\quad\Longleftrightarrow\quad
\phi_{M_0}^{-1}(\Lambda)=Q
\text{ scheme-theoretically}.
}
\tag{20}
$$

The sections on the left are exactly the linear forms vanishing on $\Lambda$. Their pullbacks generate the inverse-image ideal. Every fibre over $\phi_{M_0}(p_i)$ is consequently contained in the finite scheme $Q$. Arbitrary null fibres away from $Q$ are allowed.

In a very ample embedding, it suffices that $\Lambda\cap Y$ have set-theoretic support $Q$ and that $\Lambda\cap\mathbf T_pY=\{p\}$ for every $p\in Q$. The latter condition says that the linear forms generate $\mathfrak m_p/\mathfrak m_p^2$; Nakayama gives the reduced point ideal, also at these singular points. A numerical point count does not supply this tangent and support condition.

The same degree bound (17) gives a convenient sufficient cube budget:

$$
h^0(Y,M_0)\ge2s_{34}+4s_5+4
\quad\Longrightarrow\quad
P^3>0.
\tag{21}
$$

Thus (19), (21), and (2) produce a simultaneous smooth admissible integral repair with the exact cube (7).

For completeness, if $M_0$ is very ample and $s=\#Q$, products of $s$ hyperplanes generate $I_Q(sM_0)$: away from $Q$ choose one factor through each point avoiding the test point; at a selected point take the other factors to be units and vary its own factor to generate the maximal ideal. The resulting scaled construction is actual, and $K_Y+sM_0=N_0+(s-1)M_0$ remains nef. Its multiplication cost is explicit; it does not establish the unscaled volume comparison (9).

## Compatibility with the adjoint wall

The new repair applies to a specified generated point endpoint. The [first-wall construction](adjoint-wall-production.md#the-exact-new-centre) can instead create an $M_1$-null curve $C$ with $K_{T_1}\cdot C\ge0$. This gives a concrete test for a later point repair.

Suppose a later point contraction has exceptional surface $E$ meeting such a curve $C$, with $C$ not contained in $E$, and $M_1=f^*M_0$. Then $f(C)$ is a curve through the singular point, and

$$
M_0\cdot f(C)=0.
\tag{22}
$$

If $M_0$ is generated, its morphism contracts this curve. The finite-fibre hypothesis at the repaired point fails. In particular, an attached null curve cannot be ignored merely because the local singularity is E3, E4, or E5.

The [primitive midpoint obstruction](primitive-adjoint-production.md#a-repair-must-discard-an-original-canonical-plane) and the [overlapping-refinement obstruction](overlapping-centre-production.md#an-arbitrary-smooth-dominating-refinement) likewise remain outside the automatic scope of (18). Their generated divisors do not already furnish the isolated source contraction required here.

## Remaining production gap

The proved gain is an integral positive-charge repair with no generation requirement on $2N_0$, together with an actual source-generated sector supplying descent, finite fibres, and positive cube. For disjoint point fibres, a generated point ideal supplies every simultaneous positivity condition except the stated nef target adjoint and the comparison with the old minimum.

The unresolved step is producing this unscaled system and its isolated or point-ideal endpoint from every remaining adjoint-wall candidate. Additional null curves through a selected point, overlapping exceptional support, and a target adjoint that is not yet nef retain their separate roles. No unrestricted decrease of the adjoint minimum, and no general Hodge bound, is asserted.
