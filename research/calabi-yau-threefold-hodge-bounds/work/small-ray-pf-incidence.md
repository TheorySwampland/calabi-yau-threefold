# Small-ray incidence and the Perron–Frobenius block

Date: 2026-10-14. Status: new deduction, pending independent review. The result controls the number of Perron–Frobenius blocks obstructed by small rays by the numerical rank of those rays. It does not bound the size of a block or the number of exceptional primes incident to one small ray.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with rational polyhedral Mori cone, every extremal ray of which defines a primitive divisorial or small contraction. Let $D$ be a nonzero rational nef nonbig divisor. Choose distinct exceptional primes $E_1,\ldots,E_p$ of divisorial contractions, with rational positive ray generators $f_1,\ldots,f_p$, such that

$$
D|_{E_i}\equiv0.
\tag{1}
$$

Assume that each $E_i$ supports only one divisorial extremal ray globally. Put

$$
M_{ij}=f_iE_j.
\tag{2}
$$

This matrix has negative diagonal and nonnegative off-diagonal entries. Its irreducible diagonal blocks are the strongly connected components of the directed graph with arrow $i\to j$ when $M_{ij}>0$ and $i\ne j$.

For any collection of distinct blocks $B$, choose a divisor

$$
A_B=\sum_{i\in B}a_iE_i,\qquad a_i>0,
\tag{3}
$$

and suppose that some small extremal ray $S_B$ has $A_BS_B<0$. Then the chosen rays $S_B$ are linearly independent and annihilate $D$. Consequently

$$
\boxed{\#\{\text{obstructed blocks}\}
\le t_D:=\dim\operatorname{span}\{S:\ S\text{ is small},\ DS=0\}.}
\tag{4}
$$

If $X$ has no proper algebraic fibration, at most $t_D$ irreducible blocks of $M$ have nonnegative Perron spectral abscissa.

