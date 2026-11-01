# Elliptic wall contraction and its Cartier repair

Date: 2026-11-01. Fifth-batch continuation from `fcac848`. Status: new deductions, pending independent mathematical review. The unrestricted Hodge bound remains open.

A nef curve blowup does not automatically supply the projective contraction needed for an inverse Francia flip. An actual global lc cubic residual does supply that contraction and a relative anti-canonical program. The local flip preserves the nef Cartier adjoint but creates an index-two nef-part candidate. A smooth blowup gives a different, integral local repair; its global nefness requires additional geometry. In the single-base-point scope, the actual quartic leading form bounds the number of the relevant ordinary rational walls by three.

## The wall and its invariants

Let $X$ be a smooth strict projective CY threefold, let $H$ be the ample selector, and let $C\subset X$ be a smooth elliptic degree-one witness in the [Serre scope](elliptic-serre-nef.md). In particular,

$$
HC=1,\qquad H|_C=\mathcal O_C(p),\qquad
N_{C/X}\text{ semistable of degree zero}.
$$

Assume the proved threshold-one hypotheses, and put

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,\qquad
K_W=E,\qquad M=\pi^*H-E,\qquad Q=M-K_W=\pi^*H-2E.
$$

The divisor $M$ is integral nef-big for $V=H^3>3$, and

$$
\boxed{
M^3=V-3,\quad K_WM^2=2,\quad K_W^2M=-1,\quad K_W^3=0,\quad Q^3=V-12.
}
\tag{1}
$$

If a smooth rational curve $D\subset X$ has $HD=1$, meets $C$ transversely once, and has $N_{D/X}=\mathcal O(-1)\oplus\mathcal O(-1)$, its strict transform $\widehat D$ satisfies

$$
\boxed{
M\widehat D=0,\quad K_W\widehat D=1,\quad
Q\widehat D=-1,\quad
N_{\widehat D/W}=\mathcal O(-1)\oplus\mathcal O(-2).
}
\tag{2}
$$

The normal bundle is the elementary transform of $N_{D/X}$ at the transverse intersection. The negative $Q$-degree is an actual obstruction to the doubled curve subtraction.

Neither (2) nor nefness of $M$ alone proves that $\widehat D$ admits a projective contraction. The standard basepoint-free hypothesis for $M$ fails on this curve: $(aM-K_W)\widehat D=-1$ for every $a$.

## A global lc cubic gives a projective anti-canonical program

Suppose there is an actual effective Cartier divisor

$$
B\in|\pi^*H-3E|
$$

such that $(W,\frac23B)$ is log canonical. This is a global assumption. For example, it follows from an actual source divisor $G\in|H|$ with multiplicity exactly three along $C$ and a global lc crepant pair $(W,E+\frac23B)$ after blowing up $C$.

**Proposition.** Under this assumption, $M$ is semiample. Its projective birational morphism $g:W\to Y$ has an actual ample Cartier divisor $A$ on $Y$ with $M=g^*A$. For every rational $t$ with $\frac12<t<\frac23$, the pair $(W,tB)$ is klt and admits a relative anti-$K_W$ program over $Y$, preserving the Cartier divisor pulled back from $A$.

**Proof.** Since $W$ is smooth, reducing the coefficient of an lc effective boundary strictly makes the pair klt. In particular $(W,\frac12B)$ is klt and

$$
K_W+\frac12B=\frac12M.
\tag{3}
$$

The klt basepoint-free theorem applies to the nef-big Cartier divisor $M$, because $aM-(K_W+\frac12B)=(a-\frac12)M$ is nef-big for $a\ge1$. Thus $M$ is semiample. The morphism is birational because $M$ is big.

Relative basepoint freeness also gives relative generation of all sufficiently large consecutive multiples of $M$. Since $M$ is numerically trivial on every connected fibre, those multiples descend to line bundles on $Y$; their difference gives the unscaled Cartier descent $M=g^*A$. The ample-model construction makes $A$ ample.

For the indicated $t$,

$$
K_W+tB=tM+(1-2t)K_W.
\tag{4}
$$

Over $Y$, this is a negative multiple of $K_W$. The [adopted log minimal-model theorem](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) applies to this actual effective klt boundary in its relative form. The resulting steps are $M$-neutral. The fixed Cartier divisor $A$ pulls back on every model, so integrality of $M$ is preserved. $\square$

