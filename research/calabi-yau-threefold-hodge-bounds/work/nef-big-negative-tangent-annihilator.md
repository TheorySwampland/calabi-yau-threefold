# Nef-big negative tangent annihilator

Date: 2026-10-23. Status: new extension of the ambient HN argument to a nef and big polarization, using the precise nef Bogomolov inequality; pending separate mathematical review. The rank-one last quotient and the actual divisor quotient survive. The determinant remains nonzero but may have zero polarization degree. That null branch has a two-step HN filtration and is supported on divisors exceptional for the ample-model contraction.

## Result

Let $X$ be a smooth complex projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be a nef and big integral divisor. Write

$$
V=H^3>0,\qquad c=c_2(X)H\ge0.
$$

Let $m\ge2$ be an integer. Suppose

$$
0\ne\xi\in H^1(X,T_X(-mH)),
\qquad c<\frac{m^2}{4}V.
\tag{1}
$$

Then the complete HN filtration of the extension of $\Omega_X^1$ by $\mathcal O_X(-mH)$, using slope $\mu_H(G)=H^2c_1(G)/\operatorname{rk}G$, has a rank-one last factor. Its rank-three penultimate prefix supplies a nonzero effective Cartier divisor $D$ and a section $d$ defining it, with

$$
\boxed{
d\xi=0,\qquad
\Omega_X^1\longrightarrow\mathcal O_D(D-mH)
\text{ generically surjective on every component of }D.
}
\tag{2}
$$

The first equality is in $H^1(X,T_X(D-mH))$. Generic surjectivity retains the entire multiplicity of each component. Its degree satisfies

$$
\boxed{
0\le t:=\frac{H^2D}{V}
\le\frac{m-\sqrt{m^2-4c/V}}2<\frac m2,
\qquad \frac cV\ge mt-t^2.
}
\tag{3}
$$

In particular $e=H^2D$ is an integer in the exact interval

$$
0\le e\le
\left\lfloor\frac{V}{2}\left(m-\sqrt{m^2-4c/V}\right)\right\rfloor.
\tag{4}
$$

For $c<(m-1)V$, the alternatives are

$$
\boxed{
\begin{array}{ll}
0<e<V,&(m-1)e<c;\\
e=0,&D>0\text{ is supported on exceptional prime divisors.}
\end{array}
}
\tag{5}
$$

The exceptional locus is that of the semiample contraction associated to $H$. No minimum-volume, Picard-rank, strictness, or global-generation hypothesis is used in (1)–(5). The first line may contain additional degree-zero components. The two branches are distinguished by the degree of the whole divisor, not by an assumption that its support is uniformly positive or null.

## Nef slope and ample perturbation

Fix an ample integral divisor $P$ and put $A_\varepsilon=H+\varepsilon P$, for rational $\varepsilon>0$. The Ricci-flat metric makes $\Omega_X^1$ and $T_X$ slope polystable of slope zero for $A_\varepsilon$. For any fixed subsheaf $B$ of either bundle,

$$
A_\varepsilon^2c_1(B)\le0.
$$

Passing to $\varepsilon=0$ proves $H^2$-slope semistability. This argument asserts semistability, not polystability at the nef boundary. It also gives $c\ge0$ by taking the limit of the cotangent Bogomolov inequality.

The needed boundary theorem is [Langer, *On Boundedness of Semistable Sheaves* (2022), Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11): for a slope-semistable torsion-free sheaf with respect to the nef pair $(H,H)$,

$$
\Delta(G)H\ge0,
\qquad \Delta(G)=2r\,c_2(G)-(r-1)c_1(G)^2.
\tag{6}
$$

The product $H^2$ is numerically nontrivial because $H^3>0$. The same source, §2.1, treats attained extreme slopes for nef products. Choosing a saturated maximal-rank subsheaf of maximal slope and proceeding through the torsion-free quotient gives the usual complete HN filtration with strictly decreasing slopes. Section 2.2 supplies nef Hodge index. In the present notation it reads

$$
\delta(B):=\frac{(H^2B)^2}{V}-HB^2\ge0
\quad\text{for every divisor class }B.
\tag{7}
$$

