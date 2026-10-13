# Hodge monotonicity for a nodal quintic

Date: 2026-10-14. Status: a new deduction, pending independent review. The node-postulation input is the theorem of Dimca–Sticlaru. The normalized Hilbert-function estimate, its strictness in this setting, and the resulting Hodge inequality are derived below.

## Result

Let $Z\subset\mathbf P^4$ be a quintic threefold with exactly $N>0$ ordinary double points and no other singularities. Suppose

$$
f:X\longrightarrow Z
$$

is a projective small resolution, and put $k=\rho(X/Z)$. No complete-intersection or Gorenstein hypothesis is imposed on the node scheme. Then

$$
\boxed{N>\frac52k,\qquad 1\le k\le44.}
\tag{1}
$$

Smoothing the quintic gives a smooth quintic $Y$, with Hodge pair $(1,101)$. The source satisfies

$$
h^{1,1}(X)=k+1,\qquad h^{2,1}(X)=101-N+k,
\tag{2}
$$

and hence

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
=102-N+2k
<102-\frac{k}{2}.
}
\tag{3}
$$

The precise integral consequence of this strict inequality is

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)
\le101-\left\lfloor\frac{k}{2}\right\rfloor.}
\tag{4}
$$

In particular, the Hodge sum strictly increases from any nontrivial projective small resolution to the smooth quintic. The potential loss $2k-N$ discussed in [the small-face circuit note](small-face-circuit.md) is negative throughout this whole presentation class. This conclusion does not bound the support of each individual exceptional circuit.

The rank bound in (1) is an upper bound, not a claim that $44$ is geometrically attained or optimal. It gives $h^{1,1}(X)\le45$.

## Postulation and exceptional rank

Let $\Sigma=\operatorname{Sing}Z$, and let $I_\Sigma$ be its saturated homogeneous ideal in $S=\mathbf C[x_0,\ldots,x_4]$. For a nonnegative integer $q$, write

$$
\delta_q=N-\dim(S/I_\Sigma)_q.
$$

More generally, for a degree-$d$ nodal hypersurface in $\mathbf P^4$, the primary input is

$$
\delta_q=0\quad(q\ge2d-4),
\qquad
b_4(Z)-1=\delta_{2d-5}.
\tag{5}
$$

