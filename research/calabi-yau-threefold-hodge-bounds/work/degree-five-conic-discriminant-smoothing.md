# Discriminant smoothing of a degree-five conic contraction

Date: 2026-10-25. Status: new deduction from canonical Calabi–Yau unobstructedness, the normalized conic tangent map, and analytic control of an actual deformation arc. The result constructs a smoothing of the same target in the nonresonant degree-five case, without passing through a partial resolution. It also fixes the Hodge change of every actual smoothing. The separate [resonance obstruction](degree-five-conic-resonance-obstruction.md) proves that the repeated-root configurations have no smoothing, giving the exact criterion below.

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume that its entire exceptional locus is a smooth rational divisor $E$, that $g(E)=C\simeq\mathbf P^1$, and that $g$ is the blowup of the reduced curve $C$ in a target with canonical hypersurface singularities. Suppose

$$
E^3=5,\qquad \rho=\rho(X/Z)\in\{2,3\}.
\tag{1}
$$

The conic bundle $E\to C$ has three simple degenerate fibres. Identify their base points with $0,1,\infty$, choose a component labelling, and set

$$
f=[\ell_i^+]+[\ell_i^-],\qquad
v_i=[\ell_i^+]-[\ell_i^-],\qquad
W=\ker\left(\mathbf C^3\longrightarrow N_1(X)\otimes\mathbf C,
\ (\tau_0,\tau_1,\tau_\infty)\longmapsto\sum_i\tau_i v_i\right).
\tag{2}
$$

