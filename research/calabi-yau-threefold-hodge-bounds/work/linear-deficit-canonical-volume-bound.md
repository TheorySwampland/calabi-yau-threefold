# Linear Chern-deficit volume bound

Date: 2026-10-25. Status: a new source-volume theorem, pending separate mathematical review. The function-field linear Petri bound replaces the quadratic dimension estimate in the previous parameterized argument. Together with the actual all-Chern normal section and the minimum-specific pencil transfer, it forces a fixed decrease in the second-Chern-to-volume ratio on every large-volume source.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its actual integral nef-big minimum positive-volume movable selector. Set

$$
V=H^3,\qquad J=\frac{c_2(X)H-2V}{4},\qquad
d=\max\{0,-J\}.
\tag{1}
$$

Then

$$
\boxed{V\le\max\left\{729,
\left\lfloor\frac{164d+1624}{3}\right\rfloor\right\}.}
\tag{2}
$$

In the established $V\ge730$ source range, necessarily $J\le-4$, $d=-J$, and

$$
\boxed{3V\le164d+1624,
\qquad41\,c_2(X)H\le79V+1624.}
\tag{3}
$$

Thus every unbounded-volume sequence satisfies

$$
\limsup\frac{c_2(X)H}{H^3}\le\frac{79}{41}<2.
\tag{4}
$$

In particular,

$$
\boxed{c_2(X)H\ge2V-12\quad\Longrightarrow\quad V\le729.}
\tag{5}
$$

This improves the previous square-root gap to a linear gap in $V$. It does not bound the volume when the Chern pairing lies farther below the ratio in (4), so the unrestricted Hodge-bound problem remains open.

## The linear curve threshold

