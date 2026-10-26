# Small-ray span and a rational cubic slice

Date: 2026-10-27. Status: the leading codimension-thirteen bound is a consequence of the classical Wilson and Heath-Brown–Wilson target theorem. The independent weaker cubic-slice derivation using accepted numerical semiampleness is retained below. No novelty is claimed for the classical rank reduction. Neither argument bounds the dimension of the small-ray span, the source Picard rank, or the Hodge sum.

## Result

Let $Y$ be a normal projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim_{\mathbf Q}0$, and suppose there is a projective crepant morphism

$$
h:X\longrightarrow Y
\tag{1}
$$

with $X$ a smooth strict projective Calabi–Yau threefold. Assume that $Y$ admits no projective primitive divisorial contraction. Let

$$
S_Y=\operatorname{span}_{\mathbf R}\{[C_R]:R
\text{ is a projective primitive small contraction ray on }Y\},
\qquad s=\dim S_Y,\qquad n=\rho(Y).
\tag{2}
$$

Here $C_R$ is any integral curve whose numerical class spans $R$. The span is taken on this one fixed model $Y$. It is a rational subspace, even when infinitely many small rays occur. No simultaneous contraction, common nef support, finiteness of rays, or cone conjecture is assumed.

**Classical codimension consequence.** Under the stated hypotheses,

$$
\boxed{n-s\le13.}
\tag{2a}
$$

