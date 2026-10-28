# Absorbing a canonical defect by the branch contraction

Date: 2026-10-28. Status: new conditional contraction and boundedness criterion with complete proof below, pending separate mathematical review. The criterion uses a finite set of branch-ring generators on the original source. If their compulsory vanishing absorbs the pluricanonical correction, the branch adjoint model has canonical normalization in the unchanged normal-closure field. A nef branch divisor supplies a precise obstruction to this repair.

## Result

Let $X$ be a smooth connected complex projective variety with $K_X\simeq\mathcal O_X$, put $F=\mathbf C(X)$, and let $L/F$ be a finite Galois extension with group $H$ and degree $d$. Let

$$
q:Z=\operatorname{Norm}_L(X)\longrightarrow X,
\qquad
\Delta=\sum_D\left(1-\frac1{r_D}\right)D
\tag{1}
$$

be its finite normalization and branch boundary. Assume that $\Delta$ is big. Let $Y$ be a smooth equivariant resolution of $Z$. The [pluricanonical ideal](branch-pluricanonical-ideal.md#exact-ideal) satisfies, for $d\mid m$,

$$
H^0(Y,mK_Y)^H
=H^0\!\left(X,\mathcal O_X(m\Delta)\otimes\mathcal I_m\right),
\tag{2}
$$

and

$$
g\in\mathcal I_m
\quad\Longleftrightarrow\quad
v(g)\ge m\left(\frac1{r(v)}-A_{X,\Delta}(v)\right)
\quad\text{for every divisorial }v.
\tag{3}
$$

Choose a positive integer $N$ divisible by $d$ such that $N\Delta$ is integral and the section ring

$$
R(X,N\Delta)=\bigoplus_{k\ge0}H^0(X,kN\Delta)
$$

is generated in degree one. Also take $N$ divisible enough that the corresponding ample divisor $N\Delta_T$ on the model $T$ constructed below is Cartier and globally generated. Such an $N$ exists by that construction. Let $\mathfrak b_N$ be the base ideal of the complete linear system $|N\Delta|$.

**Theorem.** The variety

$$
T=\operatorname{Proj}R(X,\Delta)
\tag{4}
$$

is a normal projective birational contraction of $X$, has canonical singularities, and has Cartier canonical divisor equal to zero. Write $\Delta_T$ for the strict pushforward of $\Delta$. The following are equivalent:

* The finite normalization $Z_T=\operatorname{Norm}_L(T)$ is canonical.
* The invariant canonical ring of $L$ agrees with $R(X,\Delta)$ after taking the $N$th Veronese.
* The single coherent-ideal containment

$$
\boxed{\mathfrak b_N\subseteq\mathcal I_N}
\tag{5}
$$

holds on the original smooth source.

When they hold,

$$
\boxed{Z_T=Y_{\rm can},\qquad T=Y_{\rm can}/H,}
\tag{6}
$$

where $Y_{\rm can}$ is the canonical model of $L$. Thus (5) constructs a projective source model on which the normalization is canonical. It permits the original $Z$ to be non-klt.

For a strict Calabi–Yau threefold, if $L/K$ is the actual normal closure of $F/K$, $[F:K]\le M$, and $K$ has a rationally connected projective model, condition (5) gives a uniform source Hodge bound and a uniform normal-closure canonical-volume bound depending only on $M$.

No uniform bound for the generator degree $N$ is asserted or required for this conditional boundedness conclusion.

## Construction of the projective source model

Choose a sufficiently small positive rational number $\epsilon$ for which $(X,\epsilon\Delta)$ is klt. This is possible even if $(X,\Delta)$ is non-klt. Its adjoint is

$$
K_X+\epsilon\Delta=\epsilon\Delta,
$$

which is big. Apply the supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and *Log abundance in characteristic zero*, the same date, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), both at source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. Their ordinary effective-boundary hypotheses hold for $(X,\epsilon\Delta)$.

They produce a nonextracting good minimal model followed by the birational semiample contraction of its big adjoint. This proves finite generation of the branch section ring and constructs (4). Rescaling $\epsilon$ changes only the Veronese convention, so $T$ is the branch ample model. A sufficiently divisible Veronese is generated in degree one, giving $N$ as above.

Every prime divisor on $T$ is represented on $X$. Fix a nowhere-zero volume form $\Omega_X$. Its order at each such prime is zero, so its canonical Weil divisor on $T$ is exactly zero and Cartier. On a common resolution the form remains regular because it comes from smooth $X$. Consequently

