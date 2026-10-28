# Covering curve production and incidence order

Date: 2026-10-28. Status: conditional general deductions with complete derivations below, pending separate mathematical review. No universal covering-family production theorem is established. The strongest consequence is a uniform Hodge bound for every threefold in the task's class admitting a rational fibration with hyperelliptic generic curve, with no genus bound required.

Throughout,

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\qquad \dim X=3,
$$

and $X$ is smooth, connected, complex and projective. Simple connectedness is not assumed. A rational fibration means a dominant rational map with geometrically connected generic fibre, after Stein factorization. Its generic curve is considered on its smooth projective model over the base function field.

## Result

The following statements hold for the full class specified above.

* A rational fibration with genus-one generic curve places $X$ in the uniformly Hodge-bounded fibred sector. This is the curve case of [horizontal-extraction-tolerance.md](horizontal-extraction-tolerance.md) and [horizontal-surface-production.md](horizontal-surface-production.md).
* A rational fibration with geometrically hyperelliptic generic curve of genus at least two produces a degree-two Galois rational map from $X$ to a smooth rationally connected threefold. The [normal-closure theorem](non-general-type-normal-closure.md) therefore gives a uniform Hodge bound independent of the curve genus.
* More generally, a rational fibration with generic curve of genus $g\ge2$ gives a map to a rational threefold of degree at most $2g-2$. One particular canonical pencil has exactly that degree and an explicit extraction support of the form

    $$
    E_{B\times\mathbf P^1}=B\times\{\infty\}+\operatorname{pr}_B^*D_B,
    \tag{1}
    $$

    where $B$ is a smooth rational surface and $D_B$ is a reduced effective divisor on $B$. No bound on the size or bigness of $D_B$ is obtained.
* If the geometric gonality of the generic curve is a fixed prime $p$, there is a rational map to a rationally connected threefold of degree at most

    $$
    M_p=\max\{p,\,2(p-1)^2-2\}.
    \tag{2}
    $$

    In particular, a rational trigonal fibration gives degree at most six, regardless of its genus. For $p>2$, this statement gives no control of the normal closure or intrinsic extraction dimension.

These are production statements from an actual rational quotient of $X$. An arbitrary covering family supplies a correspondence whose evaluation map can have degree greater than one. That distinction is a separate obstacle, even when the curves have uniformly bounded gonality or genus.

## Incidence order

After restricting a covering curve family to a sufficiently small-dimensional parameter space, normalizing and resolving, its data have the shape

$$
\mathcal C\xrightarrow{q}X,
\qquad p:\mathcal C\longrightarrow T,
\qquad \dim T=2,
\qquad a:=\deg q\ge1.
\tag{3}
$$

The number $a$ is the incidence order: a general point of $X$ lies on $a$ family members, counted on the generically finite evaluation map. Choosing a low-degree pencil on the generic curve, possibly after a finite base extension, gives a second generically finite rational map

$$
\mathcal C\dashrightarrow T\times\mathbf P^1.
\tag{4}
$$

The function-field diagram is

$$
\mathbf C(X)\ \subset\ \mathbf C(\mathcal C)
\ \supset\ \mathbf C(T)(t).
\tag{5}
$$

Neither field inclusion in (5) reverses. In particular, (4) descends to $X$ precisely when its coordinate field is contained in $\mathbf C(X)$; geometrically, it must be constant on general $q$-fibres. Gonality of the curves does not impose that condition. The base coordinates already fail to descend when distinct family members through a general point have distinct parameters.

