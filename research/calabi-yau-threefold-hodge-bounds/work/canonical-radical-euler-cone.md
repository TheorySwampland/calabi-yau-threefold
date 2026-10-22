# Euler cone on a boundary Hessian radical

Date: 2026-10-14. Status: new deduction; separation and factorization checked independently, geometric application pending independent review.

Update, 2026-10-22: [the newly accepted numerical-semiampleness input](accepted-semiampleness-branch-closure.md) makes every rational nef divisor in the target q=0 Calabi–Yau setting semiample. Nonsemiample residual cases discussed here are now excluded under that input; the earlier derivations are retained as historical conditional results. Cover, Hodge-transfer and other deductions that do not assume nonabundance remain in force.

## Hypothesis

Let $Y$ be a normal projective $\mathbb Q$-factorial canonical threefold with $K_Y\sim0$ and $q(Y)=0$. Assume that there is a projective crepant morphism

$$
g:X\longrightarrow Y
$$

from a smooth projective threefold with $K_X\sim0$. Let $D$ be a nef Cartier divisor on $Y$ satisfying

$$
\nu(D)=2,\qquad c_2(X)\cdot g^*D=0,\qquad\kappa(Y,D)=-\infty.
\tag{1}
$$

Assume also that $D$ is **cohomologically $1$-ample**: for every coherent sheaf $\mathcal F$ on $Y$,

$$
H^i(Y,\mathcal F\otimes\mathcal O_Y(mD))=0
\quad(i\ge2,\ m\gg0),
\tag{2}
$$

where the threshold may depend on $\mathcal F$. A rational Cartier divisor can be replaced by a positive Cartier multiple throughout.

Set

$$
R=\operatorname{rad}(q_D),\qquad q_D(A,B)=D\cdot A\cdot B,
$$

inside $N^1(Y)_{\mathbb R}$, and let $\Lambda\subset R$ be the lattice of integral Cartier numerical classes. Since $D$ is Cartier, $R$ is a rational subspace and $\Lambda$ spans it over $\mathbb R$. Define

$$
P(M)=M^3,\qquad c(M)=c_2(X)\cdot g^*M.
$$

The Chern functional is defined using this smooth crepant source; no singular or orbifold second Chern class is substituted for it.

## Result

Under these hypotheses:

1. For every $M\in\Lambda$ with

   $$
   \chi(M):=\frac{P(M)}6+\frac{c(M)}{12}>0,
   $$

   the divisor $mD+M$ has a nonzero section for every sufficiently large integer $m$. Every prime component of its effective divisor has zero intersection with $D^2$.

2. There is no positive rational relation

   $$
   \sum_{i=1}^s a_iM_i=0,\qquad a_i>0,\qquad\chi(M_i)>0.
   \tag{3}
   $$

3. If the cubic $P|_R$ is nonzero, there exist a nonzero real linear form $\ell$ on $R$ and a nonzero positive semidefinite quadratic form $Q$ on $R$ such that

   $$
   \boxed{P|_R=\ell Q.}
   \tag{4}
   $$

The factor $\ell$ is not asserted to be rational.

## Euler characteristic and effective support

Canonical singularities are rational. The projection formula therefore identifies the cohomology of a Cartier line bundle on $Y$ with the cohomology of its pullback to $X$. Smooth Riemann–Roch on $X$, together with $K_X\sim0$, gives

$$
\chi(Y,\mathcal O_Y(mD+M))
=\frac{(mg^*D+g^*M)^3}{6}
+\frac{c_2(X)\cdot(mg^*D+g^*M)}{12}.
$$

Here $\chi(\mathcal O_X)=0$ by Serre duality in dimension three. For $M\in R$,

$$
D^2M=DM^2=0,
$$

