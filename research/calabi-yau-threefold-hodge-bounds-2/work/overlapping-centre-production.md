# The canonical gap under overlapping refinements

Date: 2026-10-28. Assigned baseline: `609cf17`. Status: new gap-transfer identity and refinement obstruction, with proofs below; pending separate mathematical review. No curve crossing the original packed exceptional planes has been constructed with the required final nef-big properties. The earlier centre and model-repair notes are unchanged.

## Result

Let $a:T_1\to X$ be the first many-point blowup from the [adjoint-minimum construction](adjoint-minimum-production.md#the-first-sublinear-candidate-and-its-gap). Thus $X$ is a smooth strict Calabi–Yau threefold, $H$ is the original minimum selector, $V=H^3\ge27^4$, and

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor.
$$

Writing $E_i\simeq\mathbf P^2$ for the old exceptional planes, the actual pair is

$$
L_1=a^*H-(m-2)\sum_iE_i,\qquad
A_1=L_1-K_{T_1}=a^*H-m\sum_iE_i,
\qquad K_{T_1}^{\Omega}=2\sum_iE_i.
\tag{1}
$$

Both divisors are integral, nef and big. Their gap is

$$
\delta_1=L_1^3-A_1^3=N(6m^2-12m+8)>3V^{3/4}.
\tag{2}
$$

**Refinement theorem.** Let

$$
f:Y\longrightarrow T_1
\tag{3}
$$

be any projective birational morphism between smooth projective threefolds, isomorphic away from $\bigcup_iE_i$. Let $L$ be a Cartier divisor whose trace is $f_*L=L_1$, and suppose that

$$
L\text{ and }A:=L-K_Y\text{ are nef and big}.
$$

Put $\delta_Y=L^3-A^3$. Then

$$
\boxed{L^3>\delta_Y\ge\delta_1>3V^{3/4}.}
\tag{4}
$$

The first inequality uses $A^3>0$. The conclusion permits arbitrary intersections, containment and infinitely-near centres over the original points. It requires no nefness of intermediate divisors and no nonnegativity assumption on their incremental coefficients. The final smooth morphism need not itself be given as a chain of smooth blowups.

Thus every smooth dominating refinement supported over the packed points, while retaining the trace $L_1$, keeps the entire original gap. Positive canonical degree created by an earlier exceptional divisor does not by itself evade this obstruction.

For general blowup chains, there is an exact identity below. It shows that a genuine gap decrease must involve a centre whose image on the **fixed** $T_1$ is a curve meeting the old planes positively. A centre supported over an original point, or one whose fixed image avoids all old planes, cannot supply that negative term.

## Pushed products on a smooth blowup

Let $\pi:T'\to T$ blow up a smooth curve $C$, with exceptional divisor $F$. For divisor classes

$$
M'=\pi^*M-uF,\qquad N'=\pi^*N-vF,
$$

the standard identities $\pi_*F=0$ and $\pi_*F^2=-[C]$ give equalities of numerical curve classes

$$
\begin{aligned}
\pi_*M'^2&=M^2-u^2[C],\\
\pi_*(M'N')&=MN-uv[C],\\
\pi_*N'^2&=N^2-v^2[C].
\end{aligned}
\tag{5}
$$

For a point blowup the three correction terms vanish after pushforward, because $\pi_*F^2=0$ as a curve cycle. Point blowups can still change the cubes and the relative canonical divisor; they are not being removed from those quantities.

Adding (5) isolates the positive quadratic coefficient

$$
\boxed{
\pi_*(M'^2+M'N'+N'^2)
=M^2+MN+N^2-(u^2+uv+v^2)[C].
}
\tag{6}
$$

One has $u^2+uv+v^2\ge0$ for all real $u,v$. This positivity requires neither intermediate nefness nor a choice of positive extraction weights.

## The exact gap-transfer identity

Consider an arbitrary finite chain of smooth point and curve blowups

$$
T_r\xrightarrow{\pi_r}T_{r-1}\longrightarrow\cdots
\longrightarrow T_1.
$$

Let $L_j$ be the successive traces of a final divisor $L_r$, with $L_1$ as in (1), and set $A_j=L_j-K_{T_j}$. At a curve step write

$$
L_j=\pi_j^*L_{j-1}-b_jF_j,
\qquad
A_j=\pi_j^*A_{j-1}-(b_j+1)F_j.
$$

At a point step the second coefficient is $b_j+2$. The coefficients may be real for the identities; integral final classes give integral traces on the smooth intermediate models.

Let $f_j:T_j\to T_1$ be the composite map, and for each curve step put

$$
\Gamma_j=(f_{j-1})_*[C_j],\qquad
k_j^0=K_{T_1}\cdot\Gamma_j.
$$

The cycle $\Gamma_j$ includes its mapping degree and is zero when the centre maps to a point. The number $k_j^0$ uses the fixed original canonical divisor, not the changing $K_{T_{j-1}}$.

Set

$$
P_r=L_r^2+L_rA_r+A_r^2,\qquad
K_{\rm rel}=K_{T_r}-f_r^*K_{T_1}\ge0.
$$

Repeated use of (6) gives

$$
(f_r)_*P_r=L_1^2+L_1A_1+A_1^2
-\sum_{j\,\mathrm{curve}}(3b_j^2+3b_j+1)\Gamma_j.
$$

Since $L_r-A_r=K_{T_r}$, projection formula yields

$$
\boxed{
\delta_r=\delta_1
-\sum_{j\,\mathrm{curve}}(3b_j^2+3b_j+1)k_j^0
+K_{\rm rel}P_r.
}
\tag{7}
$$

This is an identity for the whole overlapping chain. It does not add one-step inequalities while dropping intersections with earlier exceptional divisors: all such geometry is retained by the total pullback and $K_{\rm rel}$.

If only the final $L_r,A_r$ are nef, the last term is nonnegative. Moreover

$$
3b^2+3b+1=3(b+\tfrac12)^2+\tfrac14>0
$$

for every real $b$. Therefore

$$
\boxed{k_j^0\le0\text{ for every curve step}\quad\Longrightarrow\quad
\delta_r\ge\delta_1.}
\tag{8}
$$

The canonical degree of a later centre on its current model may be positive even while its fixed degree $k_j^0$ is nonpositive. Formula (8) still applies in that situation.

## All infinitely-near point-supported chains

Suppose every centre in the chain maps to one of the original points of $X$. Its image on $T_1$ is either a point or a curve contained in one old plane $E_i$. In the latter case,

$$
E_i\cdot\Gamma_j=-\deg_{\mathcal O_{\mathbf P^2}(1)}\Gamma_j<0,
\qquad E_k\cdot\Gamma_j=0\quad(k\ne i),
$$

because the old planes are disjoint and $E_i|_{E_i}=\mathcal O_{\mathbf P^2}(-1)$. Thus $k_j^0\le0$ in every case, proving (4) for all such chains.

There is also a useful direct form. Let $\widehat E_i=f_r^*E_i$ be the **total** old plane. Equation (6) gives

$$
\widehat E_iP_r
=(m-2)^2+m(m-2)+m^2
-\sum_j(3b_j^2+3b_j+1)(E_i\cdot\Gamma_j).
$$

Every correction has the favorable sign. Since

$$
K_{T_r}=2\sum_i\widehat E_i+K_{\rm rel},
$$

final nefness gives

$$
\delta_r\ge
2N\bigl((m-2)^2+m(m-2)+m^2\bigr)
=\delta_1.
\tag{9}
$$

Replacing $\widehat E_i$ by only its strict transform would lose the exceptional components responsible for this sign. The use of total transforms is what allows containment and repeated intersections.

## An arbitrary smooth dominating refinement

We now prove the stated theorem without assuming a smooth blowup factorization of $f:Y\to T_1$ itself.

Resolve the inverse rational map $T_1\dashrightarrow Y$ by a sequence of smooth blowups $F:W\to T_1$, with a morphism $g:W\to Y$ and $F=f\circ g$. The centres can be chosen outside the common open set $T_1\setminus\bigcup_iE_i$. This is elimination of indeterminacies with its support retained; see [Abramovich–Karu–Matsuki–Włodarczyk, *Torification and factorization of birational maps*, §1.2.4 and the proof of Lemma 1.3.1, printed pp. 539–540](https://personal.math.ubc.ca/~karu/papers/semist.pdf#page=9). A factorization of $f$ into smooth blowups is not required.

On $W$, keep the two actual pullbacks

$$
M=g^*L,\qquad N'=g^*A,\qquad
P_W=M^2+MN'+N'^2.
$$

Both are nef. In general $N'\ne M-K_W$; no new adjoint nefness on $W$ is assumed. Their traces on $T_1$ are $L_1,A_1$, since $f_*K_Y=K_{T_1}$. Along the blowup chain $F$, write their independent incremental coefficients as $u_j,v_j$. Formula (6), with its nonnegative coefficient $u_j^2+u_jv_j+v_j^2$, applies to this pair.

Every curve image on $T_1$ lies in an old plane, so

$$
K_{T_1}\cdot F_*P_W
\ge K_{T_1}(L_1^2+L_1A_1+A_1^2)=\delta_1.
\tag{10}
$$

For the smooth birational morphism $f$, the relative canonical divisor $K_{Y/T_1}$ is effective. Therefore

$$
\begin{aligned}
\delta_Y
&=g^*K_Y\cdot P_W\\
&=F^*K_{T_1}\cdot P_W+g^*K_{Y/T_1}\cdot P_W\\
&\ge K_{T_1}\cdot F_*P_W\ge\delta_1.
\end{aligned}
$$

This proves (4). It also shows a general form of the obstruction: a smooth refinement supported on a closed set $Z\subset T_0$ cannot lower the canonical gap of a fixed-trace final nef pair whenever $K_{T_0}\Gamma\le0$ for every integral curve $\Gamma\subset Z$. The point-supported case takes $Z$ to be the union of the old exceptional planes.

## A fixed-model degree budget survives overlap

The same pushed-product identities give a second, independent invariant for arbitrary chains, including centres with positive fixed canonical degree. For every nef divisor $D$ on the fixed $T_1$,

$$
\begin{aligned}
f_r^*D\,L_r^2
&=DL_1^2-\sum_{j\,\mathrm{curve}}b_j^2(D\cdot\Gamma_j),\\
f_r^*D\,A_r^2
&=DA_1^2-\sum_{j\,\mathrm{curve}}(b_j+1)^2(D\cdot\Gamma_j).
\end{aligned}
\tag{11}
$$

All summands on the right are nonnegative. Taking $D=L_1$ and $D=A_1$, respectively, and applying the big-nef Khovanskii–Teissier inequality to the final pair gives

$$
\boxed{
\begin{aligned}
\sum_j b_j^2(L_1\cdot\Gamma_j)
&\le\nu_1-\sqrt{\nu_1\nu_r},\\
\sum_j(b_j+1)^2(A_1\cdot\Gamma_j)
&\le\omega_1-\sqrt{\omega_1\omega_r},
\end{aligned}}
\tag{12}
$$

where $\nu_j=L_j^3$ and $\omega_j=A_j^3$. For example, $(f_r^*A_1)^2A_r=A_1^3=\omega_1$, while $(f_r^*A_1\,A_r^2)^2\ge\omega_1\omega_r$.

The sum formula has no restriction on the signs of the weights:

$$
\boxed{
\sum_j(3b_j^2+3b_j+1)(D\cdot\Gamma_j)
=D(L_1^2+L_1A_1+A_1^2)-f_r^*D\,P_r.
}
\tag{13}
$$

With $D=a^*H$, the first term is $3V$. With $D=A_1$, the budget is measured by the fixed first adjoint and has size $O(V^{3/4})$. These statements retain the mapping degree of a centre dominating an earlier curve. A centre mapping to a point of $T_1$ contributes zero to the curve cycle but still contributes to the relative canonical term in (7).

The fixed degrees in (11)–(13) are not the changing degrees $A_{j-1}C_j$. Confusing them would discard precisely the overlap terms. The budgets are valid restrictions; they do not prove global nefness for a proposed curve configuration.

## Remaining production route

Equation (7) shows that a gap decrease needs a centre with positive degree against the pullback of the **initial** canonical divisor. On the packed model, its image must be a curve meeting an old plane positively. Locally manufacturing positive current canonical degree by earlier extractions does not supply this requirement. Every dominating refinement supported over the original points is now excluded, regardless of how complicated its infinitely-near geometry becomes.

A curve crossing the old planes, possibly dominated by a later infinitely-near centre, remains outside the monotonicity theorem. The [singular-centre production obstruction](singular-centre-production.md) gives the additional one-step and disjoint-family restrictions, but its normalization bounds have not been extended to every such overlapping sequence.

The alternatives are an actual crossing-curve construction passing both final nef-big tests, a different divisor trace, or a model change that no longer dominates $T_1$. The [primitive midpoint obstruction](primitive-adjoint-production.md) separately treats a particular changed trace and proves that its surviving repair must discard an old canonical plane; it is not an existence theorem for that repair. No admissible overlapping construction or uniform bound for the adjoint minimum has been obtained here.