For two dominant generically finite maps from a common incidence space to $X$ and a threefold $S$, of degrees $a$ and $d$ respectively, the full cycle trace automatically defines a generically finite map $X\dashrightarrow Z\subset\operatorname{Sym}^a(S)$ whose degree $\delta$ divides $d$, by the [exact trace-factorization theorem](covering-correspondence-descent.md#full-cycle-trace-factorization). Thus the full trace field has transcendence degree three. What remains missing is rational connectedness of the trace image $Z$ and descent of the fibrewise correspondence to an appropriate rational quotient; these do not follow from the degree factorization.

The standard inequalities

$$
\operatorname{cov.gon}(X)\le\operatorname{conn.gon}(X)
\le\operatorname{irr}(X)
$$

therefore point in the wrong direction for deriving an upper bound on irrationality from an upper bound on covering gonality. The definitions and inequalities are [Bastianelli–De Poi–Ein–Lazarsfeld–Ullery, *Measures of irrationality for hypersurfaces of large degree*, introduction, equation (1)](https://www.math.stonybrook.edu/~roblaz/Reprints/BDELU.Compositio.pdf). Their canonical-positivity method supplies lower bounds; it does not supply an order-one covering family for arbitrary $K$-trivial threefolds.

If $a=1$, the evaluation map is birational and (3) gives a rational fibration of $X$. The rest of this note identifies what can then be proved.

## Generic curve and base

Resolve a rational fibration into

$$
W\xrightarrow{u}X,
\qquad f:W\longrightarrow B,
\qquad f_*\mathcal O_W=\mathcal O_B,
\tag{6}
$$

where $W$ and $B$ are smooth projective and $\dim B=2$. Write $k=\mathbf C(B)$ and let $C=W_\eta$ be the smooth projective generic curve. A genus-zero generic curve would make $X$ uniruled, contrary to $K_X\simeq\mathcal O_X$. Hence $g(C)\ge1$.

If $g(C)\ge2$, then $B$ is rational. Indeed, [Cao, *Kodaira dimension of algebraic fiber spaces over surfaces*, Theorem 1.1 (= Theorem 3.1)](https://content.algebraicgeometry.nl/2018-6/2018-6-020.pdf), applied with boundary zero, gives

$$
0=\kappa(W)\ge\kappa(C)+\kappa(B)=1+\kappa(B).
\tag{7}
$$

Thus $\kappa(B)=-\infty$. Pullback of holomorphic one-forms along (6) is injective, so $q(B)\le q(W)=q(X)=0$. A smooth projective complex surface of Kodaira dimension minus infinity is birationally ruled; its ruling base has genus $q(B)=0$. Therefore $B$ is rational. This argument does not require the stronger hypotheses on finite covers occurring in some definitions of a Calabi–Yau manifold.

## Genus-one branch

Fix a nowhere-zero three-form on $X$. Its pullback gives the exact effective canonical divisor

$$
K_W=\sum_i a_iE_i,
\qquad a_i\in\mathbf Z_{>0},
\tag{8}
$$

where the $E_i$ are the prime divisors exceptional for $u$. On the generic curve,

$$
K_C=\left.\sum_i a_iE_i\right|_C.
\tag{9}
$$

If $g(C)=1$, the degree of the left-hand side is zero. Every horizontal $E_i$ would meet $C$ in an effective divisor of positive degree. Thus every $E_i$ is vertical over $B$.

For a very ample divisor $H$ on $B$, the movable trace $D=u_*f^*H$ on $X$ has $\kappa(X,D)=2$: base sections give the lower bound; every horizontal prime on $W$ is represented on $X$, so a rational function representing a section of $mD$ is regular on the complete generic curve and belongs to $k$, giving the upper bound. The supplied directed MMP and abundance results turn $D$ into a semiample divisor after smooth Calabi–Yau flops. The detailed section-field and MMP argument is already recorded in [horizontal-extraction-tolerance.md](horizontal-extraction-tolerance.md#proof-of-the-trace-bound).

The fibred boundedness theorem used in this unit then bounds the Hodge numbers. No bound on a multisection degree and no assertion that $B$ is rational are needed in this genus-one branch.

## Hyperelliptic branch

Suppose $g(C)\ge2$ and $C_{\bar k}$ is hyperelliptic. The hyperelliptic involution is unique, so every element of $\operatorname{Gal}(\bar k/k)$ preserves it. It descends to a $k$-automorphism $\iota$ of $C$. The quotient

$$
C\longrightarrow Q=C/\langle\iota\rangle
\tag{10}
$$

has degree two, and $Q$ is a smooth genus-zero curve over $k$. It may be a nonsplit conic; no rational point or selected $k$-rational $g^1_2$ is required.

Let $S$ be a smooth projective model of $\mathbf C(Q)$ spreading out (10) over $B$. After resolving its map to $B$, its geometric generic fibre is rational. Since $B$ is rational by (7), [Graber–Harris–Starr, *Families of rationally connected varieties*, Corollary 1.3](https://arxiv.org/pdf/math/0109220) implies that $S$ is rationally connected. The inclusion of fields gives

$$
X\dashrightarrow S,
\qquad [\mathbf C(X):\mathbf C(S)]=2,
\qquad \mathbf C(X)/\mathbf C(S)\text{ Galois}.
\tag{11}
$$

Its normal closure is $\mathbf C(X)$ itself and has Kodaira dimension zero. The [nonmaximal-normal-closure theorem](non-general-type-normal-closure.md#result), with $M=2$, therefore proves a uniform Hodge bound for the entire hyperelliptic-rational-fibration class. The bound does not depend on $g(C)$, the branch degree of (10), the incidence of the indeterminacy locus, or the initial base model.

This production mechanism has a structural restriction: it supplies a nontrivial element of $\operatorname{Bir}(X)$. A source with trivial birational automorphism group cannot admit such a rational fibration. No theorem producing one for every source is asserted.

## Canonical pencil and its extraction support

Now let $g=g(C)\ge2$ with no hyperellipticity assumption. Divide the pullback of the volume form of $X$ by a rational two-form of $B$, and restrict to $C$. This yields a nonzero canonical section $s_0\in H^0(C,K_C)$ with

$$
\operatorname{div}(s_0)
=\sum_{E_i\text{ horizontal}}a_i(E_i|_C),
\qquad
\sum_{E_i\text{ horizontal}}a_i d_i=2g-2,
\tag{12}
$$

where $d_i=\deg(E_i|_C)=[\mathbf C(E_i):k]$. Formula (12) follows directly from (8); vertical factors from the rational base form disappear at the generic point of $B$.

The canonical bundle of a smooth curve of genus at least two is basepoint-free. Since $k$ is infinite, one can choose $s_1\in H^0(C,K_C)$ that does not vanish at any closed point in the finite support of $\operatorname{div}(s_0)$. Indeed, nonvanishing at each such point excludes a proper $k$-linear subspace, and finitely many proper subspaces cannot cover $H^0(C,K_C)$. The ratio

$$
t=s_1/s_0
$$

defines a finite map $C\to\mathbf P^1_k$ whose pole divisor is exactly (12). Consequently,

$$
\phi=(f,t):X\dashrightarrow S:=B\times\mathbf P^1,
\qquad\deg\phi=2g-2.
\tag{13}
$$

Because $B$ is rational, $S$ is rational. Taking any other basepoint-free canonical pencil also gives the bound $\operatorname{irr}(X)\le2g-2$.

The distinguished choice (13) additionally determines all horizontal extraction images. A prime divisor of $S$ dominating $B$ corresponds to a closed point of $\mathbf P^1_k$. Its extensions to $\mathbf C(X)$ correspond to the points of the complete curve $C$ lying above it. Every such point is the restriction of a horizontal prime on $W$. The only horizontal primes of $W$ exceptional over $X$ are those in (12), and all their points map to infinity. Conversely, every point above infinity occurs in (12). Therefore infinity is the only horizontal extraction prime, and every sheet above it is exceptional over $X$.

Any additional resolution needed for the rational map $t$ is an isomorphism over the generic fibre: the canonical pencil has no base point there. Thus it introduces no further horizontal prime. Every remaining extraction prime on $S$ is vertical, hence equals $\operatorname{pr}_B^{-1}(G)$ for a prime curve $G\subset B$. This proves the exact support formula (1), for a finite reduced divisor $D_B$.

There is also an explicit norm coefficient. At infinity, the ramification index on the sheet defined by $E_i$ is $r_i=a_i$, its residue degree is $d_i$, and $A_X(E_i)=a_i+1$. The norm formula of [extraction-support-bound.md](extraction-support-bound.md#norm-divisor) gives

$$
\gamma_\infty
=1-\frac{\sum_i d_i(a_i+1)}{2g-2}
=-\frac{\sum_i d_i}{2g-2},
\qquad -1\le\gamma_\infty<0.
\tag{14}
$$

The pole count bounds the horizontal extraction complexity:

$$
\sum_i d_i\le2g-2,
\qquad \#\{E_i\text{ horizontal}}\le2g-2.
\tag{15}
$$

It places no bound on vertical extraction images, their number, or their divisor class on $B$.

The product structure makes the remaining Iitaka dimension exact. With the convention $\kappa(B,0)=0$, the Künneth formula gives

$$
H^0(S,mE_S)
\simeq H^0(B,mD_B)\otimes
H^0(\mathbf P^1,\mathcal O_{\mathbf P^1}(m)),
$$

and therefore

$$
\boxed{\kappa(S,E_S)=1+\kappa(B,D_B).}
\tag{16}
$$

If $D_B$ is not big, the [full extraction-support theorem](extraction-support-bound.md#result) yields a genuine fibration of a smooth flop model of $X$, with no genus bound needed for this positive-Iitaka-dimension conclusion. If $D_B$ is big, the current extraction criterion does not apply. Changing the product presentation or target may affect this displayed divisor; the intrinsic target minimum remains the invariant studied in [extraction-production.md](extraction-production.md). Formula (16) does not assert that this product target attains that minimum.

In particular, forcing horizontal extraction into one section is not enough. Proper pullback of that section on a graph may contain source-represented vertical divisors lying over curves of $B$; the generic-curve pole calculation does not eliminate those global inequalities.

## Descent of a unique gonal pencil

A geometric $g^1_d$ need not come with two sections defined over $k$. There is, however, a useful exact replacement when the pencil is unique up to automorphisms of its target.

**Lemma.** If $C_{\bar k}$ has a unique degree-$d$ map to $\mathbf P^1_{\bar k}$ up to target automorphisms, that map descends to a degree-$d$ morphism $C\to Q$ for a smooth genus-zero curve $Q/k$.

**Proof.** Uniqueness makes the corresponding rational subfield of $\bar k(C)$ Galois-stable. The induced descent datum on its smooth projective model $\mathbf P^1_{\bar k}$ gives a genus-zero $k$-curve $Q$, and the field inclusion descends. Degrees are unchanged after extending scalars to $\bar k$, so the descended map has degree $d$. The possible failure of $Q$ to split is precisely why a conic target is allowed. $\square$

For a rational fibration of $X$ with $g\ge2$, its base is rational by (7), and a model of $k(Q)$ is rationally connected by the same argument as in (10)–(11). Thus the lemma produces a degree-$d$ map from $X$ to an RC target without a bound on genus.

For completeness, prime gonality gives an elementary uniqueness range. Suppose the geometric gonality is the prime $p$ and two distinct degree-$p$ maps $t_1,t_2$ exist. Set

$$
F=\bar k(C),\qquad F_i=\bar k(t_i),\qquad F'=F_1F_2\subset F.
$$

The degree $[F:F']$ divides $p$. If it equals $p$, then $F'=F_1=F_2$ and the pencils are the same. Otherwise it equals one, so the product map

$$
C_{\bar k}\longrightarrow\mathbf P^1\times\mathbf P^1
$$

is birational onto a curve of bidegree $(p,p)$. The arithmetic genus of such a curve is $(p-1)^2$, and normalization cannot increase genus. Hence distinct pencils imply $g\le(p-1)^2$.

If $g>(p-1)^2$, uniqueness and descent give degree $p$ to an RC target. If $2\le g\le(p-1)^2$, the canonical construction gives degree $2g-2\le2(p-1)^2-2$. This proves (2). Hyperellipticity is stronger than just this degree estimate because the degree-two extension is automatically Galois; the analogous conclusion is not automatic for larger primes.

## Literature boundary and remaining production problem

[Lazić–Peternell, *Maps from K-trivial varieties and connectedness problems*, Theorem 6.6](https://ahl.centre-mersenne.org/item/10.5802/ahl.38.pdf) proves that a Calabi–Yau manifold in their sense covered by elliptic curves contains a uniruled divisor. Their Definition 2.2 requires vanishing of intermediate forms on every finite quasi-étale cover. The precise class in this task assumes vanishing on $X$ itself, so that stronger hypothesis must not be silently substituted. Their Theorem 6.12 produces an elliptic fibration under the additional absence of rational curves. Neither result uniformly bounds incidence order or supplies an order-one family on arbitrary $X$.

The useful distinction is now explicit:

| Available input | Consequence | Remaining condition |
| --- | --- | --- |
| An arbitrary low-gonality covering family | A low-degree correspondence from its incidence space | Descend the family data to $X$, or replace the correspondence by an actual map |
| An order-one genus-one family | A genuine fibred smooth flop model | No further degree condition |
| An order-one hyperelliptic family, genus at least two | A degree-two Galois map to an RC target and uniform Hodge boundedness | Produce this family; it forces a birational involution |
| An order-one family of bounded genus $g\ge2$ | Degree at most $2g-2$ to a rational target | Control intrinsic extraction dimension or the normal closure |
| An order-one family of fixed prime gonality | Bounded degree to an RC target, independent of genus | The same extraction or normal-closure condition when the prime exceeds two |
| The canonical pencil with nonbig $D_B$ in (1) | A genuine fibred smooth flop model | Produce nonbigness of the vertical base support |

No general theorem producing one of the sufficient rows for every strict projective Calabi–Yau threefold was obtained. The unresolved step is geometric production, not the choice of a pencil once an appropriate rational curve fibration is already present. The unrestricted Hodge-bound question remains unresolved.
