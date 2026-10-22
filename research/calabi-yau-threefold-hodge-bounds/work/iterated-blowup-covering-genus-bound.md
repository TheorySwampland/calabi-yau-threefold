# A genus bound after iterated blowup

Date: 2026-10-22. Status: new deductions with complete intersection, descent and base-boundedness arguments below, pending independent review. The distinct-point result extends to arbitrary ordinary point blowups, including infinitely near centres. Disjoint smooth curve centres followed by point blowups also give a bound over $\mathbf P^2$, or over an arbitrary normal base when a horizontal point exceptional divisor remains. For one smooth curve centre followed by point blowups, the normal base restriction is removed entirely using its local quotient groups and boundedness of log surfaces. All statements require a global fibration on the entire projective blowup.

## Result and scope

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$. Let $L$ be the primitive ample numerical generator, put $d=L^3$, and consider a birational morphism $p:Y\to X$ obtained by the blowups specified below. Suppose there is a surjective morphism with connected fibres

\[
 q:Y\longrightarrow T
\tag{1}
\]

onto a normal projective surface, defined on all of $Y$. Let $F$ be its general smooth fibre, of genus $g$, and set $e=p^*L\cdot F$. Then:

* If $p$ is an arbitrary finite sequence of blowups at smooth points, including infinitely near points, then

  \[
  \boxed{g\geq2,\qquad d\leq(g-1)^3,
  \qquad e\leq(g-1)^2.}
  \tag{2}
  \]

* If $p$ first blows up a finite collection of pairwise disjoint smooth connected curves in $X$, and then performs an arbitrary finite sequence of point blowups, and if $T=\mathbf P^2$, then

  \[
  \boxed{g\geq2,\qquad e\leq2(g-1)^2,
  \qquad d\leq216(g-1)^6.}
  \tag{3}
  \]

* For the same disjoint-curve and point sequence over an arbitrary normal projective $T$, if a point exceptional divisor remains horizontal after descending trailing vertical point blowups, then $e\leq(g-1)^3$ and $d\leq27(g-1)^9$.

* If there is exactly one initial smooth curve centre, followed by arbitrary point blowups, then for each fixed $G\geq2$ the targets with $g\leq G$ have uniformly bounded $d$, over an arbitrary normal projective base $T$. An explicit numerical value for the resulting bound is not supplied; its existence follows from the stated surface boundedness theorems below.

The bounds are independent of the number and genera of the disjoint curve centres in the stated multiple-curve cases, and of all infinitely near point depths and vertical point modifications. Bounded genus therefore gives bounded primitive volume and a uniform Hodge bound in these classes, by the established polarization argument. Simple connectedness is not assumed; in the base-boundedness argument, the strict Calabi–Yau hypothesis supplies $H^1(X,\mathcal O_X)=0$.

These are statements about a global morphism (1). A smooth proper family over an open parameter surface does not by itself supply such a morphism on a projective blowup. The explicit bound (3) does not replace a general normal base by $\mathbf P^2$. Successive curve centres which intersect or lie infinitely near earlier curve centres are not included.

## Total exceptional class and nef pushdown

For a sequence of point blowups

\[
 Y=Y_n\xrightarrow{\pi_n}Y_{n-1}\longrightarrow\cdots
 \xrightarrow{\pi_1}Y_0,
\]

let $Q_j$ denote on $Y$ the total pullback of the exceptional divisor created by $\pi_j$. Each $Q_j$ is an effective Cartier divisor, although it need not be prime. The point-blowup intersection rules imply

\[
 Q_j^3=1,
\tag{4}
\]

and every mixed triple product containing a $Q_j$ and divisor classes pulled back from the stage before its creation is zero. Applying this at the largest index in a mixed product makes the total exceptional basis diagonal in degree three. Total transforms, rather than strict transforms, are essential here.

We also use that a nef divisor pushes down to a nef divisor through a point blowup. Write

\[
 D=\pi^*D_0-cQ.
\]

Restriction to the exceptional $\mathbf P^2$ gives $c\geq0$. For any curve $C$ downstairs, its strict transform $C'$ satisfies

\[
 D_0\cdot C=D\cdot C'+cQ\cdot C'\geq0.
\]

Thus $D_0$ is nef. Repeating this argument gives nonnegative integral point coefficients in the total exceptional basis.

For an ample Cartier divisor $A$ on $T$, write $D=q^*A$. The coefficient of $p^*L$ in $D$ is a positive integer $a$. Positivity can be seen by choosing an effective divisor in a sufficiently large multiple of $A$ whose pullback has no exceptional divisor as a component; its pushforward is a nonzero effective divisor on the rank-one $X$. The pullback has cube zero and