These are [Dimca–Sticlaru, *On the syzygies and Alexander polynomials of nodal hypersurfaces*, Corollary 2.2(ii), p. 5, and equation (2.5), p. 4](https://arxiv.org/pdf/1111.1533#page=4). Their ambient dimension is $n=4=2n_1$, with $n_1=2$. Substitution gives the stabilization threshold $n_1d-n=2d-4$ and the preceding defect degree $n_1d-2n_1-1=2d-5$. The assumptions are a complex projective hypersurface with only ordinary double points; neither a special node scheme nor a resolution enters that theorem.

Choose a linear form $\ell$ whose hyperplane avoids $\Sigma$, and put

$$
B=S/I_\Sigma,
\qquad Q=B/\ell B,
\qquad h_i=\dim_\mathbf C Q_i.
$$

The reduced point ring $B$ has dimension one, and $\ell$ is a non-zero-divisor. Thus $Q$ is an Artinian quotient of a polynomial ring in four variables, and the multiplication exact sequence gives

$$
\dim B_q=\sum_{i=0}^q h_i,
\qquad N=\sum_{i\ge0}h_i,
\qquad \delta_q=\sum_{i>q}h_i.
\tag{6}
$$

Set $e=2d-4$. Equation (5) gives $h_i=0$ for $i>e$, and consequently

$$
\delta_{e-1}=h_e.
\tag{7}
$$

The usual threefold defect is also the rank of the exceptional curves on a projective small resolution. Here is the topological identification in this setting. A nodal hypersurface has $b_2(Z)=1$. Collapsing the disjoint exceptional curves induces $H_4(X,\mathbf Q)\cong H_4(Z,\mathbf Q)$, because the union of those curves has zero third and fourth homology. Poincaré duality on $X$ then gives

$$
b_2(X)=b_4(X)=b_4(Z).
$$

The quotient exact sequence in degree two identifies the exceptional-curve span as the kernel of $H_2(X,\mathbf Q)\to H_2(Z,\mathbf Q)$. Since $H^2(X,\mathcal O_X)=0$, homological and numerical curve ranks agree. Therefore

$$
\boxed{k=b_4(Z)-1=h_e.}
\tag{8}
$$

For a quintic, $e=6$. These facts were used for the special Gorenstein node scheme in [gorenstein-node-circuit.md](gorenstein-node-circuit.md); equations (5)–(8) themselves hold for every node scheme in the stated hypersurface setting.

## Normalized Hilbert function

**Lemma.** Let $A$ be a standard graded quotient of a polynomial ring in $m\ge1$ variables, and write $a_i=\dim A_i$. Then

$$
\frac{a_{i+1}}{\binom{i+m}{m-1}}
\le
\frac{a_i}{\binom{i+m-1}{m-1}}.
\tag{9}
$$

Consequently, if $A$ is Artinian and $a_i=0$ for $i>e$, then

$$
\boxed{\dim A\ge\frac{e+m}{m}\,a_e.}
\tag{10}
$$

**Proof.** Replace the defining homogeneous ideal by an initial monomial ideal; this preserves every graded dimension. A monomial outside the ideal will be called standard. Every divisor of a standard monomial is standard.

Choose a monomial $x^\alpha$ uniformly among the $\binom{i+m}{m-1}$ monomials of degree $i+1$. Delete one variable $x_j$ with probability $\alpha_j/(i+1)$. For a fixed degree-$i$ monomial $x^\beta$, the probability of obtaining it is

$$
\frac1{\binom{i+m}{m-1}}
\sum_{j=1}^m\frac{\beta_j+1}{i+1}
=\frac{i+m}{(i+1)\binom{i+m}{m-1}}
=\frac1{\binom{i+m-1}{m-1}}.
$$

Thus the resulting degree-$i$ monomial is also uniform. If the original monomial is standard, the resulting divisor is standard. Comparing these two probabilities proves (9).

Iterating (9) gives

$$
a_i\ge
\frac{a_e}{\binom{e+m-1}{m-1}}
\binom{i+m-1}{m-1}
\quad(0\le i\le e).
$$

Sum over $i$ and use

$$
\sum_{i=0}^e\binom{i+m-1}{m-1}
=\binom{e+m}{m}.
$$

The quotient of the last binomial coefficient by $\binom{e+m-1}{m-1}$ is $(e+m)/m$, proving (10). This argument does not assume that $A$ is Gorenstein, level, or has a Lefschetz property.

There is a useful equality observation. Since $a_0=1$, equality in (10), with $a_e>0$, forces

$$
a_i=\binom{i+m-1}{m-1}\quad(0\le i\le e).
\tag{11}
$$

Indeed, equality of the sums forces equality in every nonnegative summand difference; the degree-zero term then forces $a_e=\binom{e+m-1}{m-1}$. Thus the ideal has no nonzero element of degree at most $e$.

## Node inequality and its strictness

Apply (10) to $Q$, with $m=4$, $e=2d-4$, and $a_e=k$. This gives the more general nodal-hypersurface inequality

$$
N\ge\frac{2d}{4}k=\frac d2k.
\tag{12}
$$

For $d\ge3$ and $k>0$, equality is impossible. The partial derivatives of the degree-$d$ equation vanish at every node, so their restrictions modulo $\ell$ lie in the ideal defining $Q$. At least one such restriction is nonzero: if every partial derivative vanished identically on the hyperplane $\ell=0$, the entire hyperplane would lie in the projective singular locus, contrary to nodality. Thus this ideal contains a nonzero element of degree $d-1$. Since $d-1\le2d-4=e$, this contradicts (11).

Therefore every degree-$d$ nodal threefold hypersurface with a projective small resolution and positive exceptional rank satisfies

$$
\boxed{N>\frac d2k\qquad(d\ge3).}
\tag{13}
$$

Only $d=5$ is Calabi–Yau in this ordinary projective-space setting. Substituting it in (13) proves the first part of (1). This geometric restriction excludes the formal large-rank, one-relation vector configurations from [small-face-circuit.md](small-face-circuit.md) as entire exceptional configurations of nodal quintics. It does not exclude their occurrence in other presentation classes or identify which smaller subsets are projectively contractible.

## Jacobian bound on the rank

There is also a short upper bound from the same Artinian ring. On the hyperplane $\ell=0\cong\mathbf P^3$, the restricted partial derivatives have no common projective zero, because the hyperplane misses every node. They are forms of degree $a=d-1$ in four variables.

Four general linear combinations of these forms constitute a homogeneous system of parameters. In the polynomial ring they form a regular sequence. Their ideal is contained in the ideal of $Q$, so $Q$ is a graded quotient of an Artinian complete intersection of type $(a,a,a,a)$. Consequently

$$
k=h_{2a-2}
\le[t^{2a-2}](1+t+\cdots+t^{a-1})^4
=\binom{2a+1}{3}-4\binom{a+1}{3}
=\frac{2a^3+a}{3}.
\tag{14}
$$

For $d=5$, this is

$$
\boxed{k\le\binom93-4\binom53=84-40=44.}
$$

This estimate uses only the existence of the four Jacobian combinations and the Hilbert series of their regular sequence. It does not assume that the actual node scheme is a complete intersection.

## Hodge consequence

Varying the quintic equation gives a projective smoothing to a smooth quintic $Y$. For a conifold transition, the change is

$$
h^{1,1}(Y)=h^{1,1}(X)-k,
\qquad
h^{2,1}(Y)=h^{2,1}(X)+N-k;
$$

see [Rossi, *Homological Type of Geometric Transitions*, Theorem 4.1](https://arxiv.org/pdf/1001.0457). With the smooth-quintic pair $(1,101)$, this proves (2) and (3). Since $N$ is integral, (13) gives

$$
N\ge\left\lfloor\frac{5k}{2}\right\rfloor+1,
\qquad
N-2k\ge\left\lfloor\frac{k}{2}\right\rfloor+1,
$$

which is exactly (4).

For completeness, the same inequalities and $h^{2,1}(X)\ge0$ imply

$$
N\le101+k,
\qquad
\frac32k<101,
\qquad k\le67.
$$

This is the rank consequence obtained from Hodge nonnegativity alone; the Jacobian estimate (14) is stronger. Neither is presented as the best possible rank bound for nodal quintics.

## Remaining scope

The earlier complete-intersection and Gorenstein node theorems force $k=1$ and determine two-element circuits in their respective subclasses. The present argument has a different conclusion over the larger class of all nodal quintics: it controls the total node count relative to exceptional rank, and therefore controls the sign of the Hodge-sum change, without controlling individual circuit supports.

The input (5) depends on the ordinary projective hypersurface presentation. It has not been supplied here for an arbitrary projective Calabi–Yau threefold, an arbitrary anticanonical ambient fourfold, or a singular model reached after unrelated birational operations. Consequently the unrestricted possibility of Hodge loss under small transitions remains. No inference from a partial relation or from a primitive factorization is used.