In the retained section-atomic scope, with $r=h^0(H)\ge8$, the initial map $g$ is small. To see this, the degree-zero semistable normal bundle gives

$$
h^0\bigl(C,H|_C\otimes\operatorname{Sym}^jN_{C/X}^*\bigr)=j+1
\qquad (j=0,1,2).
$$

The successive neighborhood sequences therefore give $h^0(HI_C^3)\ge r-6\ge2$. Section atomicity prevents this system from having a fixed source prime. The supplied divisor of exact multiplicity three ensures that the strict system on $W$ does not have $E$ as a fixed prime either.

Every $g$-contracted curve $\Gamma$ has $K_W\Gamma=\pi^*H\Gamma>0$: a positive-dimensional $\pi$-fibre has $M$-degree one and cannot be $g$-contracted. If $g$ contracted a prime surface, curves in its fibres would cover that surface and every member of $|B|$ would have negative degree on them, because $B=M-2K_W$. That surface would be a fixed prime of $|B|$, a contradiction. Hence the program starts from a small contraction.

This construction does not give global nefness of $Q$. Formula (4), even on a globally nef endpoint, controls only

$$
M-cK,\qquad c=2-\frac1t<\frac12,
$$

whereas $Q$ requires $c=1$. Relative nefness is weaker still. Nor does a general log flip in this program automatically have the Francia local type or a uniform index.

### A Du Val member supplies another boundary

There is a second projectivity criterion. Suppose an actual member $S\in|Q|$ is a normal Du Val surface and $|Q|$ has no fixed prime. Then the base-ideal pair $(W,\mathfrak b_{|Q|}^{\,1})$ is klt. Indeed inversion of adjunction makes $(W,S)$ plt. Every exceptional valuation has

$$
A_W(v)-v(\mathfrak b_{|Q|})\ge A_W(v)-v(S)>0,
$$

while every prime divisor on $W$ has base-ideal order zero. A log resolution of the ideal therefore gives $\operatorname{lct}(\mathfrak b_{|Q|})>1$.

Choose a rational $t$ strictly between one and that threshold. Averaging sufficiently many general members of $|Q|$ supplies effective klt rational boundaries $B_0\sim_{\mathbf Q}Q$ and $B_t\sim_{\mathbf Q}tQ$. On a log resolution their moving parts are general and their fixed valuation orders are those of the base ideal. Consequently

$$
K_W+B_0\sim_{\mathbf Q}M,\qquad
K_W+B_t\sim_{\mathbf Q}tM+(1-t)K_W.
$$

The first identity proves semiampleness and Cartier descent of $M$ as above. The second gives an actual relative anti-canonical klt program. The contraction is small by the same fixed-prime argument, now applied to $|Q|$.

In the retained atomic scope, $h^0(HI_C^2)\ge r-3\ge2$, so this source ideal system has no fixed prime. The actual integral Du Val member ensures that $E$ is not fixed after taking strict transforms. Thus the no-fixed-prime requirement is available whenever that member is supplied. This gate does not require a global lc cubic, but it still does not assert existence of a Du Val member.

## The inherited cubic only supplies a local gate

The actual fourth-order system on the ordinary point graph and the preceding global boundary are different objects. A source section

$$
G\in H^0(X,H I_C^3)\cap H^0(X,H I_p^4)
$$

has strict transform $B\in|\pi^*H-3E|$ on the curve blowup, but its strict transform on the ordinary point graph has class $\pi_p^*H-4E_p$. Conditions or lc statements on the latter cannot be copied to the former without the birational comparison and its full exceptional boundary.

There is a useful direct local statement. Suppose the leading cubic along $C$ is $\sigma F$, where $\sigma$ is the degree-one section of $\mathcal O_C(p)$ and the binary cubic $F$ is squarefree. Then $(W,B)$ is lc on a neighborhood of $E$. Away from the fibre over $p$, the strict divisor is smooth at its intersection with $E$. Over $p$, near a simple root of $F$, choose coordinates so its equation has the form

$$
t z+e\,Q(t,e,z)+\text{higher terms}=0,
\tag{5}
$$

with the coefficient of $tz$ a unit. If the linear term in $e$ is nonzero the divisor is smooth. Otherwise its quadratic part has rank at least two. The analytic splitting lemma reduces its equation to $uv+h(e)$: it is a Du Val $A$ surface singularity when $h\ne0$, or a normal-crossing union when $h=0$. Both give an lc reduced boundary. At other points of that exceptional fibre, the coefficient of $t$ is nonzero.

