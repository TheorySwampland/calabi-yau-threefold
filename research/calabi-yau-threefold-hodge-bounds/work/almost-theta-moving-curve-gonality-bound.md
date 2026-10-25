# Almost-theta moving-curve gonality bound

Date: 2026-10-25. Status: a new complete curve argument, pending separate mathematical review. A bounded effective discrepancy from a theta characteristic still permits the defective Petri and shifted doubled-pencil argument. The line bundle need only give a birational morphism. The final extension permits discrepancy degree twenty-four and supplies the two additional near-high-Chern source rows.

## Result

Let $C$ be a smooth connected complex projective curve and let $A$ be a complete globally generated line bundle defining a birational morphism. Suppose

$$
h^0(A)=b+2,\qquad \deg A=3b+c,\qquad
K_C=2A+D_0,\qquad D_0\ge0,\qquad \deg D_0=2t,
\tag{1}
$$

where

$$
b\ge10000,\qquad 6\le c\le12,\qquad 0\le t\le5.
\tag{2}
$$

Then

$$
\boxed{\operatorname{gon}(C)\le299.}
\tag{3}
$$

In particular, very ampleness and the equality $K_C=2A$ are unnecessary. The proof uses the actual section spaces on $C$. Its numerical constants are deliberately coarse.

## The pencil and its residual

Put $g=g(C)=3b+c+t+1$, and choose a gonality pencil $E$. Write

$$
k=\deg E,\quad n=h^0(A-E),\quad
\epsilon=2n+k-2b-4,\quad
F=\operatorname{Fix}|A-E|,\quad f=\deg F,
$$

$$
B=A-E-F,\qquad R=n-1=b+1-\frac k2+\frac\epsilon2,
\qquad d=\deg B=3b+c-k-f.
\tag{4}
$$

We will show that $k\ge300$ is impossible.