This requires no nonfibred assumption or accepted numerical-semiampleness input. The relevant source is [Heath-Brown–Wilson, *Calabi–Yau threefolds with $\rho>13$*, Math. Ann. 294 (1992), p. 49, Theorem and Remark (2)](https://gdz.sub.uni-goettingen.de/content/PPN235181684_0294/1000/0/00000055.jpg), following Wilson's 1989 rank-nineteen theorem. Its exact canonical-model scope and Chern-null case are verified in [the common-target note](prime-free-small-target-rank-bound.md#the-classical-rank-bound).

Indeed, that theorem supplies an actual projective birational contraction $g:Y\to Z$ with $\rho(Z)\le13$, allowing non-$\mathbf Q$-factorial $Z$. The compatible volume form from $X$ gives $K_Y\sim0$, as required by the classical theorem. Choose an effective Cartier divisor $G\sim m g^*A_Z-A_Y$ with $A_Y,A_Z$ ample and $m$ large. A small rational $\epsilon>0$ makes $(Y,\epsilon G)$ klt and its log canonical divisor negative on the entire $g$-contracted face. As in [the exact relative-rank argument](prime-free-small-target-rank-bound.md#relative-rank-and-the-exceptional-face), this exposed face is rational polyhedral of dimension $\rho(Y)-\rho(Z)$. Its extremal rays are absolute projective primitive birational contraction rays. The hypothesis excludes divisorial ones, so all these rays lie in $S_Y$. Consequently $s\ge n-\rho(Z)$, proving (2a). The hypothesis that every prime is big is not needed for this span estimate; it is what makes the whole common contraction small in the companion note.

**Independent slice theorem.** Under the accepted numerical-semiampleness input, either $X$ admits a proper algebraic fibration, or

$$
\boxed{
s=0\Longrightarrow n\le18,
\qquad
s>0\Longrightarrow n-s\le17.}
\tag{3}
$$

These conclusions apply in particular to the optimal endpoint of [maximal nonbig support](nonbig-support-terminal-reduction.md). Its exact hypotheses are: $X$ belongs to a smooth Calabi–Yau birational class with no fibred member; $Y$ is projective, $\mathbf Q$-factorial and canonical with a smooth projective crepant source in that class; and every nonzero effective real divisor on $Y$ is big. Endpoint production uses the accepted terminating MMP for an already effective nonbig boundary, followed by log abundance and smooth crepant lifting; it requires no prime Chern floor. The last property excludes a divisorial contraction, because its exceptional prime would have only its canonical section in every sufficiently divisible degree and would be nonbig. It persists on all the endpoint's projective small canonical models. Thus (2a) and (3) hold separately on every one of those models, with its own small-ray span.

The stronger conclusion is that this endpoint has at least $n-13$ linearly independent primitive small-ray classes. The companion note additionally collects at least that many relative directions in one actual small contraction. The remainder of this note proves the weaker statement (3) directly from the rational cubic slice; it is independent of the classical contraction theorem.

## A big nef boundary detects an actual ray

We use the following elementary consequence of the cone theorem.

**Lemma.** Let $Y$ be projective and klt with $K_Y\equiv0$. Every real big nef class $B$ which is not ample annihilates a projective primitive birational contraction ray on $Y$.

Choose an effective rational divisor $E$ such that $B-E$ is ample as a real class. Such an $E$ exists by the numerical Kodaira lemma and rational approximation inside the big cone. For a sufficiently small rational $t>0$, the pair $(Y,tE)$ is klt, and

$$
B-tE=(1-t)B+t(B-E)
\tag{4}
$$

is ample. Choose a rational ample class $A$ so small that $B-tE-A$ remains ample.

Since $B$ is nef but not ample, its null face in the closed Mori cone contains a nonzero class $\gamma$. The cone theorem, in the finite form away from $(K_Y+tE+A)^\perp$, writes

$$
\gamma=\gamma_0+\sum_{j=1}^q a_j[C_j],
\qquad
(tE+A)\gamma_0\ge0,\qquad a_j\ge0,
\tag{5}
$$

where the $[C_j]$ span actual $(K_Y+tE)$-negative extremal rays. All terms have nonnegative $B$-degree. Moreover, every nonzero $\gamma_0$ has strictly positive $B$-degree, because

$$
B\gamma_0=(B-tE-A)\gamma_0+(tE+A)\gamma_0>0.
$$

Thus $\gamma_0=0$, and at least one occurring extremal ray has $BC_j=0$. The contraction theorem supplies its projective primitive contraction. It cannot be of fibre type: $tE$ has negative degree on its contracted ray, whereas an effective divisor has nonnegative degree on a general contracted curve in a covering family. Hence the contraction is birational.

The exact primary input is [Fujino, *Non-vanishing theorem for log canonical pairs*, Theorem 1.4(ii)–(iii), final version 2009-12-01, p. 2](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2). Its rational-boundary hypothesis is satisfied by $tE$. The real class $B$ is only used as a numerical supporting functional; neither its semiampleness nor a minimal model program for $B$ is invoked.

## Hodge index on the canonical endpoint

For an ample Cartier class $H$ on the normal projective threefold $Y$, the Cartier intersection pairing

$$
q_H(D_1,D_2)=HD_1D_2
\tag{6}
$$

has signature $(1,n-1)$ on $N^1(Y)_{\mathbf R}$. The familiar surface proof also covers the singular endpoint here.

Cut by an integral surface in a sufficiently divisible system $|mH|$, normalize it, and resolve it. The pullback of $H$ is nef and big on that smooth surface, so surface Hodge index makes (6) negative semidefinite on $H^2D=0$. To see that its null space there is zero, suppose $H^2D=HD^2=0$. For any integral curve $C\subset Y$, choose an integral surface $T_C\in|m_CH|$ containing $C$, with $m_C$ sufficiently large. Such surfaces exist by Bertini applied to the systems of hypersurfaces through $C$. On a resolution of the normalization of $T_C$, the pullbacks of $D$ and $H$ still have zero mutual pairing and $D$ has square zero. Surface Hodge index makes the pulled-back $D$ numerically trivial. A curve above $C$ therefore has zero $D$-degree, so $DC=0$. As $C$ was arbitrary, $D=0$ in $N^1(Y)$. No terminalization or smoothness of $Y$ is used.

Consequently, on every real subspace $L\subset N^1(Y)_{\mathbf R}$ containing $H$, the restriction of $q_H$ is nondegenerate with signature $(1,\dim L-1)$: split off $\mathbf RH$ and use negative definiteness on $H^{\perp_{q_H}}$.

## The slice avoids every big boundary wall

Suppose first that $s>0$. Put

$$
U=S_Y^\perp\subset N^1(Y)_{\mathbf R},
\qquad L=\mathbf RH+U,
\qquad d=\dim L=n-s+1.
\tag{7}
$$

The ample class $H$ is not in $U$, since it has strictly positive degree on each small curve. Thus every $D\in L$ has a unique expression

$$
D=aH+u,\qquad u\in U.
\tag{8}
$$

For every small ray $R$ on $Y$,

$$
DC_R=aHC_R.
\tag{9}
$$

In particular every such degree is strictly positive in the open halfspace $a>0$, including the affine slice $H+U$.

Let

$$
K=L\cap\operatorname{Nef}(Y).
\tag{10}
$$

It is a full-dimensional closed pointed cone in $L$, with $H$ in its interior. If $D\in\partial K$ and $a(D)>0$, then $D$ is nef but not ample on $Y$: an ample class is an interior point after restriction to $L$. If $D$ were big, the preceding lemma would supply an annihilated primitive birational ray. By hypothesis it is small, contradicting (9). Therefore

$$
\partial K\cap\{a>0\}\subseteq\{D:D^3=0\}.
\tag{11}
$$

This establishes the needed slice boundary statement directly. The slice is not claimed to be the nef cone of another projective variety.

If $U\ne0$, the boundary in (11) is nonempty. Choose $0\ne u\in U$. The set of real $t$ for which $H+tu$ belongs to the interior of $K$ is an open interval containing zero. It cannot be all of $\mathbf R$, because its two limits would put both $u$ and $-u$ in the pointed cone $K$. A finite endpoint gives a nonzero boundary point with $a=1$. A neighbourhood of this point in $\partial K$ is a genuine convex hypersurface of $L$, entirely inside $a>0$.

## A rational zero remains in the nef cone

Let $F_L(D)=D^3$ be the restricted cubic on the rational vector space $L$. Its Hessian at $H$ is $6q_H|_L$, which is nondegenerate by (6). It follows that $F_L$ is nonconical over $\mathbf C$: a direction $v$ with $\partial_vF_L\equiv0$ would lie in the Hessian kernel at $H$. When $d\ge19$, the cubic is also geometrically reduced; a nonreduced cubic is a product of at most two linear forms and is conical in this dimension.

For such a rational cubic, rational points are dense near every smooth real zero. For a geometrically integral cubic this is [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Theorem A, p. 1355](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf#page=4), whose threshold is $d\ge19$. If the cubic is not geometrically integral, nonconicality excludes three conjugate linear factors. A rational factorization $F_L=\ell Q$ remains; the nonsingular Hessian at $H$ forces $\operatorname{rank}Q\ge d-2\ge17$. Its smooth real quadric component has dense rational points by Meyer and rational parametrization, and the rational hyperplane component does as well. The details of this reducible extension are already recorded in [high-rank cubic approximation](high-rank-cubic-boundary.md#arithmetic-input).

Assume now $d\ge19$. The convex boundary patch constructed after (11) has real dimension $d-1$. The singular locus of the reduced cubic has real dimension at most $d-2$. Hence the patch contains a smooth nonzero point $\alpha$ of $F_L=0$.

Near $\alpha$, the boundary patch is relatively open in the smooth cubic hypersurface. One direct justification is to use $H$ as a transverse direction. Nefness gives $\alpha^2H>0$ at a smooth point of the restricted cubic: if it were zero, the closed effective curve class $\alpha^2$ would vanish because $H$ is ample, making the restricted gradient zero. Thus $\partial_HF_L(\alpha)>0$, and the implicit function theorem writes $F_L=0$ as a graph transverse to $H$. The convex boundary is locally a continuous graph in the same direction, because $H$ is in the cone interior. Inclusion (11) and uniqueness of the implicit graph make these graphs equal on a neighbourhood.

Arithmetic density therefore supplies

$$
0\ne D\in L_{\mathbf Q}\cap\operatorname{Nef}(Y),
\qquad D^3=0,
\tag{12}
$$

inside that actual nef boundary patch. There is no denominator or Chern-pairing bound, and none is needed for this exact nonbig class.

The pullback $h^*D$ is rational, nef, nonzero and has cube zero on smooth $X$. The accepted 2026-10-03 numerical-semiampleness theorem applies to $(X,0)$; $H^1(X,\mathcal O_X)=0$ upgrades numerical semiampleness to semiampleness after a multiple, exactly as in [the accepted branch closure](accepted-semiampleness-branch-closure.md#exact-source-and-conversion). Its Stein morphism has base dimension one or two. Thus $X$ is fibred. In the nonfibred case $d\le18$, and (7) gives $n-s\le17$.

If $s=0$, take $L=N^1(Y)_{\mathbf R}$ and $K=\operatorname{Nef}(Y)$. There are no primitive birational contractions, since divisorial ones are excluded by hypothesis. The big-boundary lemma gives $\partial K\setminus\{0\}\subset\{F=0\}$. For $n\ge19$, the same smooth-patch and arithmetic argument produces (12). Hence the nonfibred case has $n\le18$. This completes (3).

## Relation to the source and remaining task

The direct slice argument answers one limited version of the slice question left in [small contraction and model rank](small-model-rank.md#exact-gap-in-a-small-span-reduction). It controls the affine slice by the actual cubic without constructing a lower-rank target or replacing it by a terminalization. The stronger classical consequence (2a) instead uses an actual target and keeps its non-$\mathbf Q$-factoriality.

For the maximal-nonbig-support contraction with support size $p(X)$, its endpoint has $n=\rho(X)-p(X)$. The leading classical consequence gives

$$
\boxed{\rho(X)\le p(X)+s+13.}
\tag{13}
$$

Both $p(X)$ and $s$ remain uncontrolled. The common-target theorem supplies a single small face at the prime-free endpoint, but it supplies neither a relation among its exceptional curves nor a smoothing. In particular, the span estimate alone cannot be combined with Friedman's criterion by treating rays on different faces as if they belonged to one projective contraction.

What the deduction supplies is a precise alternative: a high-rank prime-free endpoint must carry a small-ray span of almost full rank on every small model. To turn this into global boundedness, one must bound that span or show that a sufficiently large such span produces a controlled fibration or an actual smoothing transition. No such next step is proved here, and no universal Hodge bound or counterexample is asserted.
