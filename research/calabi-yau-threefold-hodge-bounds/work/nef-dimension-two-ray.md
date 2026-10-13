# A numerical-dimension-two nef ray and repeated exceptional divisor

Date: 2026-10-13. Status: new conditional deduction, pending independent review. The conclusion is existence of a fibration on $X$; the argument does not show that the original nef divisor is semiample.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Assume that its closed nef cone $C$ is rational polyhedral and every extremal ray of $\overline{\operatorname{NE}}(X)$ defines a primitive divisorial contraction. Let $D$ be a nonzero rational nef divisor spanning an extremal ray of $C$, and assume

$$
D^3=0,\qquad D^2\not\equiv0.
\tag{1}
$$

Call a Mori extremal ray active if $Df_i=0$. Suppose that the exceptional prime of every active contraction supports exactly one primitive divisorial contraction on $X$, including contractions whose rays are not active. Then $X$ admits a proper algebraic fibration.

Equivalently, if $X$ is nonfibred, every numerical-dimension-two extremal nef ray is incident to a divisorial facet whose exceptional prime supports at least two different primitive divisorial contractions.

The proof produces an explicitly effective rational nef divisor $A$ with $A^3=0$. It uses log abundance for this effective divisor, and not semiampleness of an arbitrary rational nef class.

## Active divisor and rank

Put $n=\rho(X)$ and

$$
q_D(U,V)=DUV,\qquad R=\operatorname{rank}q_D.
$$

Since $D$ is nef, $q_D$ has at most one positive eigenvalue. Since $DH^2>0$ for an ample $H$, its nondegenerate quotient has signature $(1,R-1)$. Condition (1) says that $D$ is a nonzero isotropic vector in that quotient: $q_D(D,D)=0$ but $q_D(D,H)=D^2H>0$.

Let $I$ index the active extremal rays. Since the minimal nef face containing $D$ is its one-dimensional ray, the corresponding facet equations span an $(n-1)$-dimensional space. Hence

$$
|I|\ge n-1.
\tag{2}
$$

The uniqueness hypothesis makes the exceptional primes $E_i$, $i\in I$, distinct. Partition them into

$$
I_0=\{i\in I:D|_{E_i}\equiv0\},
\qquad I_+=I\setminus I_0,
\qquad r_0=|I_0|,\quad r_+=|I_+|.
$$

Every active type-II contraction belongs to $I_0$: its exceptional restriction space is one-dimensional and $D$ vanishes on the contracted ray. An active type-III contraction has the factor identity

$$
q_{E_i}=\frac14(f_i\otimes\gamma_i+\gamma_i\otimes f_i),
\qquad f_i(E_i)=-2,
\qquad\gamma_i\in\overline{\operatorname{NE}}(X)\setminus\{0\}.
\tag{3}
$$

This identity, including nonnormal exceptional divisors, is established in [type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md). Since $f_i(D)=0$, the condition $i\in I_+$ is equivalent to $\gamma_i(D)>0$. Indeed $\gamma_i(D)=0$ gives $DHE_i=0$, and the nef restriction of $D$ to the normalization of $E_i$ must then be numerically trivial. Conversely a trivial restriction forces that intersection to vanish.

For every active divisor, including type II, one has

$$
D^2E_i=0.
\tag{4}
$$

For type III this follows by evaluating (3) on $(D,D)$, and for type II it follows from the trivial restriction.

## The numerically trivial restriction

The classes $E_i$, $i\in I_0$, are linearly independent. Here is an intersection proof which does not assume a simultaneous contraction.

Fix an integral ample $H$ and use its nondegenerate Hodge form $q_H$. Since $D^2H>0$, the restriction of $q_H$ to $D^{\perp_{q_H}}$ is negative definite. Every $E_i$ in $I_0$ lies in that subspace because $DHE_i=0$.

The Gram matrix

$$
M_{ij}=HE_iE_j\qquad(i,j\in I_0)
$$

is negative semidefinite and has nonnegative off-diagonal entries, since distinct effective primes intersect in an effective curve cycle. If $M$ were singular, Perron–Frobenius applied after a sufficiently large scalar shift would give a nonzero nonnegative vector $v$ in its kernel. Then