First, $A$ does not compute the Clifford index $\operatorname{Cliff}(C)$. If it did, that index would be $b+c-2>2$. The degree bound for a Clifford-computing series in [Coppens–Martens, Theorem C and §3.2](https://www.numdam.org/item/CM_1991__78_2_193_0.pdf#page=3), as already used in the [free bounded-defect proof](free-bounded-defect-quadratic-quotient-bound.md#pencil-and-residual-image), would give

$$
3b+c\le2(b+c),
$$

contrary to $b>c$. Here $h^1(A)=h^0(A)+t\ge2$ and $\deg A\le g-1$, so the degree-side hypothesis holds. The gonality–Clifford inequality gives

$$
k-3\le\operatorname{Cliff}(C)\le b+c-3,
\qquad k\le b+c.
\tag{5}
$$

The pencil trick now has a bounded correction. Put $n'=h^0(A+D_0-E)$ and $u=n'-n$. Adding $D_0$ gives $0\le u\le2t$. The multiplication by the two pencil sections has image dimension $2(b+2)-n$, while Riemann–Roch gives $h^0(A+E)=k-t+n'$. Hence

$$
\epsilon\ge t-u\ge-t,\qquad
n\ge\frac{b-c-t+4}{2}>2.
\tag{6}
$$

Thus $B$ exists and is globally generated. Its residual $K_C-B=A+D_0+E+F$ has at least $h^0(A)$ sections, so $B$ contributes to the Clifford index. Combining its Clifford value with (5) gives

$$
k+f+\epsilon\le b+c+1,
\qquad d\ge2b-1+\epsilon,
\qquad d-2R\ge k-3.
\tag{7}
$$

## Residual birationality

Let $\delta$ be the generic degree of the morphism defined by $|B|$, and let $\gamma$ be the genus of its normalized image. Equations (2), (5), and (6) give

$$
d-5(R-1)
\le-\frac b2+\frac{5c}{2}+\frac{5t}{2}<0.
\tag{8}
$$

Nondegeneracy therefore gives $\delta\le4$. If $\delta>1$, the ordinary Castelnuovo bound for the image and the Brill–Noether existence bound on its normalization give

$$
k\le\delta\left\lfloor\frac{\gamma+3}{2}\right\rfloor.
\tag{9}
$$

These are the same primary curve inputs recorded in the [doubled-pencil theorem](endpoint-theta-double-pencil-section-bound.md#double-pencil-theorem). The Castelnuovo quotient is one for $\delta=3,4$, and one or two for $\delta=2$: in addition to (8), $d-6R\le-b+3c+3t-6<0$.

For $\delta=3$, the bound $\gamma\le d/3-R$ and (9) give

$$
3k+2f+3\epsilon\le2c+12,
\qquad k\le17.
\tag{10}
$$

For $\delta=4$, the same computation gives

$$
k\le-b+c+8-f-2\epsilon<0.
\tag{11}
$$

For $\delta=2$ with Castelnuovo quotient two,

$$
\gamma\le d-3R+1,
\qquad k\le2c+2-2f-3\epsilon\le41.
\tag{12}
$$

All contradict $k\ge300$. In the remaining double-cover case,

$$
\gamma\le\frac{b+c-2-f-\epsilon}{2}.
\tag{13}
$$

Let $\pi:C\to C_0$ be this double cover. Every gonality map factors through $\pi$. Otherwise, because the covering degree is prime, the product of the two maps is birational, and Castelnuovo–Severi would give

$$
g\le2\gamma+k-1
\le2b+2c+t-3<3b+c+t+1=g.
\tag{14}
$$

Thus $E=\pi^*E_0$. Since also $B$ is pulled back from its image, $A=\pi^*L_0+F$ for a line bundle of degree $(3b+c-f)/2$ on $C_0$. Saturate $L_0\hookrightarrow\pi_*A$ to a line subbundle. The rank-two bundle $\pi_*A$ has degree $2\gamma-2-t$, because $\chi(A)=-t$. Its quotient has degree at most

$$
2\gamma-2-t-\deg L_0
\le-\frac b2+\frac c2-4-\frac f2-\epsilon-t<0.
\tag{15}
$$

All sections of $A$ therefore come from the saturated line subbundle. Their ratios are constant on a general double fibre, so the morphism of $A$ factors through $\pi$. This contradicts birationality of $A$. Consequently $B$ is birational.

## Bounded residual correction

By (7), the ordinary Castelnuovo quotient for the birational residual image is at least two; by (8), it is at most four. Comparing its three possible genus bounds with $g=3b+c+t+1$ gives:

* Quotient two:

    $$
    k+4f+3\epsilon\le2c-2t-6,
    $$

    which forces $k\le2c+t-6\le23$ and is impossible.

* Quotient three:

    $$
    3(f+\epsilon)\le2c-t-4,
    \qquad f+\epsilon\le6.
    $$

* Quotient four: its bound is $4d-10R+6$. Using $k\le b+c+1-f-\epsilon$ from (7) gives

    $$
    5f+6\epsilon\le4c-t-4,
    \qquad 5(f+\epsilon)\le4c-4,
    \qquad f+\epsilon\le8.
    $$

Together with (6), these give the uniform bounds

$$
\boxed{-5\le\epsilon\le8,\qquad 0\le f\le13.}
\tag{16}
$$

## The actual defective Petri quotient

The image of $A$ is a nondegenerate birational curve in $\mathbf P^{b+1}$. Its general hyperplane section is in uniform, hence linear general position. Since $\deg A\ge2b+1$, the quadratic point Hilbert function is at least $2b+1$. Summing the first two coordinate Hilbert contributions gives

$$
\dim\operatorname{im}\bigl(\operatorname{Sym}^2H^0(A)\to H^0(2A)\bigr)
\ge3b+3.
$$

Multiplication by the fixed section of $D_0$ embeds this image into $H^0(K_C)$. Its canonical cokernel has dimension

$$
\delta_K\le g-(3b+3)=c+t-2\le15.
\tag{17}
$$

Choose generators $u,v$ of $H^0(E)$, and set

$$
a=h^0(A-2E),\qquad q=h^0(2E),\qquad
Q_A=\frac{H^0(A)}{uH^0(A-E)+vH^0(A-E)}.
$$

The pencil trick gives $h:=\dim Q_A=k-b-2-\epsilon+a$. The canonical pencil quotient has dimension $q-3$. Products involving the denominator of $Q_A$, followed by multiplication by the section of $D_0$, vanish in that canonical quotient. Thus the actual map $\operatorname{Sym}^2Q_A\to Q_K$ has cokernel dimension at most (17), and

$$
\boxed{q\le18+\binom{h+1}{2}.}
\tag{18}
$$

The birational residual image gives the opposite inequality. Its general point section has quadratic Hilbert function at least $2R-1$, so $h^0(2B)\ge3R$. Also $K_C-2B=2E+2F+D_0$, and adding $2F+D_0$ increases a section dimension by at most $2f+2t$. Riemann–Roch therefore gives

$$
h^0(2B)\le q+3b+c+t-2k,
\qquad
\boxed{q\ge\frac k2+\frac{3\epsilon}{2}+3-c-t\ge\frac k2-22.}
\tag{19}
$$

Suppose $k\ge b-100$, and put $j=k-b\in[-100,c]$. If $a\le1$, then $h\le j-1-\epsilon\le16$. If $a\ge2$, the series $A-2E$ contributes to the Clifford index. Equation (5) gives $2a\le c-3j+5$, hence

$$
h\le\frac{c+1-j}{2}-\epsilon\le61.5,
\qquad h\le61.
$$

Thus (18) gives $q\le18+\binom{62}{2}=1909$, whereas (19) gives $q\ge(b-100)/2-22\ge4928$. This proves the substantial gap

$$
\boxed{k\le b-101.}
\tag{20}
$$

## A further shifted doubled pencil

We next prove that (20), still under $k\ge300$, forces

$$
\boxed{q\le\left\lfloor\frac k2\right\rfloor-24.}
\tag{21}
$$

Suppose otherwise, and write $p\in\{0,1\}$ for the parity of $k$. Set

$$
R'=\left\lfloor\frac k2\right\rfloor-24\ge126,
\qquad c'=96+2p\le98<R'.
\tag{22}
$$

The morphism of $|2E|$, followed if necessary by a general projection of its image to $\mathbf P^{R'}$, has image degree $(4R'+c')/\delta$, where $1\le\delta\le4$. The projection preserves degree and normalization. The same ordinary Castelnuovo and gonality computations as in the [bounded-defect double-pencil theorem](bounded-defect-double-pencil-section-bound.md#the-doubled-pencil-is-birational-in-the-contradictory-range) give:

* If $\delta=2$, the normalized image has genus at most $R'+c'+1$, so $k\le R'+c'+4<2R'+c'/2=k$.
* If $\delta=3$, its genus is at most $(R'+c')/3$, so $k\le(R'+c'+9)/2<k$.
* If $\delta=4$, integrality forces $p=0$, and its genus is at most $24$, so $k\le54<300$.

Thus the resulting image $C'\subset\mathbf P^{R'}$ is birational to $C$ and has degree $4R'+c'$. For the second higher-Castelnuovo bound, the quotient is four, the remainder is $c'-5$, and the last correction is zero. [Petrakiev, formula (9) and Theorem 2.16(a)](https://arxiv.org/pdf/math/0604517#page=7) give

$$
\pi_2(4R'+c',R')=6R'+4c'-6
=3k+234+5p.
\tag{23}
$$

But (20) gives

$$
p_a(C')\ge g=3b+c+t+1\ge3k+c+t+304
>\pi_2(4R'+c',R').
\tag{24}
$$

The theorem has no upper degree restriction; its lower threshold $2R'+3$ holds. It puts $C'$ on an integral nondegenerate surface of degree at most $R'$.

Here is the needed extension of the accepted [low-sectional-genus ruling argument](endpoint-theta-low-sectional-genus-ruling.md#surface-theorem). A surface of degree $s\le R'$ has general hyperplane arithmetic genus at most one, and its reduced singular-curve locus has degree at most one. Thus the nondegenerate $C'$ lifts birationally to a resolution. After contracting hyperplane-null $(-1)$-curves, the same adjunction argument gives a ruled surface over a curve of genus at most one, with hyperplane degree one on each fibre. This step uses only $s\ge R'-1\ge125$, not an upper bound for $\deg C'$.

If the strict transform has degree $u\ge2$ over the ruling base, adjunction and Riemann–Hurwitz give $u\le\lfloor2\deg C'/s\rfloor$. Consequently

$$
u\le\left\lfloor8+\frac{204}{R'-1}\right\rfloor\le9,
\qquad \operatorname{gon}(C)\le2u\le18.
\tag{25}
$$

Degree zero over the base contradicts nondegeneracy, and degree one already gives gonality at most two. Thus all cases contradict $k\ge300$, proving (21). The argument includes nonnormal surfaces, by the singular-locus and resolution mechanism of the cited ruling note.

## The residual quadratic hull

Return to the complete birational residual image $C_B\subset\mathbf P^R$. Its ambient $R+1$ sections exhaust $H^0(C,B)$, so it is linearly normal. For a general hyperplane point section $\Gamma$, restriction of quadrics therefore gives

$$
h_\Gamma(2)=h_{C_B}(2)-(R+1).
$$

By (19) and (21),

$$
\begin{aligned}
h_\Gamma(2)-(2R+2)
&\le q-\frac k2+c+t-6-\frac{3\epsilon}{2}\\
&\le-24+12+5-6+\frac{15}{2}<0.
\end{aligned}
\tag{26}
$$

The required degree range is also available:

$$
d-2R\ge k-3\ge297,\qquad
d-4R=k-b+c-4-f-2\epsilon\le-83,
\tag{27}
$$

and $R\ge b/2+49>119$. Thus $2R+7\le d\le4R+6$. A general point section is in symmetric position. The proved cases $h_\Gamma(2)\le2R+2$ of Petrakiev's Theorem 2.17, together with the [fixed-component quadratic lifting argument](endpoint-theta-quadratic-hull-closure.md#the-fixed-quadratic-hull-supplies-a-global-surface), put $C_B$ on an integral nondegenerate surface of degree at most $R+2$. The [sectional-genus-three ruling bound](endpoint-theta-double-pencil-section-bound.md#one-higher-surface-degree) now gives

$$
k\le24,
$$

contrary to $k\ge300$. This proves (3).

## A larger bounded discrepancy

There is a useful wider version of the result. Retain (1), but replace (2) by

$$
b\ge10000,\qquad2\le c\le14,\qquad0\le t\le12.
\tag{28}
$$

Then

$$
\boxed{\operatorname{gon}(C)\le499.}
\tag{29}
$$

Here are all changes needed in the preceding proof. Suppose $k\ge500$. Equations (5)–(9) remain valid; the right side of (8) is still negative. The composite bounds (10)–(12) now give respectively $k\le25$, an impossible negative upper bound, and $k\le66$. The double-cover argument (13)–(15) is unchanged, because $b>c$ and $\epsilon\ge-t$. Thus the residual is birational.

Its quotient-two Castelnuovo case gives $k\le2c+t-6\le34$. In the other cases the same inequalities give $f+\epsilon\le10$, so

$$
-12\le\epsilon\le10,\qquad f\le22.
\tag{30}
$$

The actual Petri bound and residual lower bound become

$$
\delta_K\le c+t-2\le24,\qquad
q\le27+\binom{h+1}{2},\qquad q\ge\frac k2-41.
\tag{31}
$$

If $k\ge b-150$, write $j=k-b\in[-150,c]$. When $a\le1$, one has $h\le25$. When $a\ge2$, the same Clifford computation gives

$$
h\le\frac{c+1-j}{2}-\epsilon\le94.5,
\qquad h\le94.
$$

Thus $q\le27+\binom{95}{2}=4492$, whereas $q\ge(b-150)/2-41\ge4884$. We obtain

$$
k\le b-151.
\tag{32}
$$

Use doubled-pencil shift forty in place of twenty-four. If $q\ge\lfloor k/2\rfloor-39$, put

$$
R'=\left\lfloor\frac k2\right\rfloor-40\ge210,
\qquad c'=160+2p\le162<R'.
\tag{33}
$$

The composite degree-two and degree-three contradictions above remain strict, since $R'>c'/2+4$ and $R'>3$. For degree four, its normalized image has genus at most forty, so $k\le84$. The doubled image is therefore birational. Its second higher-Castelnuovo threshold is

$$
\pi_2(4R'+c',R')=3k+394+5p,
$$

whereas (32) gives $g\ge3k+c+t+454$. The theorem puts it on a surface of degree at most $R'$. The same ruling proof gives

$$
u\le\left\lfloor8+\frac{332}{R'-1}\right\rfloor\le9,
\qquad k\le18,
$$

a contradiction. Hence

$$
q\le\left\lfloor\frac k2\right\rfloor-40.
\tag{34}
$$

Finally the residual quadratic inequality is

$$
h_\Gamma(2)-(2R+2)
\le-40+c+t-6-\frac{3\epsilon}{2}
\le-40+14+30-6=-2.
\tag{35}
$$

Its degree bounds are $d-2R\ge497$, $d-4R\le-117$, and $R>119$. The identical proved quadratic-hull and sectional-genus-three argument gives $k\le24$, contradicting $k\ge500$. This proves (29).

## Scope

The curve theorem uses no threefold, minimum-selector, finite-base, or tangent-space hypothesis. Its discrepancy divisor is effective, and $A$ is complete, globally generated, and birational. Applying it to a canonical moving curve requires proving those properties and the applicable discrepancy bound, ten in the first theorem or twenty-four in its extension. The separate [canonical moving-volume bound](canonical-moving-volume-bound.md) supplies that source interface and the transfer back to the original threefold polarization.

The [parameterized moving-volume theorem](parameterized-canonical-moving-volume-bound.md#a-coupled-curve-budget) extends this argument to every coupled budget $c+t\le s$: for its explicit quadratic threshold $b>B_s$, gonality is at most $10\lceil5s/2\rceil-91$. Its final quadratic hull still uses only the same proved symmetric-position cases. Together with the all-Chern source interface and minimum-specific linear transfer, it gives the quantitative Chern-deficit bound recorded there.