Alternatively, the slope-polynomial argument in [Langer, *Semistable sheaves in positive characteristic* (2004), §3.6, pp.263–264](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf#page=13) shows that the filtration for $A_\varepsilon$ is constant for sufficiently small positive $\varepsilon$. This application of that argument does not require the extension to be $H^2$-semistable: each coefficient of the slope polynomial has a discrete, bounded-above range, giving one saturated maximal-rank subsheaf that maximizes the slope for every sufficiently small $\varepsilon$; repeat on its quotient. Each fixed graded factor becomes $H^2$-semistable on taking the limit. Merging equal limiting slopes therefore gives the $H^2$-HN filtration. The proof below uses this unperturbed nef filtration and (6), without identifying the two complete filtrations.

## The final rank and the degree budget

Represent $\xi$ by the nonsplit vector-bundle extension

$$
0\longrightarrow L:=\mathcal O_X(-mH)
\longrightarrow\mathcal E
\longrightarrow\Omega_X^1
\longrightarrow0.
\tag{8}
$$

We have $\Delta(\mathcal E)H=8c-3m^2V<0$, so (6) makes $\mathcal E$ unstable. Every proper saturated HN prefix $\mathcal E_i$ maps injectively to $\Omega_X^1$. Otherwise its rank-one kernel lies in $L$ and has degree at most $-mV$, while its image has degree at most zero. For $k=\operatorname{rk}\mathcal E_i<4$, this gives

$$
\mu_H(\mathcal E_i)\le-\frac{mV}{k}
<-\frac{mV}{4}=\mu_H(\mathcal E),
$$

contradicting the slope of a proper HN prefix. Nefness suffices for the degree comparison with a subsheaf of $L$. A generic injection is a sheaf injection here because the prefix is torsion free.

For the HN factors $G_i$, set

$$
r_i=\operatorname{rk}G_i,\qquad
x_i=-\frac{\mu_H(G_i)}V.
$$

The first prefix injects into the semistable cotangent bundle, so the strictly increasing $x_i$ are nonnegative. They satisfy

$$
\sum_i r_i=4,\qquad\sum_i r_ix_i=m.
$$

Writing $B_i=c_1(G_i)$ and $\delta_i=\delta(B_i)$, additivity of the Chern character gives the same exact identity as in the [ample calculation](ambient-negative-tangent-annihilator.md#a-scalar-discriminant-budget):

$$
\boxed{
\frac cV=
\frac12\left(m^2-\sum_i r_ix_i^2\right)
+\frac1{2V}\sum_i\frac{\delta_i+\Delta(G_i)H}{r_i}.
}
\tag{9}
$$

All terms in the final sum are nonnegative by (6)–(7). If the last rank were at least two, then $x_\ell\le m/2$ and $\sum_i r_ix_i^2\le m^2/2$. Equation (9) would give $c/V\ge m^2/4$, contradicting (1). Thus $G_\ell$ has rank one.

Consequently the stabilized ample filtration also has a rank-one last factor and the same rank-three penultimate prefix: refinement cannot split a rank-one factor, and its limiting slope is separated from every preceding factor. Thus the ample perturbation retains an actual fixed subsheaf and divisor; no limiting argument for a varying sequence of determinants is needed.

The saturated rank-three prefix $\mathcal F=\mathcal E_{\ell-1}$ is reflexive and injects with full generic rank into $\Omega_X^1$. The determinant defines $\det\mathcal F=\mathcal O_X(-D)$ with $D\ge0$. If the divisor were zero, the injection would be an isomorphism in codimension one and hence everywhere by reflexivity. It would split (8). Therefore $D>0$, even when $H^2D=0$.

Now

$$
\sum_{i<\ell}r_ix_i=t\ge0,\qquad x_\ell=m-t.
$$

If $t\ge m/2$, the preceding estimate again contradicts (1), so $t<m/2$. Nonnegativity gives $\sum_{i<\ell}r_ix_i^2\le t^2$. Substituting in (9) yields $c/V\ge mt-t^2$ and then (3)–(4). When $c<(m-1)V$, comparison with the value at $t=1$ gives $t<1$. For $t>0$, the strict inequality $mt-t^2>(m-1)t$ gives the positive-degree line of (5).

## The actual divisor quotient

The rank-one torsion-free quotient is

$$
Q=\mathcal E/\mathcal F
=\mathcal I_Z\otimes\mathcal O_X(D-mH),
\qquad\operatorname{codim}Z\ge2.
\tag{10}
$$

The composite $L\to Q\hookrightarrow Q^{**}$ is nonzero because $\mathcal F\cap L=0$. It is multiplication by a section $d\in H^0(X,D)$. At every codimension-one point its zero order equals the determinant order of $\mathcal F\to\Omega_X^1$, so its divisor is exactly $D$.

The morphism $\mathcal E\to Q^{**}$ extends this multiplication, making the pushout extension class $d\xi$ zero. Reducing it modulo $d$ yields (2). At a component of multiplicity $a$, $Q$ is locally free at its generic DVR and the surjection $\mathcal E\to Q$ stays surjective modulo the parameter to power $a$. Thus the resulting morphism to $\mathcal O_D(D-mH)$ retains nonreduced surjectivity. No positivity is used in this step.

Since $H^2(D-mH)=(t-m)V<0$ and $T_X$ is $H^2$-semistable, $H^0(X,T_X(D-mH))=0$. The divisor exact sequence identifies

$$
\ker\!\left(d:H^1(X,T_X(-mH))\to H^1(X,T_X(D-mH))\right)
\simeq H^0\!\left(D,T_X(D-mH)|_D\right).
\tag{11}
$$

In particular $\xi$ restricts to zero on $X\setminus D$. This is an actual support statement on the smooth threefold, not just a numerical determinant condition.

## The null determinant

Suppose $H^2D=0$. Then every pre-last $x_i$ is zero. Strict HN slope decrease forces exactly two factors, of ranks $(3,1)$:

$$
0\subset\mathcal F\subset\mathcal E,
\qquad\mu_H(\mathcal F)=0,
\qquad\mu_H(Q)=-mV.
\tag{12}
$$

In particular $\mathcal F$ is now semistable, unlike an arbitrary rank-three prefix in the positive-degree branch. Let $[Z]_2$ denote the effective codimension-two cycle of $Z$ in (10). Equation (9), or the Chern class formula for (10), gives the exact nonnegative budget

$$
\boxed{
c=\frac{\Delta(\mathcal F)H}{6}
+\frac23(-HD^2)+H[Z]_2,
\qquad \Delta(\mathcal F)H\ge0,\quad HD^2\le0.
}
\tag{13}
$$

Thus $-HD^2\le3c/2$. If $c=0$, all three terms vanish. Neither $H^2D=0$ nor $HD^2=0$ implies $D=0$ for a nef and big $H$.

The base-point-free theorem gives a birational contraction $f:X\to Y$ with normal target, connected fibres, and $qH=f^*A$ for some positive integer $q$ and ample Cartier $A$; see the base-point-free input in [nef-big-fourfold-extension.md](nef-big-fourfold-extension.md#semiampleness-and-cartier-descent). For every prime $E$,

$$
q^2H^2E=A^2f_*E.
\tag{14}
$$

The right side is positive if $f(E)$ is a divisor and zero if $\dim f(E)\le1$. Effectivity and nefness therefore show that $H^2D=0$ holds exactly when every prime component of $D$ is exceptional. For every such $D$,

$$
f_*\mathcal O_X(nD)=\mathcal O_Y,
\qquad h^0(X,nD)=1\quad(n\ge0).
\tag{15}
$$

Indeed a rational function with poles allowed only on exceptional divisors is regular at all codimension-one points of the normal target and hence regular there. Equation (11) locates the class on this fixed exceptional support. If $f$ has no exceptional prime divisor, the null branch is impossible; the positive-degree branch must still be addressed unless (4) already forces $e=0$.

## Application to the actual minimum

In the strict nonfibred smooth-birational setting, suppose $H$ is the smooth nef representative of the actual minimum positive integral movable volume. The [minimum mixed-intersection inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) gives $H^2M\ge V$ for every nonzero integral movable class $M$. Hence every determinant in (5) satisfies $h^0(X,D)=1$: two sections would supply a nonzero moving part of degree at least $V$, contradicting $H^2D<V$.

This rigidity does not remove either branch. The [very ample curve exclusion](ambient-determinant-curve-exclusion.md) cannot be invoked for a general nef-big $H$. In particular it does not turn the null case into a positive-degree curve, and replacing $H$ by an ample perturbation does not provide a section in $|H|$. The new conclusion is the precise ambient reduction (2)–(5), with the exceptional residual described by (11)–(15). It does not assert nef-big negative tangent vanishing or an absolute Hodge bound.

The subsequent [positive prime-degree bound](minimum-selector-positive-prime-degree.md) gives $H^2E\ge r-3$ for every prime of positive degree, where $r=h^0(X,H)$. Combined with the exact quadratic in (3), it forces every HN determinant to be exceptional when $V\ge137$, $c\le2V+24$ and $m\ge7$. Writing $H=f^*A$, the [locally trivial weight cutoff](nef-big-locally-trivial-weight-cutoff.md) then proves $H^1(Y,T_Y(-mA))=0$ in this uniform range. Independently, the minimum-selector section exclusion rules out every divisor contracted to a point once $r\ge3$, so $f$ has fibres of dimension at most one and $R^2f_*\Omega_X^1=0$. The [local-tail calculation](nef-big-negative-weight-local-tail.md) consequently gives $H^1(X,T_X(-mH))=0$ for all sufficiently large $m$. This last onset is not yet uniform; it is not identified with the cutoff $m=7$ for the tangent sheaf on the ample model.
