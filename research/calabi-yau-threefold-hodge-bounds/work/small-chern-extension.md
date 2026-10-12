# Extension obstruction for a bidouble-cover section

Research date: 2026-10-12. This note supplies the extension condition missing from [small-chern-surface.md](small-chern-surface.md). The statements below are deductions in this investigation, with complete calculations. They concern simple bidouble covers of a quadric, rather than arbitrary canonical surfaces or arbitrary Calabi–Yau threefolds.

## Result

Let $Q=\mathbf P^1\times\mathbf P^1$, let $L_1=(a,b)$ and $L_2=(c,d)$ with all four integers at least two, and let $\pi:S\to Q$ be the smooth simple bidouble cover

\[
z^2=f,\qquad w^2=g,
\]

where $D_1=(f=0)\in|2L_1|$ and $D_2=(g=0)\in|2L_2|$ are smooth and transverse. Set

\[
M=K_Q+L_1+L_2=(a+c-2,b+d-2),\qquad
\kappa=c_2(S)-K_S^2.
\]

**Derived theorem.** If $\kappa<80$, then

\[
\boxed{H^0(S,T_S(-mK_S))=H^1(S,T_S(-mK_S))=0
\quad\text{for every }m\geq1.}
\tag{1}
\]

The canonical embedding of $S$ has no extension other than a projective cone. In particular, $S$ cannot be a hyperplane section of a smooth strict Calabi–Yau threefold. The threshold is sharp: a smooth strict Calabi–Yau threefold has such a hyperplane section with $\kappa=80$.

Consequently, if a very amply polarized smooth strict Calabi–Yau threefold $(X,H)$ has a smooth hyperplane section of this bidouble-cover form, then

\[
\boxed{c_2(X)\cdot H\geq80.}
\tag{2}
\]

This excludes the entire present bidouble-cover class at pairing twelve, including the unbounded-degree simply connected surfaces constructed in the companion note. It does not exclude other kinds of hyperplane section at pairing twelve.

A different restriction, specific to a Picard-rank-one Calabi–Yau ambient threefold, is proved in [persistent-picard-extension.md](persistent-picard-extension.md): when all four halfbranch coordinates are at least three, no such surface can occur as any smooth ample divisor, with no restriction on $\kappa$. That argument uses persistent Picard classes under deformation and Noether–Lefschetz theory; the present threshold theorem instead allows arbitrary ambient Picard rank and halfbranch coordinates equal to two.

For distinct local smoothing obstructions on singular threefolds, see [quadratic-smoothing-obstruction.md](quadratic-smoothing-obstruction.md) and [gorenstein-hilbert-obstruction.md](gorenstein-hilbert-obstruction.md). Their log-canonical locally factorial two-point family and non-log-canonical Koszul cones, respectively, concern different constructions; neither replaces the smooth-surface extension calculation used here.

## Canonical embedding and invariant

The cover algebra is

\[
\pi_*\mathcal O_S
=\mathcal O_Q\oplus\mathcal O_Q(-L_1)
\oplus\mathcal O_Q(-L_2)\oplus\mathcal O_Q(-L_1-L_2).
\tag{3}
\]

Adjunction gives $K_S=\pi^*M$. Künneth applied to (3) gives $q(S)=0$. The canonical system contains the pullback of $H^0(Q,M)$ and the blocks

\[
zH^0(Q,M-L_1),\qquad wH^0(Q,M-L_2).
\]

The base bundle $M$ is very ample; the coefficient bundles $M-L_1=(c-2,d-2)$ and $M-L_2=(a-2,b-2)$ are globally generated. Ratios of these sections recover the base coordinates and the two cover coordinates locally, including their tangent directions at the branch locus. Thus $K_S$ is very ample. This is the same local embedding argument given in detail in [small-chern-surface.md](small-chern-surface.md).

Riemann–Roch on $Q$ and (3) give

\[
\begin{aligned}
\chi(\mathcal O_S)
&=4-2(a+b+c+d)+2ab+2cd+ad+bc,\\
K_S^2&=8(a+c-2)(b+d-2).
\end{aligned}
\]

Noether's formula therefore yields

\[
\boxed{\kappa
=4\bigl(2ab+2cd-ad-bc+2(a+b+c+d)-4\bigr).}
\tag{4}
\]