$$
B=\sum_{i\in I_0}v_iE_i
$$

would have $q_H(B,B)=0$ inside the negative definite space $D^{\perp_{q_H}}$, forcing $B\equiv0$. This contradicts $H^2B>0$. Thus $M$ is negative definite, proving independence.

Moreover $D|_{E_i}\equiv0$ implies $q_D(E_i,-)=0$. The independent classes therefore lie in $\ker q_D$, so

$$
\boxed{r_0\le n-R.}
\tag{5}
$$

## The remaining active divisor

For $i,j\in I_+$ set

$$
S_{ij}=DE_iE_j,\qquad k_i=\frac{\gamma_i(D)}4>0.
$$

Equation (3) gives

$$
\boxed{S_{ij}=k_i f_i(E_j).}
\tag{6}
$$

This is a symmetric rational matrix with negative diagonal and nonnegative off-diagonal entries. Equation (4) puts all $E_i$ in $D^{\perp_{q_D}}$. Since $D$ is a nonradical null vector, the negative index of this orthogonal space is $R-2$, and its remaining directions form its radical. In particular $S$ is negative semidefinite.

If $S$ were negative definite, the $E_i$ would be independent and span a negative definite space of dimension $r_+$, giving

$$
r_+\le R-2.
\tag{7}
$$

But (5) and (7) would contradict (2):

$$
n-1\le r_0+r_+\le(n-R)+(R-2)=n-2.
$$

Consequently $S$ is singular. A scalar shift and Perron–Frobenius produce a nonzero vector $v\ge0$ with $Sv=0$. Since $S$ is rational, the nonempty rational polytope

$$
\{v\ge0:Sv=0,\ \sum_i v_i=1\}
$$

contains a rational point. Choose that point and put

$$
A=\sum_{i\in I_+}v_iE_i.
\tag{8}
$$

This is an effective nonzero rational divisor. Equation (6) gives $f_i(A)=0$ for $i\in I_+$. Every other Mori extremal ray is divisorial, with exceptional prime distinct from every prime occurring in (8), by the uniqueness hypothesis. A general contracted curve of that other ray therefore meets every summand $E_i$ nonnegatively. Hence $A$ is nonnegative on every Mori extremal ray, and so is nef.

Finally (4) gives $D^2A=0$. This prevents $A$ from being big: if $A$ were big, Kodaira's lemma would give $A\equiv\varepsilon H+B$ with $\varepsilon>0$ and $B$ effective, yielding

$$
D^2A=\varepsilon D^2H+D^2B>0
$$

because $D$ is nef. Thus the nef divisor $A$ satisfies $A^3=0$. Threefold log abundance applied to $(X,\delta A)$ for sufficiently small positive rational $\delta$ makes a multiple of $A$ semiample. Since $H^2A>0$, it defines a proper fibration.

## Application and exact obstruction

For $n\ge4$, [chern-null-facet-fibration.md](chern-null-facet-fibration.md) shows that a nonfibred $X$ with rational polyhedral nef cone and no small contraction has no nonbig nef facet. Every facet then contains a big nef class, so every Mori extremal ray is divisorial. The theorem above applies to this residual case.

If every exceptional prime supports only one divisorial contraction, every nonbig extremal nef ray on such a nonfibred $X$ must have numerical dimension one. A Chern-null face generated by several such rays is not ruled out: its interior can contain numerical-dimension-two classes which do not span extremal nef rays, and then the active-facet count (2) is weaker.

The uniqueness issue is real. [Uehara, Proposition 1.3, p. 7](https://arxiv.org/pdf/math/0312498#page=7) explicitly isolates the finite set of exceptional primes supporting two different divisorial contractions. In their presence, distinct active rays need not give distinct exceptional primes. Moreover an effective combination of active exceptional primes may be negative on another ray supported by the same prime, even when that ray is inactive. These are precisely the two places where the proof above needs the stated hypothesis. Finiteness of the repeated-prime set does not itself eliminate either obstruction.