$$
A_T(v)=A_X(v)\ge1
\tag{7}
$$

for every divisorial valuation. Thus $T$ is canonical with $K_T=0$. This is the source-trace argument of [the canonical-normalization theorem](cubic-residual-bound.md#a-nonextracting-calabiyau-model), applied before making any assumption on $Z_T$.

The ample adjoint on $T$ is $\epsilon\Delta_T$. In particular, $\Delta_T$ is ample and $\mathbf Q$-Cartier. Every divisorial inertia index on $T$ is unchanged from its represented divisor on $X$, so $\Delta_T$ is the actual branch boundary of $Z_T\to T$ and

$$
K_{Z_T}=q_T^*\Delta_T.
\tag{8}
$$

## A finite section certificate

An inclusion of a base ideal has a direct meaning. After trivializing $\mathcal O_X(N\Delta)$ locally, the ideal $\mathfrak b_N$ is generated by the local representatives of the global sections in $H^0(X,N\Delta)$. Hence (5) says exactly that every section in this finite-dimensional space satisfies the extension conditions in (2).

The ideals are multiplicative in divisible degrees:

$$
\mathcal I_N^k\subseteq\mathcal I_{kN}.
\tag{9}
$$

If (5) holds, every product of degree-one generators belongs to the corrected section space in degree $k$. Since $R(X,N\Delta)$ is generated in degree one, it follows that

$$
H^0(X,kN\Delta)
=H^0\!\left(X,\mathcal O_X(kN\Delta)\otimes\mathcal I_{kN}\right)
=H^0(Y,kNK_Y)^H
\tag{10}
$$

for every $k\ge0$. The reverse inclusion already follows from (2). Conversely, equality in degree one gives (5). This proves the equivalence between the ring statement and the ideal criterion.

The test is finite once a finite presentation of the branch section ring is given. One may use any homogeneous generating set with degrees divisible by $d$, without first choosing a degree-one Veronese: verify each generator against its corresponding $\mathcal I_m$. Equivalently, pull the finitely many rational pluriforms to one fixed smooth resolution of the original normalization and check that none has a pole. Only finitely many divisor orders occur. The new normalization $Z_T$ need not be constructed or assumed canonical to perform this certificate.

## Why the certificate produces canonical normalization

The [branch-support theorem](orbifold-tensor-descent.md#branch-theorem) gives $\kappa(L)=\kappa(X,\Delta)=\dim X$, so $L$ has a canonical model $Y_{\rm can}$. The group $H$ acts on its canonical ring and therefore on $Y_{\rm can}$. Taking the quotient corresponds to taking the invariant graded ring. Under (10),

$$
Y_{\rm can}/H=\operatorname{Proj}R(X,\Delta)=T.
\tag{11}
$$

The quotient morphism is finite, its source is normal, and its function field is $L$. Uniqueness of finite normalization proves (6), so $Z_T$ is canonical.

Conversely, suppose $Z_T$ is canonical. Its canonical divisor (8) is ample. Therefore $Z_T$ is the canonical model of $L$. Projection formula with the natural pullback linearization gives, in every sufficiently divisible degree,

$$
H^0(Z_T,mK_{Z_T})^H
=H^0(T,m\Delta_T)
=H^0(X,m\Delta).
\tag{12}
$$

Canonicality identifies the left side with the invariant canonical ring of a smooth model of $L$. This proves the converse ring statement and hence the equivalence in the theorem.

The argument establishes canonicality through an identification with the canonical model. It makes no inference from klt singularities of a possibly non-Gorenstein normalization.

## The fixed part required at each valuation

Take a smooth common resolution

$$
p:W\longrightarrow X,\qquad a:W\longrightarrow T
$$

which also resolves the base ideal. The adjoint minimal-model comparison gives

$$
\boxed{p^*\Delta=a^*\Delta_T+E,
\qquad E\ge0\text{ and }E\text{ is }a\text{-exceptional}.}
\tag{13}
$$

Increase $N$ if necessary so that $N\Delta_T$ is globally generated and the chosen Veronese is generated in degree one. Equality of branch section rings makes the fixed part of $|p^*(N\Delta)|$ exactly $NE$. Thus

$$
\mathfrak b_N\mathcal O_W=\mathcal O_W(-NE).
\tag{14}
$$

For any divisorial valuation, (3), (5), and (14) identify the required inequality:

$$
\boxed{
v(E)\ge\frac1{r(v)}-A_{X,\Delta}(v).
}
\tag{15}
$$

Only positive right sides impose a condition. Moreover, (7) and (13) give

$$
A_{T,\Delta_T}(v)=A_{X,\Delta}(v)+v(E).
\tag{16}
$$

Thus (15) is the exact amount of discrepancy improvement needed to make every lifted exceptional log discrepancy at least one.

There is also a finite divisor version. On a smooth common resolution $V$ of $Z$ and $Z_T$ dominating $W$, write $b:V\to Z$, $c:V\to Z_T$, and $j:V\to W$. Then

$$
K_V-c^*K_{Z_T}
=K_V-b^*K_Z+j^*E.
\tag{17}
$$

It suffices to compare $j^*E$ with the negative coefficients of $K_V-b^*K_Z$ on this fixed resolution. If it dominates their negative part, the right side of (17) is effective and $Z_T$ is canonical. This is equivalent to the full valuative condition once the common resolution is fixed.

The full base ideal matters in (14). A divisor can have no fixed component on $X$ while its linear series has compulsory orders at valuations over a curve or a point. Conversely, merely containing the support of $\mathcal I_N$ in the base locus is insufficient: the required orders are those in (15).

## The cubic form and a nef obstruction

For a non-Galois cubic map, $d=2$ and $\Delta=B/2$, where $B$ is the reduced source branch divisor. The weighted-branch MMP is exactly a $B$-MMP, since the divisors differ by a positive scalar. Choose $k$ for which $R(X,kB)$ is generated in degree one. The certificate becomes

$$
\boxed{\mathfrak b(|kB|)\subseteq\mathcal I_{2k}.}
\tag{18}
$$

Its valuation form is

$$
\boxed{
v\bigl(\mathfrak b(|kB|)\bigr)
\ge k\left(v(B)-2A_X(v)+\frac2{r(v)}\right).
}
\tag{19}
$$

At a non-klt witness $v(B)\ge2A_X(v)$, this demands a positive compulsory base order, at least $2k/r(v)$. The condition therefore asks for more than contraction of the set-theoretic center.

**Nef obstruction.** If $\Delta$ is big and nef, its sufficiently divisible multiples are generated by the accepted log abundance theorem applied to $(X,\epsilon\Delta)$. Hence $\mathfrak b_N=\mathcal O_X$ and $E=0$. In this case (5) holds exactly when $\mathcal I_N=\mathcal O_X$, equivalently when the original $Z$ was already canonical. The semiample branch contraction cannot repair a pre-existing noncanonical normalization.

More generally, a noncanonical center meeting the open set where $\mathfrak b_N=\mathcal O_X$ prevents (5). A repair by this particular branch adjoint model must obtain its discrepancy improvement from the actual asymptotic base orders. The existence of a projective contraction alone does not supply those orders.

## Uniform consequence and remaining task

In the threefold normal-closure setting, condition (5) constructs a canonical model $Y_{\rm can}$ whose source-stabilizer quotient $T$ is a nonextracting canonical $K$-trivial model of smooth $X$. This is exactly the input at equation (9) of [the canonical-normalization boundedness proof](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer). From that stage onward its argument applies without requiring canonical normalization over the original $X$.

For clarity, the next step forms $Q=Y_{\rm can}/G$, whose field is the prescribed rationally connected $K$. The finite map $T\to Q$ has degree $e\le M$. Its effective norm boundary is $1/M$-lc, its positive coefficients are at least $1/M$, and its log canonical divisor is torsion with bounded index. The bounded rationally connected pair theorem then gives a bounded target model. All prime divisors of the corresponding normalization in $F$ are represented on $X$, so an ample divisor on that bounded target transfers to an integral big movable divisor of bounded volume on $X$. The inherited movable-volume theorem bounds the source Hodge sum. The same bounded branch support gives the normal-closure canonical-volume bound, as in the linked proof.

A separate construction of a proper smooth Moishezon model, bimeromorphic to $X$ and isomorphic to it in codimension one, with canonical normalization can supply (5): codimension-one comparison identifies its global branch section ring with $R(X,\Delta)$, and canonical extension on its normalization gives the required invariant-ring equality. The criterion here then provides a projective contraction certificate; it does not assume a projective small model in advance.

What remains is production of the containment (5), or a different source or lower-field modification when it fails. The criterion is not automatic for a degree-minimal map. In particular, the nef obstruction leaves all noncanonical big nef branch pairs outside this repair. Neither the finite generation theorem nor the mere existence of the branch MMP controls the gap in (15). The unrestricted Hodge-number bound remains unresolved.