## Arithmetic consequence

Put $A=a+c$, $B=b+d$, $p=a-c$, and $q=b-d$. Equation (4) becomes

\[
3pq=8+\frac\kappa2-AB-4A-4B.
\tag{5}
\]

Since $A,B\geq4$, the right side is negative when $\kappa<80$. Interchanging the two covers if necessary, assume $a>c$ and $d>b$.

Define

\[
U=a-2c-2,\qquad V=d-2b-2,\qquad Q_0=(b+2)(c+2)\geq16.
\]

Rearranging (4) gives

\[
UV=3Q_0-12-\frac\kappa4>Q_0>0.
\tag{6}
\]

If $U,V$ were both negative, $a>c$ and $d>b$ would imply $|U|<c+2$ and $|V|<b+2$, contradicting (6). Hence $U,V>0$. In particular both coordinates of $M$ are at least seven.

Let $B_i=2L_i-M$. Using the intersection pairing $(u,v)\cdot(u',v')=uv'+u'v$ on $Q$, we obtain

\[
\begin{aligned}
\frac{B_1\cdot D_1}{2}
&=-aV-b(c-2)<0,\\
\frac{B_2\cdot D_2}{2}
&=-dU-c(b-2)<0.
\end{aligned}
\tag{7}
\]

Because $M$ is ample, this also proves

\[
(2L_i-mM)\cdot D_i<0\qquad(i=1,2;\ m\geq1).
\tag{8}
\]

## Tangent calculation

Let $R_1=(z=0)$ and $R_2=(w=0)$ be the ramification curves on $S$. Each $R_i\to D_i$ is a degree-two cover branched over the nonempty transverse intersection $D_1\cap D_2$, so $R_i$ is smooth and connected. Also $\mathcal O_S(R_i)=\pi^*L_i$.

The differential of the cover has the exact sequence

\[
0\longrightarrow T_S\longrightarrow\pi^*T_Q
\longrightarrow
\mathcal O_{R_1}(2R_1)\oplus\mathcal O_{R_2}(2R_2)
\longrightarrow0.
\tag{9}
\]

For example, at a branch intersection the local map is $(z,w)\mapsto(z^2,w^2)$, and its differential is $\operatorname{diag}(2z,2w)$. The two cokernel summands are the pullbacks of the normal bundles of the branch curves, which gives the twists in (9). This local model also verifies exactness at the intersection of the ramification curves.

Twist (9) by $-mK_S$. The middle term has cohomology equal to that of the direct sum

\[
\bigoplus_{\epsilon_1,\epsilon_2\in\{0,1\}}
T_Q\bigl(-mM-\epsilon_1L_1-\epsilon_2L_2\bigr).
\tag{10}
\]

Since $T_Q=\mathcal O_Q(2,0)\oplus\mathcal O_Q(0,2)$ and both coordinates of $M$ are at least seven, each line bundle in (10) has both coordinates strictly negative. Künneth therefore gives vanishing of its $H^0$ and $H^1$.

On the other hand, the degree of the $i$th right-hand summand in the twisted sequence is

\[
\deg\mathcal O_{R_i}(2R_i-mK_S)
=2(2L_i-mM)\cdot D_i<0
\]

by (8). Thus its $H^0$ vanishes. The cohomology sequence of (9) proves (1) for every $m\geq1$.

## Normal bundle and extension

Write the complete canonical embedding as $S\subset\mathbf P^r$ and put $N_S=N_{S/\mathbf P^r}$. Kodaira vanishing and Serre duality imply $H^1(S,\mathcal O_S(-mK_S))=0$ for every $m\geq1$. The restricted Euler sequence gives

\[
h^0(T_{\mathbf P^r}|_S(-K_S))=r+1,\qquad
H^0(T_{\mathbf P^r}|_S(-mK_S))=0\quad(m\geq2).
\]

Combining with (1) in the normal sequence proves

\[
\boxed{h^0(N_S(-1))=r+1,\qquad
H^0(N_S(-m))=0\quad(m\geq2).}
\tag{11}
\]