The latter statement applies in particular to the active-prime matrix used in [the nonbig-face argument](chern-null-paired-elimination.md#a-nonbig-face-requires-a-repeated-prime), once repeated exceptional primes have been excluded from that matrix. Property (1) is the Chern-localization input there; the present incidence argument does not require a new Chern estimate.

## One additional extremal ray

For a primitive type-III exceptional prime $E$, its ambient curve cone is a two-dimensional angle

$$
\overline{\operatorname{NE}}(X,E)
=\mathbb R_{\ge0}f_E+\mathbb R_{\ge0}u_E,
\tag{5}
$$

with $f_E$ spanning the divisorial ray. For type II this cone is the single contracted ray. These statements are [Nikulin, Lemma 1.2.3, printed p. 6](https://arxiv.org/pdf/alg-geom/9401010v2#page=6); his types (I) and (II) mean the present types II and III.

An ambient extremal ray contained in the angle (5) must be one of its edges. Therefore a type-III exceptional prime contains curves of at most one small extremal ray. A type-II prime contains none; a prime supporting two divisorial rays also contains none.

If $ES<0$ for a small ray $S$, every curve in $S$ is contained in $E$. Hence $S=\mathbb R_{\ge0}u_E$ and

$$
E f_E<0,\qquad ES<0.
$$

It follows that $-E|_E$ is ample. To see the required uniform positivity, fix an ample $H$ on $X$ and choose $\varepsilon>0$ smaller than both ratios $-Ef_E/Hf_E$ and $-ES/HS$. Then $(-E-\varepsilon H)|_E$ is nef by (5), while $H|_E$ is ample.

Adjunction gives $K_E=E|_E$, so $E$ is an integral Gorenstein del Pezzo surface, possibly nonnormal, and

$$
E^3=(-K_E)^2>0.
\tag{6}
$$

Thus only a type-III prime of positive cube can have negative intersection with a small extremal ray. This conclusion does not assert a classification of the possible del Pezzo surfaces.

## The incoming arrow

Suppose $ES<0$, and let $T\ne E$ be another divisorial exceptional prime meeting $E$. Their intersection is a nonzero effective curve on $E$, so ampleness of $-E|_E$ gives

$$
E^2T<0.
\tag{7}
$$

The prime $T$ cannot be type II. Otherwise the intersection curve would belong both to its divisorial ray and to (5), whose only ambient extremal edges are the divisorial ray of $E$ and the small ray $S$.

Thus $T$ is type III. If its contracted fibre class $f_T$ had $f_TE=0$, the relative numerical exact sequence would make $E$ a numerical pullback from the target of the contraction of $T$. Its restriction to $T$ would then come numerically from the centre curve, giving $TE^2=0$, contrary to (7). Equivalently, the rank-two formula for $q_T$ in [type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md#factorization-without-normality) gives the same vanishing when $f_TE=0$.

Since distinct exceptional primes have nonnegative fibre intersection, this proves

$$
\boxed{T\cap E\ne\varnothing\quad\Longrightarrow\quad f_TE>0.}
\tag{8}
$$

In the directed graph, every prime meeting $E$ has an arrow into $E$.

Moreover $E$ is disjoint from every prime $P$ supporting two divisorial rays. Indeed $E$ has nonnegative intersection with both ruling rays of $P$, since $E\ne P$. Those rays generate the ambient curve cone of $P$, so $E|_P$ is nef and $E^2P\ge0$. This contradicts (7) if $P$ meets $E$. Thus every exceptional prime meeting a small-negative $E$ is itself a globally unique type-III prime.

In particular, if $E_iS<0$ and $E_jS<0$, both primes contain every curve in $S$ and (8) applies in both directions. All selected primes negative on a fixed small ray therefore lie in one irreducible block. A single small ray cannot obstruct two different blocks.

## Triangular separation

For each obstructed block $B$, choose $S_B$ with $A_BS_B<0$. Some $E_{i(B)}$ in its support satisfies $E_{i(B)}S_B<0$. By (1), a curve in $S_B$ lies in a $D$-trivial prime, so $DS_B=0$.

Consider the square matrix indexed by the chosen blocks,

$$
N_{BC}=S_BA_C.
\tag{9}
$$

Its diagonal is negative. If $C\ne B$, none of the primes in $C$ can have negative intersection with $S_B$, since all such primes belong to $B$. Hence $N_{BC}\ge0$.

If $N_{BC}>0$, at least one prime $T$ in $C$ has $S_BT>0$. A curve in $S_B$ is contained in $E_{i(B)}$ and meets $T$, so $T\cap E_{i(B)}\ne\varnothing$. Equation (8) supplies an arrow from $T$ to $E_{i(B)}$. Thus the condensation graph has an arrow

$$
C\longrightarrow B.
\tag{10}
$$

The condensation graph is acyclic. Ordering its vertices topologically makes $N$ triangular, with nonzero diagonal. It is therefore invertible. A linear relation among the $S_B$, evaluated on all the $A_C$, must have every coefficient zero. This proves (4).

## Perron–Frobenius consequence

Let $B$ be an irreducible block whose Perron spectral abscissa is nonnegative. Perron–Frobenius gives a strictly positive real vector $v$ with $M_Bv\ge0$. Since $M_B$ is rational, a strictly positive rational vector satisfying the same inequalities exists: intersect the rational feasible cone with a sufficiently small rational positive lower bound on every coordinate and a rational normalization.

Choose $A_B$ from these coefficients. It is nonnegative on the divisorial rays indexed by $B$. It is nonnegative on every other divisorial extremal ray as well: the exceptional primes in its support are globally unique, so a general curve of any other divisorial ray is not contained in that support.

If every small ray also had nonnegative intersection with $A_B$, rational polyhedrality and the assumed list of contraction types would make $A_B$ nef. Equation (1) gives $DA_BH=0$ for an ample $H$.

This nef $A_B$ cannot be big. Indeed, if $A_B\equiv\varepsilon H+F$ with $\varepsilon>0$ and $F$ effective, then

$$
DA_BH=\varepsilon DH^2+DFH>0,
$$

because $D,H$ are nef and $DH^2>0$. Thus $A_B$ would be a nonzero effective rational nef nonbig divisor. Threefold log abundance makes it semiample, producing a proper fibration, contrary to the hypothesis.

Every block of nonnegative spectral abscissa consequently has an obstructing small ray. Applying the triangular-separation theorem proves that there are at most $t_D$ such blocks.

## Limit

The conclusion counts irreducible blocks, not vertices. One small ray may be negative on several exceptional primes in the same block. The local Atiyah model already permits arbitrarily many distinct negative smooth surface germs through its exceptional curve, so the normal bundle alone cannot bound that incidence. Compactness and the global primitive type-III condition would require an additional argument. No uniform bound for the number of primes in one obstructed block is proved here.