Normalize the local torsion coordinates using one global holomorphic three-form, as in [degree-six-conic-quadratic-relation.md](degree-six-conic-quadratic-relation.md#a-single-volume-form-fixes-the-torsion-scale). Then $W$ is exactly the space of extra global tangent directions and $\dim W=4-\rho$.

Define

$$
\begin{aligned}
\Delta(\tau)
={}&(\tau_1-\tau_0-\tau_\infty)
(\tau_1+\tau_0+\tau_\infty)\\
&\cdot(\tau_1-\tau_0+\tau_\infty)
(\tau_1+\tau_0-\tau_\infty).
\end{aligned}
\tag{3}
$$

The following statements hold.

* The full analytic deformation space $\operatorname{Def}(Z)$ is smooth of dimension $h^{2,1}(X)+4-\rho$, without a primitivity assumption.
* If $\Delta|_W$ is not identically zero, $Z$ has an actual projective smoothing. More precisely, every sufficiently small analytic deformation arc whose extra tangent vector $\tau\in W$ satisfies $\Delta(\tau)\ne0$ smooths $Z$.
* Whenever $Z$ has any actual projective smoothing $T$, its Hodge change is exactly

$$
\boxed{
\Delta h^{1,1}=-\rho,\qquad
\Delta h^{2,1}=4-\rho,\qquad
\Delta S=4-2\rho.
}
\tag{4}
$$

Thus the constructed rank-two smoothing is Hodge neutral, and the rank-three smoothing loses exactly two in the Hodge sum. If $g$ lies over a carried full-ring contraction whose fibres have dimension at most one, the [degree-five specialization theorem](degree-five-conic-null-prime-decrease.md) decreases the null-prime count by at least one, with no incidence condition on the surviving primes. Under the accepted minimum-transport hypotheses, this is an actual minimum-preserving step with cost at most two.

The hypothesis $\Delta|_W\not\equiv0$ has an explicit curve-class meaning.

* If $\rho=2$, write $v_i=a_i v$ for a nonzero common vector $v$. The hypothesis fails exactly when $(a_0:a_1:a_\infty)$ is one of the four signed points $(\pm1:\pm1:\pm1)$. Equivalently, failure means all three unordered pairs of component classes coincide. A zero coefficient $a_i$ is allowed in the smoothing theorem.
* If $\rho=3$, the $v_i$ span a plane. Let $\lambda\ne0$ generate their unique relation, $\sum_i\lambda_i v_i=0$. The hypothesis is precisely $\Delta(\lambda)\ne0$, or that no signed sum $\pm\lambda_0\pm\lambda_1\pm\lambda_\infty$ vanishes. Zero entries of $\lambda$ are permitted.

The companion [resonance theorem](degree-five-conic-resonance-obstruction.md#result) proves the converse by an actual nearby small contraction and open versality. Thus, in the stated smooth degree-five scope, $Z$ is smoothable if and only if $\Delta|_W\not\equiv0$. Nonsmoothability in the repeated-root case is not inferred from the vanishing discriminant alone.

## Unobstructedness does not require primitivity

Let $D=0+1+\infty$. The free quotient of the hypersurface deformation sheaf is

$$
L=K_C^2(D)\simeq\mathcal O_C(-1),
\tag{5}
$$

and its torsion is a length-one skyscraper sheaf at each of the three special points. Consequently

$$
H^1(Z,\mathcal T_Z^1)=0.
\tag{6}
$$

Because the target is locally a hypersurface, its local higher cotangent obstruction sheaves vanish. Completing along the curve, the local-to-global sequence gives

$$
T^2_{\mathrm{loc}}
=\operatorname{Ext}^2_Z(\Omega_Z^1,\mathcal O_{\widehat Z})
=H^1(Z,\mathcal T_Z^1)=0.
\tag{7}
$$

[Gross, *Deforming Calabi–Yau Threefolds*, Theorem 2.2 and Remark 2.17 in the 2025 revision](https://arxiv.org/pdf/alg-geom/9506022#page=15), makes (7) an unobstructedness criterion for a projective canonical Calabi–Yau threefold. It does not require a primitive contraction or a $\mathbf Q$-factorial target. This is the same input used in Step 1 of [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.7](https://arxiv.org/pdf/alg-geom/9512002#page=14). The revision's Remark 2.17 replaces the earlier numbering used there.

The accepted [conic tangent-rank theorem](nonprimitive-conic-tangent-rank.md#exact-tangent-excess) gives

$$
\dim T\operatorname{Def}(Z)=h^{2,1}(X)+4-\rho.
\tag{8}
$$

Together, (7)–(8) prove the first assertion. In particular every tangent vector integrates to an analytic arc in the deformation base. This assertion alone does not make its general target smooth; the next argument supplies that missing step for $\Delta\ne0$.

## Normalized tangent space and transverse section

The normalized local computation from the degree-six note applies independently at each simple degenerate fibre. In volume-normalized coordinates the target equation and its torsion parameter are

$$
F_i=x_i y_i-t_i z_i^2,\qquad F_i+\tau_i z_i,
\tag{9}
$$

and the free deformation frame satisfies

$$
e_i\longmapsto4\frac{(dt_i)^2}{t_i}
\quad\text{under }L\simeq K_C^2(D).
\tag{10}
$$

The local cotangent resolutions and their Koszul traces are unchanged when a third fibre is present. For any ambient divisor $A$ with $A\cdot f=0$, the local-to-global lifting obstruction pairs as

$$
-\frac12\sum_i\tau_i A\cdot v_i.
$$

Since $E\cdot v_i=0$ and $E\cdot f=-2$, its vanishing modulo the general-fibre class is exactly $\sum_i\tau_i v_i=0$. Thus the actual extra tangent space is $W$ in (2), with no independently adjustable local weights.

Completing the square in (9) produces the second-order principal part

$$
\frac{\tau_i^2e_i}{4t_i}
\longmapsto\tau_i^2\frac{(dt_i)^2}{t_i^2}.
\tag{11}
$$

Here the boundary obstruction vanishes because $H^1(L)=0$. More is true: since $H^0(L)=0$ as well, the sequence

$$
0\longrightarrow L\longrightarrow L(D)
\longrightarrow L(D)|_D\longrightarrow0
$$

shows that these three principal parts determine a unique section

$$
s_\tau\in H^0(C,L(D))=H^0(C,K_C^2(2D))\simeq H^0(\mathbf P^1,\mathcal O(2)).
\tag{12}
$$

For an actual deformation arc with first-order torsion vector $\tau$, this is its second-order transverse smoothing section on $C\setminus D$. Locally trivial first-order changes contribute no free-quotient mixed term, by the accepted principal-part calculation. Changing a second-order lift could change the section only by a global section of $L$, which is zero. Thus $s_\tau$ depends only on the extra tangent vector, not on the chosen integration or its locally trivial tangent part.

## The quadratic polynomial

Use $t$ on $\mathbf P^1$, with local coordinates $t,t-1,w=1/t$ at the marked points. The unique section (12) is

$$
\boxed{
s_\tau=
\frac{P_\tau(t)}{t^2(t-1)^2}(dt)^2,
\qquad
P_\tau(t)=\tau_\infty^2t^2+
(\tau_1^2-\tau_0^2-\tau_\infty^2)t+\tau_0^2.
}
\tag{13}
$$

Indeed its double-pole coefficients at $0,1,\infty$ are respectively $P_\tau(0)=\tau_0^2$, $P_\tau(1)=\tau_1^2$, and the leading coefficient $\tau_\infty^2$. These are exactly (11), including the point at infinity.

Homogenizing gives the binary quadratic

$$
Q_\tau(X,Y)=\tau_\infty^2X^2+
(\tau_1^2-\tau_0^2-\tau_\infty^2)XY+\tau_0^2Y^2.
$$

Its discriminant is

$$
(\tau_1^2-\tau_0^2-\tau_\infty^2)^2-4\tau_0^2\tau_\infty^2
=\Delta(\tau),
\tag{14}
$$

with the factorization (3). Thus $s_\tau$, as a section of $L(D)\simeq\mathcal O(2)$, has two simple zeros exactly when $\Delta(\tau)\ne0$.

No condition that all three $\tau_i$ be nonzero is necessary. For example, if $\tau_0=0$, then $s_\tau$ is regular as a section of $L$ at $0$, and

$$
(s_\tau/e_0)(0)=\frac{\tau_1^2-\tau_\infty^2}{4},
\qquad
\Delta=16(s_\tau/e_0)(0)^2.
\tag{15}
$$

The corresponding values at $1$ and $\infty$ are $(\tau_\infty^2-\tau_0^2)/4$ and $(\tau_1^2-\tau_0^2)/4$. Hence squarefreeness gives a nonzero regular free coefficient at every marked point where its first-order torsion parameter vanishes.

Since $W$ is a linear space over $\mathbf C$, the product (3) vanishes identically on it precisely when $W$ is contained in one of its four linear factors. For a rank-two contraction, $W$ is the plane $\sum_i a_i\tau_i=0$; containment is equality, giving the signed coefficient criterion in the result. For rank three, $W=\mathbf C\lambda$, giving the stated signed-sum criterion. These are criteria for the full component-class arrangement, not a calculation for an isolated example.

## A squarefree section gives an actual smoothing

Take $\tau\in W$ with $\Delta(\tau)\ne0$ and choose any analytic deformation arc with that tangent vector, which exists by unobstructedness. Let its parameter be $\epsilon$. We show that all sufficiently small nonzero fibres are smooth near the original singular curve. The rest of the compact target was smooth already, so openness of smoothness then handles its complement.

At an unmarked point of $C$, the transverse quadratic form is nondegenerate. The parameterized analytic Morse lemma in the three normal variables puts the family locally in the form

$$
xy-z^2+a(t,\epsilon)=0,
\qquad
a(t,\epsilon)=\epsilon^2 a_2(t)+O(\epsilon^3),
\tag{16}
$$

where $a_2$ represents $s_\tau$ in the local free frame. There is no first-order free term because $H^0(L)=0$. A singular point requires $a=\partial_ta=0$. A sequence of such points approaching the central curve would, after division by $\epsilon^2$, limit to a common zero of $a_2$ and $a_2'$. This is impossible at an unmarked point because (14) makes every zero simple. The argument also covers points where $a_2$ is nonzero.

At a marked point, use (9). The first-order deformation class is precisely $\tau_i z_i$; first-order Jacobian terms are removed by coordinate changes. The parameterized Morse lemma in $x_i,y_i$ then gives

$$
xy-tz^2+\epsilon\tau_i z+\epsilon^2 A(z,t,\epsilon)=0
\tag{17}
$$

for an analytic $A$. We consider both possibilities for $\tau_i$.

If $\tau_i\ne0$, suppose there were singular points approaching $(z,t,\epsilon)=(0,0,0)$ with $\epsilon\ne0$. The $t$ derivative of (17) gives $z^2=\epsilon^2 A_t$, hence $z=O(\epsilon)$. Dividing its $z$ derivative by $\epsilon$ then gives

$$
-2t(z/\epsilon)+\tau_i+\epsilon A_z=0,
$$

which limits to $\tau_i=0$, a contradiction.

If $\tau_i=0$, (15) and its analogues give

$$
A(0,0,0)=(s_\tau/e_i)(p_i)\ne0.
\tag{18}
$$

Again the $t$ derivative forces $z=O(\epsilon)$. Dividing the equation in (17), with $x=y=0$ at a singular point, by $\epsilon^2$ gives

$$
-t(z/\epsilon)^2+A(z,t,\epsilon)=0,
$$

whose limit contradicts (18). Thus the family is smooth near this marked point as well.

Compactness of $C$ makes these local exclusions uniform after shrinking the disk. They prove smoothness of the general target itself. No use is made of the nonprimitive partial-resolution conclusion in Gross's Theorem 1.9. Because $Z$ has rational singularities and $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$, an ample Cartier line bundle extends across the disk and remains ample on nearby fibres. The resulting smoothing is projective; the Calabi–Yau and strict cohomological conditions persist.

## Hodge change on every actual smoothing

Let $T$ be any actual sufficiently small smooth fibre, without a condition on the first nonzero tangent direction of its arc. Put

$$
\delta=h^{1,1}(X)-h^{1,1}(T),\qquad
G=h^{2,1}(T)-h^{2,1}(X).
$$

The accepted nonprimitive conic Euler calculation gives

$$
e(X)-e(T)=28-4E^3=8,\qquad \delta+G=4.
\tag{19}
$$

Cartier Picard extension gives $\delta\le\rho$. Therefore $G\ge4-\rho$. On the other hand, openness of versality makes the nearby smooth deformation tangent space a quotient of the tangent space of the smooth base (8). Hence

$$
h^{2,1}(T)\le h^{2,1}(X)+4-\rho,
$$

or $G\le4-\rho$. Equality holds in both inequalities, proving (4). In particular the relative Picard loss is exactly $\rho$ whenever an actual smoothing exists here. The comparison does not assume that the central target is $\mathbf Q$-factorial.

The Euler and Picard inputs are [nonprimitive-conic-smoothing-hodge-cost.md](nonprimitive-conic-smoothing-hodge-cost.md#picard-extension-and-the-uniform-cost). This argument sharpens its conditional cost estimate by using the newly established smooth deformation base; it does not replace the existence proof above.

## Carried polarization and remaining relation

Suppose $X\to Z\to Y$ lies over a carried full-ring model, the carried nef-big Cartier divisor descends to $Z$, and the fibres of $X\to Y$ have dimension at most one. For the nonresonant smoothing constructed above, [degree-five-conic-null-prime-decrease.md](degree-five-conic-null-prime-decrease.md#result) proves $e_t\le e-1$ even when surviving null primes contain the contracted curve. The proof uses the nonsquare transverse coefficient, rational factoriality after finite parameter base change, and four-dimensional parafactoriality; it imposes no incidence or disjointness condition.

The accepted [Cartier polarization extension](relative-null-prime-exposure-and-polarization.md#extend-the-carried-cartier-polarization) and [reflexive-floor transport](reflexive-floor-polarization-transport.md) preserve the carried data and actual minimum under their stated nonfibred-source and volume hypotheses. This yields an actual admissible step with null-prime count decreasing by at least one and Hodge loss at most two. The note does not produce the conic-blowup model from an arbitrary chamber configuration; it supplies the actual smoothing once that model exists and its relation space passes (3).

If $\Delta|_W\equiv0$, unobstructedness still holds, but the first transverse section has a repeated zero. The [resonance obstruction](degree-five-conic-resonance-obstruction.md) now shows that every nearby target remains singular. Its small-face construction nevertheless removes the exceptional divisor direction with Hodge cost at most one, leaving a nontrivial small target. Thus the primitive degree-five smoothability theorem does not extend to all nonprimitive targets, while the two complementary constructions provide an actual directed step throughout the stated smooth degree-five scope.