Thus the point collision does not remove the local lc property. It does not settle singularities away from $E$, where other base curves or isolated points of the actual global system may remain. The global hypothesis used in (3) is not currently a consequence of this local calculation.

## A projective inverse Francia flip and its costs

Assume an actual projective contraction of a curve in (2), with the elementary Francia germ, has been supplied—for example as an appropriate isolated extremal step of the preceding program. The explicit construction in [Debarre, *Introduction to Mori Theory*, Example 8.20, pp.86–87](https://www.math.ens.psl.eu/~debarre/M2.pdf#page=86) blows up the $(-1,-2)$ curve, flops the negative section of the exceptional $\mathbb F_1$, and contracts the resulting plane with normal bundle $\mathcal O_{\mathbf P^2}(-2)$.

The inverse flip produces one terminal quotient point of type $\frac12(1,1,1)$ and a new rational curve $\widehat D^-$ with

$$
M^-\widehat D^-=0,\qquad K_{W^-}\widehat D^-=-\frac12.
$$

Since $M$ comes from the common contraction, $M^-$ remains Cartier nef-big and has the same complete section ring. The transformed $Q^-=M^--K_{W^-}$ has degree $1/2$ on the new curve. It has exact Cartier index two there. Its local sign has improved, but neither integrality nor global nefness follows.

For $k$ disjoint operations of exactly this type, the mixed intersections involving $M$ are unchanged, while

$$
K_{W^-}^3=-\frac k2,\qquad
\boxed{(Q^-)^3=V-12+\frac k2.}
\tag{6}
$$

Indeed blowing up a $(-1,-2)$ curve of canonical degree one changes $K^3$ by $-3(1)-(-3)=0$. The subsequent Atiyah flop is $K$-trivial, and contraction of the plane with discrepancy $1/2$ changes $K^3$ by $-(1/2)^3\cdot4=-1/2$.

Small modification preserves all reflexive section spaces of the corresponding divisors. In particular it does not create additional sections of $mQ$; odd multiples remain non-Cartier at the new quotient points.

If $Q^-$ is globally nef, effectivity of the transported canonical divisor gives

$$
0\le K_{W^-}(Q^-)^2=4-\frac k2,
\qquad k\le8.
\tag{7}
$$

This is a conditional budget, not a construction or a proof of global nefness.

## The quartic limits the ordinary rational wall

Retain one reduced base point $p$, and an actual $G\in H^0(HI_p^4)\cap H^0(HI_C^3)$ whose quartic leading form $G_4$ on $E_p\simeq\mathbf P^2$ has an ordinary triple point at the tangent direction $q_C$. Equivalently its tangent cone there is a squarefree cubic.

Let $D$ be a smooth rational degree-one curve through $p$, transverse to $C$, with $N_{D/X}=\mathcal O(-1)^{\oplus2}$. The restriction of $G$ to $D$ vanishes. Its first normal leading term would belong to

$$
H^0\bigl(D,H|_D\otimes N_{D/X}^*(-3p)\bigr)
=H^0\bigl(\mathbf P^1,\mathcal O(-1)^{\oplus2}\bigr)=0.
$$

Thus $G$ vanishes at least twice along $D$. On the point blowup, the strict curve has normal bundle $\mathcal O(-2)^{\oplus2}$, and the strict divisor has multiplicity at least two along it. Consequently

$$
\operatorname{mult}_{q_D}(G_4)\ge2.
$$

The line through $q_C$ and $q_D$ meets this quartic with multiplicity at least $3+2$, so it is a component. Squarefreeness of the cubic tangent cone at $q_C$ makes every such line factor simple, and there are at most three of them. After removing one forced line, the residual cubic meets that line at $q_C$ with multiplicity at least two, leaving intersection length at most one away from $q_C$. It can therefore support at most one wall point. Hence

$$
\boxed{\#\{\text{distinct ordinary wall directions }q_D\}\le3.}
\tag{8}
$$

In the precise single-base-point, ample, $r\ge11$, $V>9$ fibre-classification scope of [elliptic-second-threshold.md](elliptic-second-threshold.md), distinct rational first-image wall fibres have distinct tangent directions. The exceptional plane maps by a linear embedding, and two degree-one components in the same fibre would violate the complete fibre-cycle budget one. In that supplied scope, (8) bounds the actual $(-1,-1)$ rational walls by three. Outside it, (8) bounds directions and does not by itself exclude several curves with the same direction.

In the same supplied scope these ordinary walls become disjoint on $W$. Distinct first-image fibres are disjoint away from $p$. The preceding residual-cubic argument also puts their tangent points on distinct lines through $q_C$. Projection from $q_C$ identifies those lines with distinct points of $\mathbf P(N_{C/X,p})$, so their strict transforms meet the exceptional fibre of the curve blowup at different points. Thus the disjoint correction formula (6) applies if projective inverse Francia contractions of these curves are actually produced.

Other source normal types, such as $(0,-2)$ and $(1,-3)$, are not counted by this argument. Their first normal leading sections have different degrees, and the forced double-point conclusion need not hold.

## A different attachment is excluded by the odd cubic

There is a separate off-base-point exclusion. Assume $N_{C/X}=P\oplus P^{-1}$, with $P$ nontrivial of order three, and that the actual first normal map of $U=H^0(HI_C)$ is surjective onto $H^0(N_{C/X}^*\otimes\mathcal O_C(p))$. Let an integral degree-one curve $D\ne C$ belong to $\operatorname{Bs}(U)$ and meet $C$ transversely at a smooth point $q\ne p$.

The two degree-one summands of $N_{C/X}^*\otimes\mathcal O_C(p)$ have distinct single zeros $q_+,q_-$. Since every section of $U$ vanishes on $D$, its first normal forms annihilate the normal tangent of $D$ at $q$. Therefore $q$ is one of these two zeros and that tangent is a coordinate axis in the splitting.

For the actual cubic section above, the extra vanishing at $p$ makes its leading term a section of $\operatorname{Sym}^3N_{C/X}^*$, necessarily of the form $a x^3+b y^3$. Squarefreeness gives $ab\ne0$. At $q\ne p$, the factor $\sigma$ is nonzero, so this cubic does not vanish on either coordinate axis. But $G|_D$ has degree one and vanishes to order at least three at $q$, hence is identically zero. Its leading coefficient must vanish on the tangent of $D$, a contradiction.

This excludes that specified subsystem-base attachment. It does not exclude a line through the raw image of $C$ that is not contained in $\operatorname{Bs}(U)$, nor the through-$p$ walls treated in (8).

## An integral local repair on a smooth model

The index-two flip is not the only local operation. Blow up the curve $\widehat D$ from (2):

$$
\rho:W_1\longrightarrow W,\qquad
R=\rho^*Q-F.
$$

Then $R$ is integral Cartier, and on $F=\mathbf P(\mathcal O(1)\oplus\mathcal O(2))$,

$$
R|_F=\mathcal O_F(1)\otimes\mathcal O_{\mathbf P^1}(-1)
$$

is nef, with section degrees zero and one. The exact identities are

$$
\boxed{
R^3=V-12,\qquad K_{W_1}+R=\rho^*M,\qquad
\operatorname{vol}(K_{W_1}+R)=V-3.
}
\tag{9}
$$

If $R$ is globally nef, (9) is an actual smooth admissible adjoint pair of volume $V-3$. The exceptional-surface check alone does not prove this: a curve outside $F$ loses its intersection multiplicity with $\widehat D$, so new walls can appear.

In the inverse-Francia diagram, this $R$ is unchanged through the intermediate $R$-trivial flop. On the plane contracted to the index-two point it restricts to $\mathcal O_{\mathbf P^2}(1)$. If $h$ denotes that final contraction, then

$$
R=h^*Q^--\frac12\mathbf P^2.
$$

Thus the smooth integral repair retains the exceptional half-index correction that disappears on the singular flip model. It is not contradicted by the index obstruction; global nefness is the separate requirement.

The companion [surface-reflection repair](elliptic-surface-reflection.md) makes these local repairs into a finite global sequence. Its seventh-batch [Du Val extension](elliptic-du-val-repair.md) now works directly with an actual integral normal Du Val member. It blows up smooth images of canonical-null roots, with the full effective ideal-root correction on the fixed minimal resolution. Ordinary ambient point resolution would instead subtract twice the exceptional divisor and lower its strict-transform cube by eight at each point blowup; that different operation is still not used with unchanged intersection estimates.

No global lc cubic, smooth member, projective Francia contraction, or global nef repair is asserted merely from the existence of the rational curve in (2). The results above give actual programs or competitors precisely when their additional gates are supplied.