The embedding has codimension at least two, since $h^0(Q,M)\geq64$. The Zak–Lvovsky nonextendability criterion applied to (11) says that every projective variety having this $S\subset\mathbf P^r$ as a hyperplane section is a cone. The exact criterion is stated in the introduction of [Knutsen–Lopez–Muñoz, *On the extendability of projective surfaces and a genus bound for Enriques–Fano threefolds*, JDG 88 (2011), pp. 483–484](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/891-JDG-88-3-A3-knutsen.pdf), citing Lvovsky's Theorem 0.1. We apply this criterion only after computing its normal-bundle hypothesis explicitly.

For the smooth Calabi–Yau conclusion there is also a direct argument, avoiding the general nonextendability criterion. Suppose $X\subset\mathbf P^{r+1}$ is a smooth strict Calabi–Yau extension, with hyperplane class $H$ and section $S$. The embedding is complete: the restriction sequence, $H^1(X,\mathcal O_X)=0$, and $H|_S=K_S$ give $h^0(X,H)=r+2$. Set $N_X=N_{X/\mathbf P^{r+1}}$. Transversality of the hyperplane section identifies $N_X|_S=N_S$.

For every $m\geq2$, the sequence

\[
0\longrightarrow N_X(-(m+1)H)
\longrightarrow N_X(-mH)
\longrightarrow N_S(-m)\longrightarrow0
\]

and (11) identify the first two spaces of global sections. Their eventual vanishing for large $m$ implies $H^0(N_X(-2H))=0$. Restriction at $m=1$ then gives

\[
h^0(N_X(-H))\leq h^0(N_S(-1))=r+1.
\tag{12}
\]

In contrast, the Euler sequence on $\mathbf P^{r+1}$ gives $h^0(T_{\mathbf P^{r+1}}|_X(-H))=r+2$. Here $H^1(X,\mathcal O_X(-H))=0$ by Serre duality and Kodaira vanishing. The volume form identifies $T_X$ with $\Omega_X^2$, and negative Kodaira–Akizuki–Nakano vanishing gives

\[
H^0(X,T_X(-H))=H^0(X,\Omega_X^2(-H))=0.
\]

The normal sequence therefore injects these $r+2$ ambient sections into $H^0(N_X(-H))$, contradicting (12).

For an actual Calabi–Yau section, the tangent sequence of $S\subset X$ and adjunction give $c_2(S)=c_2(X)\cdot H+H^3$ and $K_S^2=H^3$. Hence $\kappa=c_2(X)\cdot H$, proving (2).

## Sharp threshold

Take a smooth simple bidouble cover $p:X\to\mathbf P^3$ branched along two smooth transverse quartics. Its building line bundles are both $\mathcal O_{\mathbf P^3}(2)$. The local double-cover models make $X$ smooth, and

\[
K_X=p^*\mathcal O_{\mathbf P^3}(-4+2+2)\simeq\mathcal O_X,
\]

\[
p_*\mathcal O_X
=\mathcal O\oplus\mathcal O(-2)^{\oplus2}\oplus\mathcal O(-4)
\]

gives connectedness and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Put $A=p^*\mathcal O(1)$ and $H=2A$. The sections of $H$ contain the base quadratic Veronese system together with the two cover coordinates $z,w$. They recover all local coordinates exactly as above, so $H$ is very ample.

Since $A^3=4$ and $h^0(X,A)=4$, Riemann–Roch and Kodaira vanishing give

\[
4=\frac{A^3}{6}+\frac{c_2(X)\cdot A}{12},
\qquad c_2(X)\cdot A=40.
\]

Thus

\[
H^3=32,\qquad c_2(X)\cdot H=80.
\]

A general smooth quadric $Q\subset\mathbf P^3$ pulls back to a smooth member $S\in|H|$. Its two building line bundles on $Q\simeq\mathbf P^1\times\mathbf P^1$ are both $(2,2)$, so it belongs to the class of the theorem and attains the threshold $80$.

## Consequence for the candidate

The surface family in [small-chern-surface.md](small-chern-surface.md) has $(L_1,L_2)=((13,b),(5,23b+29))$ and $\kappa=12$. It therefore satisfies all the vanishings (1) and is nonextendable, even though its degree is unbounded and its canonical ring satisfies the intrinsic numerical and ring-theoretic conditions of a potential Calabi–Yau section.

This closes that specific extension route. An arbitrary smooth Calabi–Yau threefold with very ample pairing twelve need not have a simple bidouble-cover section, and the uniform Hodge-bound question remains unresolved.