\[
 D^3=0,\qquad D^2\equiv A^2F.
\tag{5}
\]

The general fibre is contained in none of the finitely many exceptional divisors, so intersections with effective total exceptional divisors are nonnegative integers.

## Descending a terminal vertical point blowup

First assume that every blowup centre is a point. The last exceptional divisor is an actual $\mathbf P^2$. Its image under $q$ is either a point or all of $T$: it cannot be a curve, because a nonconstant morphism $\mathbf P^2\to C$ would pull back an ample divisor to a nonzero divisor of square zero on $\mathbf P^2$.

If this exceptional divisor maps to a point, $q$ descends through the last blowup. For a direct proof, take the reduced image $\Gamma$ of

\[
 (\pi_n,q):Y_n\longrightarrow Y_{n-1}\times T.
\]

The projection $\Gamma\to Y_{n-1}$ is proper and has one-point fibres, since $q$ is constant on every fibre of $\pi_n$. It is therefore finite and birational, hence an isomorphism because $Y_{n-1}$ is normal. This gives a global descended morphism. Its fibres remain connected, and its general fibre is unchanged: the removed exceptional divisor lies over a single point of $T$.

Repeat this operation while the last exceptional divisor is vertical. The process cannot remove every blowup, since a morphism from the rank-one $X$ onto a surface would pull back an ample divisor to a nonzero multiple of $L$ having cube zero. Consequently, after this reduction there is a last exceptional divisor

\[
 Q_n\simeq\mathbf P^2
\]

which dominates $T$. Its map $f:Q_n\to T$ is finite: the pullback of an ample divisor is a positive multiple of $\mathcal O_{\mathbf P^2}(1)$ and cannot have degree zero on a contracted curve.

This descent removes trailing vertical modifications only. Earlier vertical or infinitely near point modifications remain in the total-transform calculation, so they are not being omitted from the genus budget.

## The iterated point bound

Continue with the reduced point sequence just obtained. Set

\[
 r_j=Q_j\cdot F\geq0,
 \qquad S=g-1.
\]

The canonical blowup formula, expressed using total transforms, is

\[
 K_Y=2\sum_jQ_j.
\]

Adjunction on $F$ therefore gives

\[
 \sum_jr_j=S.
\tag{6}
\]