We use the same actual curve data as the [parameterized moving-volume theorem](parameterized-canonical-moving-volume-bound.md#a-coupled-curve-budget): a smooth connected curve $C$, a complete globally generated birational series $A$, and an effective divisor $D_0$ with

$$
h^0(A)=b+2,\qquad \deg A=3b+c,\qquad
K_C=2A+D_0,\qquad\deg D_0=2t,
\tag{6}
$$

$$
s\ge12,\qquad c\ge2,\qquad t\ge0,\qquad c+t\le s.
$$

Define the linear thresholds

$$
a=s-2,\qquad L=\left\lceil\frac{10a}{3}\right\rceil,
\qquad B=3L+4s-3.
\tag{7}
$$

**Curve theorem.** If $b>B$, then

$$
\boxed{\operatorname{gon}(C)\le10s-21.}
\tag{8}
$$

The new input is the [gonal function-field linear Petri theorem](gonal-function-field-linear-petri-bound.md). The proof below explicitly establishes the birationality of $|2E|$ needed there before using its conclusion to produce a gonality gap. The later higher-Castelnuovo genus inequality is not used for that preliminary birationality.

## The residual and doubled-pencil maps

Choose a gonality pencil $E$ and write

$$
k=\deg E,\quad n=h^0(A-E),\quad
\epsilon=2n+k-2b-4,\quad
F=\operatorname{Fix}|A-E|,\quad f=\deg F,
$$

$$
N=A-E-F,\qquad R=n-1=b+1-\frac k2+\frac\epsilon2,
\qquad D=\deg N=3b+c-k-f.
\tag{9}
$$

The actual subtheta condition implies

$$
\boxed{\epsilon\ge0.}
\tag{10}
$$

For the elementary proof, multiplication by a pencil section whose fibre avoids $D_0$ injects

$$
\frac{H^0(A+D_0-E)}{H^0(A-E)}
\hookrightarrow
\frac{H^0(A+D_0)}{H^0(A)}.
$$

The target has dimension $t$ by Riemann–Roch. The pencil trick gives $\epsilon\ge t-u$, where $u$ is the dimension of the source quotient, proving (10). This is also the isotropic-subbundle inequality in the linear Petri note; the [canonical half-discrepancy note](canonical-half-discrepancy-section-budget.md) records its direct section-space form.

Suppose $k\ge10a$. The Clifford-degree argument from the parameterized curve proof gives

$$
k-3\le\operatorname{Cliff}(C)\le b+c-3,
\quad k\le b+c,\quad
n\ge\frac{b-c+4}{2}>2,
\tag{11}
$$

$$
k+f+\epsilon\le b+c+1,\qquad D-2R\ge k-3.
\tag{12}
$$

Since $B>5s$, the residual birationality proof applies with the stronger (10). In detail, $D-5(R-1)\le-b/2+5c/2<0$ restricts the map degree to at most four, and $D-6R\le-b+3c-6<0$ bounds its ordinary Castelnuovo quotient. Composite degrees three, four, and the quotient-two double cover would respectively give

$$
3k\le2c+12,\qquad
k\le-b+c+8<0,\qquad k\le2c+2.
$$

All contradict $k\ge10(s-2)$. The remaining quotient-one double cover is excluded by the same Castelnuovo–Severi and negative quotient-line-bundle argument in the [parameterized residual proof](parameterized-canonical-moving-volume-bound.md#residual-birationality-with-variable-discrepancy); its inequalities only improve when $\epsilon\ge0$. Hence $N$ is birational.

Put $q=h^0(2E)$. Linear general position for a point section of the residual image gives $h^0(2N)\ge3R$. Riemann–Roch and the section increase of at most $2f+2t$ after adding $2F+D_0$ give

$$
q\ge\frac k2+\frac{3\epsilon}{2}+3-c-t
\ge\frac k2+3-s.
\tag{13}
$$

Consequently

$$
q\ge\left\lfloor\frac k2\right\rfloor-a+1,
\qquad k\ge10a\ge100.
\tag{14}
$$

The [birationality subsection of the parameterized doubled-pencil theorem](parameterized-double-pencil-section-bound.md#birationality-of-the-doubled-pencil) now shows that $|2E|$ is birational. That subsection uses only (14): project its image to dimension $R'=\lfloor k/2\rfloor-a$, where $R'\ge4a$ and its degree is $(4R'+4a+2p)/\delta$, with $p=k\bmod2$. Nondegeneracy restricts $\delta$ to at most five; ordinary Castelnuovo and pullback of a pencil from the normalized image exclude each $\delta=2,3,4,5$. No condition on $g(C)-3k$ is needed here. This separates the preliminary field-generation step from the later genus argument.

## The function-field Petri gap

Let $h$ be the dimension of the actual pencil quotient of $H^0(A)$, and put $u_0=h^0(A-2E)$. The pencil trick gives

$$
h=k-b-2-\epsilon+u_0.
\tag{15}
$$

Since $|2E|$ is birational and $n=h^0(A-E)>0$, the [function-field linear Petri theorem](gonal-function-field-linear-petri-bound.md) gives

$$
\boxed{q\le2(h+\epsilon)+2.}
\tag{16}
$$

This is the new structural inequality. It uses the actual multiplication action in the function field of the gonal cover and the stabilizer field of a product subspace. It is not a replacement of a quadratic dimension bound by an assumed linear rank.

Suppose $k\ge b-L+1$. If $u_0\le1$, (11) and (15) give $h+\epsilon\le c-1$. If $u_0\ge2$, Clifford applied to $A-2E$ gives

$$
h+\epsilon\le\frac{b-k+c+1}{2}\le\frac{L+c}{2}.
$$

Thus (16), using $L\ge c-2$, gives

$$
q\le\max\{2c,L+c+2\}\le L+s+2.
\tag{17}
$$

On the other hand, (13) gives $2q\ge b-L+7-2s$. Together these would imply $b\le3L+4s-3=B$, contrary to the curve hypothesis. Therefore

$$
\boxed{k\le b-L.}
\tag{18}
$$

The threshold is now linear in $s$. This is where the function-field theorem removes the quadratic cost of the previous Petri dimension estimate.

## The doubled-pencil contradiction

Equation (18) supplies the genus inequality

$$
g(C)-\bigl(3k+10a+5p-6\bigr)
\ge3L+c+t+7-10a-5p\ge4.
\tag{19}
$$

Now apply the full [parameterized doubled-pencil theorem](parameterized-double-pencil-section-bound.md#curve-theorem), obtaining

$$
q\le\left\lfloor\frac k2\right\rfloor-a.
\tag{20}
$$

But (14), obtained before the function-field argument, says $q\ge\lfloor k/2\rfloor-a+1$. This contradiction proves (8). In particular, no final residual quadratic-hull step or additional ambient-dimension threshold is needed: the chosen shift matches the already available lower bound on the actual doubled pencil.

## Application to the actual source

The [all-Chern normal-section theorem](all-chern-canonical-section-normality.md) and [canonical moving-curve construction](canonical-moving-volume-bound.md#the-actual-canonical-moving-curve) provide the actual data (6). With $r=h^0(X,H)$, $b=r-4$, and $\beta=V-M^2$, they give

$$
\beta\le10-J\le s-2,\qquad
c=12-J-\beta\ge2,\qquad0\le t\le\beta,
\qquad c+t\le12-J\le s.
\tag{21}
$$

If $J\le0$, then $V=3b+s$; if $J\ge0$, then $V=3b+12-J\le3b+s$. We only need this upper bound for the small-section case.

If $b\le B$, then $L\le(10s-18)/3$ gives

$$
V\le3B+s=9L+13s-9\le43s-63.
\tag{22}
$$

If $b>B$, the curve theorem gives $k\le10s-21$. The [minimum-selector linear pencil transfer](minimum-selector-linear-pencil-transfer.md#result) then gives

$$
3V\le16k+4\beta
\le16(10s-21)+4(s-2)=164s-344.
\tag{23}
$$

For every $s\ge12$, the upper bound in (23) dominates (22), since

$$
\frac{164s-344}{3}-(43s-63)=\frac{35s-155}{3}>0.
$$

Thus throughout the $V\ge730$ source range,

$$
3V\le164s-344=164d+1624.
\tag{24}
$$

For $d\le3$, the right side is at most $2116<3\cdot730$, a contradiction. Hence $J\le-4$ there, and $d=-J=(2V-c_2(X)H)/4$. Substitution in (24) gives $41c_2(X)H\le79V+1624$, proving (3). Adding the complementary integral range $V\le729$ proves (2), and (4)–(5) follow.

## Remaining issue

The actual Petri quotient now supplies a linear Chern-deficit bound, so a sequence with $c_2(X)H/H^3\to2$ is excluded. The argument still permits a fixed positive fraction of negative deficit. It provides neither a uniform bound on $d$ nor a transition into the bounded-volume range from every lower-Chern source. Those are separate requirements for the original absolute Hodge bound.
