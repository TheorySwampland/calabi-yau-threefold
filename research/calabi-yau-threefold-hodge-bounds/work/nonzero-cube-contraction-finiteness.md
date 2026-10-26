# Finiteness of nonzero-cube conic contractions

Date: 2026-10-13. Scope corrected: 2026-10-27. Status: a deduction for families satisfying the cube-growth condition below, pending independent review. The argument combines the corrected positive-sign theorem with rationality forced by infinitely many orthogonal exceptional primes. Its algebraic case-B lemma remains independent of the growth condition. No strict Chern positivity is assumed.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, and let $\mathcal F$ be a family of primitive type-III contractions satisfying [condition (G)](type-iii-positive-sign-finiteness.md#result): for some ample integral $H$ and one constant $C$, every negative-cube member has $-E^3\le C H^2E$. Only finitely many members of $\mathcal F$ have exceptional divisor $E$ with

$$
\boxed{E^3\ne0.}
\tag{1}
$$

This includes the union of normal divisors, the full semismooth double-cover conic model, and the exact marked Brown–Wemyss-germ class, since those classes satisfy (G). Arbitrary other vertical nonnormal types are not covered automatically. Within that specified geometric union, both $E^3$ and $c_2(X)E$ range over finite sets. The Chern assertion for zero-cube members uses the geometric formulas below and is not inferred from (G) alone.

In particular, positive-cube type-III contractions are finite without any additional growth hypothesis: apply the theorem to the family $E^3>0$, for which (G) is empty. The unresolved growth condition concerns negative-cube families.

More explicitly, within that geometric union, after deleting finitely many contractions every remaining exceptional divisor satisfies

$$
\boxed{E^3=0,\qquad c_2(X)E\in\{0,12\}.}
\tag{2}
$$

For normal $E$, the alternatives are genus-one conic ruling with zero weighted discriminant, or rational conic ruling with weighted discriminant eight. For $E$ in the specified semismooth double-cover model with $E^3=0$, the Chern pairing is zero. A divisor containing a marked Brown–Wemyss germ in the exact compact-charge scope has negative cube and is among the finite exceptions.

The surviving zero-cube case is essential: the rationality argument below applies to a tail of divisors in the kernel of a fixed Hessian form, and the argument placing that tail in the kernel uses a nonzero cubic self-intersection.

## Factor and limit

Fix an ample integral $H$ and set $q_v(A,B)=vAB$. The all-type-III factorization established in [type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md) is

$$
q_E=\frac14(f_E\otimes\gamma_E+\gamma_E\otimes f_E),
\qquad
\gamma_E=-2E^2-\frac{E^3}{2}f_E,
\tag{3}
$$

where both factors lie in the closed Mori cone and pair positively with every ample class. Also

$$
f_E(E)=-2,\qquad\gamma_E(E)=-E^3.
$$

Suppose infinitely many members of $\mathcal F$ satisfy (1). Pass to an infinite sequence of distinct exceptional divisors with a fixed sign of $k_i=E_i^3$. Every fixed exceptional divisor supports only finitely many primitive contraction rays, so this extraction is legitimate.

The cited positive-sign theorem applies by (G) and removes the finitely many terms with $HE_i^2>0$. Write $m_i=H^2E_i$. The [independent tail correction](type-iii-positive-sign-finiteness.md#uniform-nef-correction-after-finite-discard) gives $E_i+2H$ nef after finite discard. Its compactness argument makes bounded exceptional degree finite, so $m_i\to\infty$, and after extraction,

$$
E_i/m_i\longrightarrow\alpha,\qquad
\alpha\text{ nef},\qquad H^2\alpha=1.
$$

Since $HE_i^2\le0$ on the tail and $\alpha$ is nef,

$$
0\le H\alpha^2=\lim_i HE_i^2/m_i^2\le0.
$$

Hence

$$
\alpha^2=0,\qquad\operatorname{rank}q_\alpha\le2.
\tag{4}
$$

No Chern pairing condition on $\alpha$ is needed in the proof that follows.

## The three cases at a square-zero class

For every $E_i$, equations (3)–(4) imply

$$
f_i(\alpha)\gamma_i(\alpha)=0.
$$

Both factors are nonnegative. Unlike the positive-Hodge-sign argument, they are now allowed to vanish simultaneously. Split the sequence into

$$
\begin{array}{ll}
\text{A:}&f_i(\alpha)=0<\gamma_i(\alpha),\\
\text{B:}&\gamma_i(\alpha)=0<f_i(\alpha),\\
\text{C:}&f_i(\alpha)=\gamma_i(\alpha)=0.
\end{array}
\tag{5}
$$

In case A,

$$
q_\alpha(E_i,-)=\frac{\gamma_i(\alpha)}4 f_i.
$$

All the ruling rays lie in the fixed space $\operatorname{im}q_\alpha$, of dimension at most two. Its intersection with the pointed Mori cone has at most two extremal rays. Therefore case A contributes at most two primitive contractions, independently of the sign of $k_i$.

In case C, (3) gives directly

$$
E_i\in\ker q_\alpha.
\tag{6}
$$

It remains to show that case B contains at most one distinct exceptional divisor for each fixed nonzero sign of $k_i$.

## The nonzero-cube restriction in case B

This subsection only assumes an actual nef square-zero class of Hessian rank at most two and the displayed factorization for the chosen primes. It does not need (G), the nef-correction theorem or a bound for nonnormal cubes. Write $p_i=f_i(\alpha)>0$. Then

$$
q_\alpha(E_i,E_i)=-\frac{k_i p_i}{4},\qquad
q_\alpha(H,E_i)=\frac{p_i\gamma_i(H)}4>0.
\tag{7}
$$

For distinct $E_i,E_j$, put

$$
a=f_i(E_j)\ge0,\quad b=f_j(E_i)\ge0,\quad
u=\gamma_i(E_j),\quad v=\gamma_j(E_i).
$$

The inequalities on $a,b$ follow from effectivity and the covering property of general whole fibres. Cubic symmetry gives

$$
p_i u=p_j v=4q_\alpha(E_i,E_j),
\tag{8}
$$

and

$$
-k_i a=2u+2bv,\qquad -k_j b=2v+2au.
\tag{9}
$$

If $k_i,k_j<0$, the quotient form $q_\alpha$ has at most one positive eigenvalue, and (7) places both classes in its same positive component. Reverse Cauchy gives $u,v>0$ and $uv\ge k_i k_j$. Equations (9) then force $a,b>0$, and multiplication gives

$$
k_i k_jab=4(u+bv)(v+au)>4abuv,
$$

contradicting $uv\ge k_i k_j>0$. This is the case-B calculation from [nef-square-zero-contraction-finiteness.md](nef-square-zero-contraction-finiteness.md); it does not require $HE_i^2>0$ once case B is specified.

Now suppose $k_i,k_j>0$. By (7), both quotient vectors have negative norm. The form $q_\alpha$ must consequently have rank two and signature $(1,1)$. Their pairing cannot be zero: in a two-dimensional Lorentzian space, the orthogonal complement of a negative vector is positive definite. Equation (8) therefore makes $u,v$ nonzero with the same sign. Equation (9) excludes the positive sign, so $u,v<0$ and $a,b>0$.

For any two vectors in a two-dimensional Lorentzian space, the determinant of their Gram matrix is nonpositive. Applying this to the two negative vectors gives

$$
q_\alpha(E_i,E_j)^2
\ge q_\alpha(E_i,E_i)q_\alpha(E_j,E_j),
$$

and hence $uv\ge k_i k_j$. Put $U=-u>0$ and $V=-v>0$. Equations (9) become

$$
k_i a=2U+2bV,\qquad k_j b=2V+2aU.
$$

Their product again implies $k_i k_j>4UV=4uv\ge4k_i k_j$, a contradiction.

Thus an infinite sequence of fixed nonzero cube sign loses only finitely many terms in A and B. The remaining infinite tail lies in $\ker q_\alpha$.

## Rationality from the orthogonal tail

Let $W$ be the real span of the remaining exceptional classes. It is a rational subspace because those classes are integral. Since their normalized classes still converge to $\alpha$, it contains $\alpha$. Equation (6) gives

$$
W\subseteq\ker q_\alpha\subseteq
\alpha^{\perp_{q_H}}.
$$

The ample form $q_H$ has signature $(1,\rho(X)-1)$, and $\alpha$ is a nonzero null vector. Therefore $q_H$ on $\alpha^{\perp_{q_H}}$ is negative semidefinite with radical exactly $\mathbf R\alpha$. As $\alpha\in W$, the restriction $q_H|_W$ has exactly that radical.

Both $W$ and $q_H$ are rational. The radical of a rational bilinear form on a rational vector space is rational. Hence

$$
\boxed{\mathbf R\alpha\text{ is a rational ray}.}
\tag{10}
$$

Choose a nonzero nef Cartier divisor $D$ on this ray. Equation (6) also implies $D|_{E_i}\equiv0$. For example, $DHE_i=0$, and a nef divisor on the projective surface $E_i$ with zero degree against an ample divisor is numerically trivial; one may pull back to a resolution in the nonnormal case.

## Orthogonal primes force a fibration

The elementary orthogonal-prime argument in [nef-dimension-one.md](nef-dimension-one.md) applies here without its additional simple-connectedness assumption. Its proof only needs $H^1(X,\mathcal O_X)=0$, the Hodge index theorem, and threefold log abundance.

For completeness, suppose this rational nef $D$ with $D^2=0$ were not semiample. No nonzero effective rational divisor could be numerically proportional to $D$: such a divisor would make a multiple of $D$ effective, and log abundance would make $D$ semiample. The numerical-to-linear passage holds because numerically trivial line bundles are torsion when $H^1(X,\mathcal O_X)=0$.

If distinct primes $S_i$ with $D|_{S_i}\equiv0$ had a dependence modulo $\mathbf R D$, take a rational relation and separate signs:

$$
A-B\equiv\lambda D,
$$

where $A,B$ are effective rational combinations with no common prime component. If one side is zero, an effective divisor is proportional to $D$, already excluded. Otherwise

$$
A^2H=ABH\ge0,\qquad ADH=0.
$$

Negative semidefiniteness on $D^{\perp_{q_H}}$ forces $A^2H=0$ and hence $A\in\mathbf R D$, again a contradiction. Thus all such primes are independent modulo $\mathbf R D$ and there are at most $\rho(X)-2$ of them.

Our tail contains infinitely many orthogonal primes, so $D$ is semiample. As $D^2=0$ and $DH^2>0$, it defines a morphism with connected fibres

$$
\pi:X\longrightarrow B
$$

to a projective curve. Every $E_i$ in the tail is vertical because $D|_{E_i}\equiv0$.

Only finitely many fibres of a fixed morphism to a curve fail to be smooth and irreducible, and each has finitely many prime components. A prime divisor which is an entire irreducible fibre is numerically proportional to $D$, hence nef; it cannot be a type-III exceptional divisor because $E_i f_i=-2$. Consequently only finitely many vertical prime divisors can be exceptional. This contradicts the infinite tail and proves (1).

## The zero-cube remainder

For a normal exceptional conic surface over genus $g$, the standard weighted discriminant formula is

$$
E^3=8(1-g)-N,\qquad N\ge0,
$$

and Riemann–Roch gives $2E^3+c_2(X)E=12(1-g)$. When $E^3=0$, one has $(g,N)=(0,8)$ or $(1,0)$, giving Chern pairing $12$ or $0$. The weighted singular-fibre interpretation, including normal singular surfaces, is recorded in [reducible-cubic-contraction-finiteness.md](reducible-cubic-contraction-finiteness.md) and does not require reducibility of the cubic.

For $E$ with the full [semismooth double-cover conic description](nonnormal-type-iii-budget.md#geometric-setup), the formula is $E^3=7-3g'-4g$. Zero cube forces $g=g'=1$, and then $c_2(X)E=0$. A divisor in the [exact marked-germ compact scope](ce6-singular-centre-conductor-charge.md#a-conditional-compact-charge) with at least one marked germ has $E^3\le-9$, so does not add a zero-cube case. This proves (2) within the stated geometric union. Since its nonzero-cube exceptions are finite, their numerical cubes and Chern pairings contribute only finitely many extra values. No formula for an arbitrary remaining nonnormal zero-cube divisor is asserted.

The argument does not make the zero-cube case finite. In case B with $k_i=0$, the quotient vectors in (7) are null; they can share a null ray, making $u=v=0$ and avoiding the nonzero-cube contradiction. The rationality step then has no reason to apply, because those divisors need not lie in $\ker q_\alpha$. This is the precise remaining escape in this method.