The finite map $f:Q_n\to T$ has degree $r=r_n\geq1$, so $S\geq1$. As in [the distinct-point argument](ramification-discrepancy-genus-bound.md#a-global-fibration-after-point-blowup), the actual norm line bundle

\[
 A=\operatorname{Norm}_f\mathcal O_{\mathbf P^2}(1)
\]

is ample Cartier and satisfies $f^*A\simeq\mathcal O_{\mathbf P^2}(r)$, hence $A^2=r$. This uses the norm for a finite map with normal target and does not assume flatness; see [Stacks, Lemmas 31.18.7, 31.18.2 and 31.18.4](https://stacks.math.columbia.edu/tag/0BCX).

Write

\[
 D=q^*A\equiv a p^*L-\sum_jc_jQ_j,
 \qquad a\geq1,\quad c_j\geq0.
\]

All coefficients are integers. Equations (4)–(6) give

\[
 c_j^2=r r_j,
 \qquad
 a^3d=\sum_jc_j^3
 =r^{3/2}\sum_jr_j^{3/2}.
\tag{7}
\]

Since $r\leq S$,

\[
 d\leq r^{3/2}\Bigl(\sum_jr_j\Bigr)^{3/2}
 \leq S^3.
\tag{8}
\]

For the curve degree, multiply $a p^*L-D=\sum_jc_jQ_j$ by $D^2=rF$ to obtain

\[
 ae=\sum_jc_jr_j
 =\sqrt r\sum_jr_j^{3/2}
 \leq\sqrt r S^{3/2}\leq S^2.
\tag{9}
\]

This proves (2). It also gives a numerical restriction on infinitely near chains: at most $S$ total exceptional divisors can meet the general fibre. If a chain of $\ell$ successive infinitely near point centres ends in a horizontal exceptional divisor of fibre degree $u$, each ancestor total transform contains that divisor with positive integral multiplicity, so

\[
 \ell u\leq S.
\tag{10}
\]

The total number of vertical blowups need not be bounded.

## Disjoint curve centre followed by point blowup

Now let $Y_0\to X$ blow up pairwise disjoint smooth connected curves $B_1,\ldots,B_m$, and let $Y\to Y_0$ be any sequence of point blowups. Assume the global base is $\mathbf P^2$. Denote by $E_i$ the total pullback of the exceptional divisor over $B_i$, and by $Q_j$ the total point exceptional classes as above. Put

\[
 H=p^*L,\quad
 \ell_i=L\cdot B_i,\quad h_i=g(B_i),\quad
 D=q^*\mathcal O_{\mathbf P^2}(1).
\]

Adjunction on a smooth curve in the Calabi–Yau threefold gives $\deg N_{B_i/X}=2h_i-2$. The blowup intersection products are

\[
 H^2E_i=0,\qquad
 HE_i^2=-\ell_i,\qquad
 E_i^3=-(2h_i-2).
\tag{11}
\]

Distinct curve exceptional classes have zero mixed products because their centres are disjoint. All mixed products involving a later total point exceptional class vanish as in (4). Write

\[
 D\equiv aH-\sum_i b_iE_i-\sum_jc_jQ_j.
\tag{12}
\]

Here $a\geq1$ and $c_j\geq0$ are integers. Pushing $D$ through the point blowups preserves nefness; restricting the resulting nef divisor on $Y_0$ to a ruling fibre of the exceptional divisor over $B_i$ then gives $b_i\geq0$.

Define the nonnegative integers

\[
 r_i=E_i\cdot F,\qquad s_j=Q_j\cdot F.
\]

Since $D^2\equiv F$, (11)–(12) yield

\[
 \boxed{r_i=2b_i\bigl(a\ell_i-b_i(h_i-1)\bigr),
 \qquad s_j=c_j^2.}
\tag{13}
\]

The canonical formula is now $K_Y=\sum_iE_i+2\sum_jQ_j$, so

\[
 \sum_i r_i+2\sum_j s_j=2g-2.
\tag{14}
\]

Finally, multiply $aH-D$ by $D^2=F$ and use $D^3=0$:

\[
 \boxed{ae=\sum_i b_i r_i+\sum_jc_j s_j.}
\tag{15}
\]

If $r_i>0$, the bracket in (13) is a positive integer, and hence $b_i\leq r_i/2$. When $r_i=0$, the corresponding term in (15) is zero regardless of $b_i$. Thus a vertical curve exceptional divisor with large coefficient introduces no uncontrolled term in this calculation.

Let $R_0=\sum_i r_i$, $P_0=\sum_j s_j$, and $S=g-1$. Equations (14)–(15), with $a\geq1$, imply

\[
 e\leq\tfrac12\sum_i r_i^2+\sum_j s_j^{3/2}
 \leq\tfrac12R_0^2+P_0^{3/2},
 \qquad R_0+2P_0=2S.
\tag{16}
\]

If $S=0$, every term in (15) vanishes, contradicting $e>0$. Hence $S\geq1$. Since $P_0$ is a nonnegative integer, $P_0^{3/2}\leq P_0^2$ when $P_0>0$, and the case $P_0=0$ is immediate. Therefore

\[
 e\leq\tfrac12R_0^2+P_0^2
 \leq\tfrac12(R_0+2P_0)^2=2S^2.
\tag{17}
\]

The accepted covering-degree inequality $d\leq27e^3$ now gives $d\leq216S^6$, proving (3).

## A horizontal point exceptional divisor over a normal base

For the disjoint-curve and point sequence, the terminal point-descent argument applies over any normal projective base. Suppose it leaves at least one point blowup. Its last exceptional $\mathbf P^2$ then maps finitely to $T$, with degree $r$. The norm polarization has $A^2=r$.

Use the notation of the curve-centre calculation, but now set $D=q^*A$. With $R_0=\sum_i r_i$, $P_0=\sum_j s_j$ and $S=g-1$, the formulas become

\[
 r r_i=2b_i\bigl(a\ell_i-b_i(h_i-1)\bigr),
 \quad c_j^2=r s_j,
 \quad R_0+2P_0=2S,
 \quad ae=\sum_i b_i r_i+\sum_jc_js_j.
\tag{18}
\]

The chosen last point exceptional divisor contributes $s_j=r$ to $P_0$, so $r\leq P_0\leq S$. Consequently,

\[
 e\leq\tfrac r2R_0^2+\sqrt r\,P_0^{3/2}
 \leq2P_0(S-P_0)^2+P_0^2\leq S^3.
\tag{19}
\]

For the last inequality put $x=P_0/S\in[0,1]$. Since $S\geq1$, division by $S^3$ bounds the expression by $2x(1-x)^2+x^2\leq1$. Thus $d\leq27S^9$. This proves the third statement, independently of the number of initial disjoint curve centres.

## One curve centre forces an equidimensional base

It remains to treat a single smooth curve blowup over an arbitrary normal base when all trailing point blowups have descended. Thus assume

\[
 Y=\operatorname{Bl}_{B}X,\qquad q:Y\to T
\]

is global, with connected fibres. Let $E$ be the exceptional divisor, $\ell=L\cdot B$, $h=g(B)$, and $k=2g-2$. For any ample Cartier $A$ on $T$, put $s=A^2$ and write $D=q^*A=aH-bE$. The preceding intersection calculation gives

\[
 \boxed{ks=2b\bigl(a\ell-b(h-1)\bigr),
 \qquad ae=bk.}
\tag{20}
\]

Here $a>0$ and $b\geq0$ are integers. The second identity and $e>0$ force $b>0$ and $k>0$. The parenthesis in the first identity is therefore a positive integer. Hence

\[
 b\leq\frac{ks}{2},\qquad
 e\leq\frac{k^2s}{2}=2(g-1)^2s.
\tag{21}
\]

The remaining task is a uniform bound on some ample Cartier square $s$ on $T$.

Since $\rho(Y)=2$, all pullbacks from $T$ lie in the one-dimensional numerical hyperplane annihilating $F$. Pullback is injective, so $\rho(T)=1$. Moreover, $q$ is equidimensional. Indeed, a nonzero effective divisor $V$ contained in a fibre over a point would satisfy $V\cdot F=0$, and hence $V\equiv\lambda D$. But $D|_V$ is numerically trivial, whereas

\[
 D^2H=se>0.
\]

The equality $VDH=\lambda D^2H=0$ forces $\lambda=0$, contradicting numerical nontriviality of an effective divisor on the projective $Y$. Thus no fibre has a two-dimensional component, and every fibre has dimension one.

## The genus bounds the local quotient group

An equidimensional morphism from a smooth threefold to a normal surface admits a finite smooth transverse surface germ over every base germ. Brieskorn's finite-image theorem in dimension two says that a normal surface germ admitting such a finite dominant map has a quotient singularity. The precise statement is [Brieskorn, Lemma 2.6](https://doi.org/10.1007/BF01425318), as explicitly recorded with the transverse-slice argument in [Huybrechts–Mauri, Proposition 1.10 and Remark 1.11](https://www.math.uni-bonn.de/people/huybrech/HuybrechtsMauri.pdf). Only that general transverse-slice argument and the two-dimensional finite-image theorem are used here; no triviality of $K_Y$ is assumed.

Write a sufficiently small base germ as $U=V/G_t$, where $V$ is a smooth two-dimensional ball and $G_t$ acts freely outside its origin. Normalize the main component of the pullback of $Y_U$ to $V$, obtaining $Y'\to Y_U$. It has degree $|G_t|$ because the original generic fibre is geometrically connected, and it is an étale cover away from the fibre over $t$. Equidimensionality makes that fibre codimension two in the smooth $Y_U$, so purity of the branch locus makes $Y'\to Y_U$ an étale $G_t$-cover everywhere. In particular, $Y'$ is smooth.

The induced proper map $q':Y'\to V$ is equidimensional over a smooth base, hence flat by miracle flatness. Its general fibre is a base change of the original genus-$g$ fibre. Its central scheme-theoretic fibre $F'_0$ therefore satisfies

\[
 \chi(\mathcal O_{F'_0})=1-g.
\]

The group $G_t$ acts freely on $Y'$ and preserves $F'_0$, so the quotient of $F'_0$ is a proper curve scheme and the quotient map is finite étale of degree $|G_t|$. Euler-characteristic multiplicativity gives

\[
 1-g=|G_t|\,\chi(\mathcal O_{F'_0/G_t}),
 \qquad
 \boxed{|G_t|\mid(g-1).}
\tag{22}
\]

This calculation includes nonreduced central fibres. They are proper complete-intersection curve schemes by flatness over the smooth two-dimensional base, and their free finite quotients satisfy the same finite-étale Euler-characteristic formula. Smoothness of the central curve is not being assumed.

For a fixed genus ceiling $G\geq2$, every local quotient group therefore has order at most $G-1$. The canonical index divides the group order, so all positive log discrepancies are at least $1/(G-1)$. In particular the bases are uniformly $\epsilon$-log terminal for the fixed choice

\[
 \epsilon=\frac1{2(G-1)}.
\tag{23}
\]

## Boundedness of the normal base

The exceptional ruled surface $E$ dominates $T$, since $E\cdot F=k>0$. Its rational ruling curves give a covering family of rational curves on a resolution $\widetilde T$, so $\widetilde T$ is uniruled. Quotient singularities are rational; moreover, connected fibres give the Leray injection

\[
 H^1(T,\mathcal O_T)\hookrightarrow H^1(Y,\mathcal O_Y)
 =H^1(X,\mathcal O_X)=0.
\]

Thus $H^1(\widetilde T,\mathcal O_{\widetilde T})=0$. A smooth projective uniruled surface of irregularity zero is rational, by the classification of ruled surfaces. This proves rationality of $\widetilde T$ without a simple-connectedness assumption and without assuming that $T$ is Fano.

Contracting the quotient-resolution trees in a rational surface gives

\[
 e_{\mathrm{top}}(T)=2+\rho(T)=3.
\tag{24}
\]

Since $\rho(T)=1$ and $K_T$ is $\mathbf Q$-Cartier, either $-K_T$ is nef, including the numerically trivial case, or $K_T$ is ample. The applicable boundedness inputs, with zero boundary, are the following.

* If $-K_T$ is nef, [Alexeev, Theorem 6.9](https://arxiv.org/pdf/alg-geom/9402007) bounds projective $\epsilon$-log-terminal surfaces, except those with numerically trivial canonical class and only Du Val singularities. That exception cannot occur here: its minimal resolution would have numerically trivial canonical class and could not be rational.
* If $K_T$ is ample, the orbifold Bogomolov–Miyaoka–Yau inequality for normal projective quotient surfaces with nef canonical divisor gives

  \[
  K_T^2\leq3e_{\mathrm{orb}}(T)
  =3\left(3-\sum_{t\in\operatorname{Sing}T}
          \left(1-\frac1{|G_t|}\right)\right)
  \leq9.
  \tag{25}
  \]

  The precise inequality is [Hwang–Keum, Theorem 3.1](https://arxiv.org/pdf/0801.3021). [Alexeev, Theorem 7.7](https://arxiv.org/pdf/alg-geom/9402007) bounds projective $\epsilon$-log-terminal surfaces with big and nef canonical divisor and a fixed upper bound on its square. Apply it with the same fixed $\epsilon$ from (23), zero boundary, and $K_T^2\leq9$.

Alexeev states these results for the weaker minimal-resolution version of $\epsilon$-log terminal singularities; the discrepancy bound (23) implies the required hypothesis. The empty boundary also satisfies the coefficient-set condition in Theorem 7.7.

It follows that, for fixed $G$, all these bases lie in a bounded family. Consequently there exists a constant $V(G)$ such that each admits an ample Cartier divisor $A$ with

\[
 A^2\leq V(G).
\]

Substituting into (21), then using $d\leq27e^3$, gives

\[
 \boxed{e\leq2(G-1)^2V(G),\qquad
 d\leq216(G-1)^6V(G)^3.}
\tag{26}
\]

This proves the one-curve statement for arbitrary normal projective $T$. For genus two, (22) makes the base smooth, and its rationality and Picard number one give $T\simeq\mathbf P^2$; thus $V(2)=1$ suffices.

If point blowups follow the one curve blowup, descend trailing vertical point exceptionals. If a horizontal point exceptional remains, use (19). If none remains, the global fibration descends to the one-curve blowup and (26) applies. Thus, with

\[
 M(G)=\max\{(G-1)^3,\ 2(G-1)^2V(G)\},
\]

the entire one-curve-then-point class satisfies $e\leq M(G)$ and $d\leq27M(G)^3$.

## Remaining geometric restriction

For several disjoint curve centres over an arbitrary normal base, with no retained horizontal point exceptional divisor, an uncontrolled base polarization remains. The integrality argument gives $b_i\leq A^2r_i/2$ for $r_i>0$. The rank-two argument that forced equidimensionality and $\rho(T)=1$ in the single-curve case no longer applies. Neither a bounded base polarization nor an alternative estimate for those multiple-curve configurations is established here.

Successive curve blowups can also create nonzero mixed exceptional intersections, unlike the disjoint curve centres and subsequent point blowups treated here. Neither these mixed contributions nor the extension of an open family to a global morphism are controlled by this note. The unrestricted covering-genus and Hodge bounds remain open.