and (1) gives $D^3=c_2(X)g^*D=0$. The preceding expression is consequently the constant $\chi(M)$, independent of $m$. The same smooth Riemann–Roch formula is recorded in [Liu–Svaldi, equation (2.2)](https://arxiv.org/html/2010.12233#S2.SS2).

Apply (2) to $\mathcal O_Y(M)$. For large $m$,

$$
h^0(Y,mD+M)=\chi(M)+h^1(Y,mD+M)\ge\chi(M).
$$

Thus $\chi(M)>0$ gives an effective divisor $B_m\sim mD+M$. It is nonzero, since for an ample $H$,

$$
DHB_m=mD^2H>0.
$$

Moreover $D^2B_m=0$. Nefness of $D$ makes $D^2S\ge0$ for each prime component $S$ of $B_m$, so all these intersections vanish. This produces $D^2$-null support; it does not assert $D|_S\equiv0$.

## Exclusion of positive balance

Suppose (3) holds. Clear denominators to make the $a_i$ positive integers, and choose large positive integers $m_i$ so that each $m_iD+M_i$ has an effective representative $B_i$. Then

$$
B:=\sum_i a_iB_i\equiv\left(\sum_i a_im_i\right)D.
$$

The integer in parentheses is positive. Since $q(Y)=0$, a numerically trivial Cartier line bundle is torsion: $\operatorname{Pic}^0(Y)=0$, and $\operatorname{Pic}^{\tau}(Y)/\operatorname{Pic}^0(Y)$ is finite. Hence a positive multiple of this numerical equivalence is a linear equivalence. It gives a nonzero section of a positive multiple of $D$, contradicting $\kappa(Y,D)=-\infty$. This is where $q(Y)=0$ is used.

## Separation and cubic factor

Let

$$
\mathcal C=\operatorname{cone}\{M\in\Lambda:\chi(M)>0\}\subset R,
$$

where the cone consists of finite nonnegative real combinations. A positive real relation among finitely many lattice vectors can be replaced by a positive rational one: the kernel of their rational matrix is a rational subspace, and rational points are dense in its intersection with the relevant open positive orthant. The preceding section therefore rules out any such real relation.

Assume $P|_R\ne0$. Some lattice direction has positive cubic, and its sufficiently large positive multiples have positive $\chi$, so $\mathcal C$ contains a nonzero element. It follows that $\mathcal C\ne R$: otherwise the negative of that element would also be a finite nonnegative combination of the generators, giving a prohibited positive relation.

The closure of this proper convex cone is proper as well. Indeed, a convex subset dense in a finite-dimensional vector space has full interior and equals that space; equivalently, a convex set and its closure have the same relative interior. Separating the closed cone from a point outside it gives a nonzero real linear form $\ell$ such that

$$
\ell\ge0\quad\text{on }\mathcal C.
\tag{5}
$$

For a rational vector $v\in R$ with $P(v)>0$, clear its denominator. On large positive integral multiples the cubic term dominates the linear term of $\chi$, so (5) gives $\ell(v)\ge0$. Rational approximation and continuity imply

$$
P(v)>0\Longrightarrow\ell(v)\ge0
\quad\text{for every }v\in R.
\tag{6}
$$

Oddness of $P$ gives the corresponding implication $P(v)<0\Rightarrow\ell(v)\le0$. If $P$ were nonzero at a point of $\ker\ell$, continuity would preserve its sign at nearby points on the wrong side of that hyperplane, contradicting (6). Thus $P$ vanishes identically on $\ker\ell$, and polynomial division gives $P=\ell Q$ for a real homogeneous quadratic polynomial $Q$.

The sign implications show $P(v)\ell(v)\ge0$ everywhere. Consequently $Q(v)\ge0$ whenever $\ell(v)\ne0$, and continuity extends this inequality to the hyperplane. Hence $Q$ is positive semidefinite, proving (4).

An irrational factor can occur even for an integral cubic:

$$
x^3-2y^3=(x-\sqrt[3]{2}\,y)
\bigl(x^2+\sqrt[3]{2}\,xy+\sqrt[3]{4}\,y^2\bigr).
$$

The quadratic factor is positive definite. A rational hyperplane, rational radical decomposition, or rank bound cannot be inferred merely from (4).

## Application to the reduced model

In the residual construction, take $X$ to be a smooth simply connected Calabi–Yau threefold, let $g:X\to Y$ be its projective crepant morphism to a $\mathbb Q$-factorial canonical model, and assume no prime divisor on $Y$ is $D$-trivial. The [canonical restriction result](canonical-null-restriction.md) makes every $g$-exceptional prime $g^*D$-trivial. Conversely, a $g^*D$-trivial prime cannot dominate a prime downstairs. Thus $g$ is a good Calabi–Yau model for $g^*D$ in the sense used by Liu–Svaldi.

When $D$ is nonsemiample of numerical dimension two, [Liu–Svaldi, Proposition 4.3](https://arxiv.org/html/2010.12233#S4) makes its restriction to a very general sufficiently ample section of $Y$ ample. Their [Lemma 3.2](https://arxiv.org/html/2010.12233#S3) then proves (2) for torsion-free coherent sheaves. For an arbitrary coherent $\mathcal F$, choose a surjection from a locally free sheaf $\mathcal E$ with kernel $\mathcal K$. The kernel is torsion-free; the long exact cohomology sequence for

$$
0\to\mathcal K\to\mathcal E\to\mathcal F\to0
$$

extends the same vanishing to $\mathcal F$. This supplies exactly the $1$-ampleness assumption above. Also $q(Y)=q(X)=0$ by rationality, and nonsemiampleness of a nef divisor on a klt $K$-trivial threefold implies $\kappa(D)=-\infty$ by threefold log abundance.

As a simple additional consequence, if this model has **no $D^2$-null prime at all**, then $\chi(M)=0$ for every $M\in\Lambda$: a positive value is excluded by the support result, and a negative value is excluded by replacing $M$ with $-M$. Applying this to all integer multiples of $M$ yields

$$
P|_R=0,\qquad c|_R=0.
$$

The note supplies a necessary cubic shape or effective $D^2$-null support under its stated hypotheses. With the additional absence of $D$-trivial primes, [the radical-vanishing theorem](canonical-radical-vanishing.md) strengthens this to $P|_R=0$; when the smooth source is simply connected, it also proves $c|_R=0$. Neither result bounds $\dim R$ or proves semiampleness of the residual $D$.
