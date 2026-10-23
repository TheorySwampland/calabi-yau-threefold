# Fixed-target Cox bound for a rigid boundary

Date: 2026-10-23. Status: new fixed-target deduction. Finite generation of the Cox ring and rigidity of every nonnegative boundary combination force a uniformly large boundary part into every section after a fixed class shift. This bounds the plane coefficients in a disjoint positive/negative divisor relation. The positive divisor may contain other planes, and a bounded-degree nonplane remainder gives the required finite collection of class shifts. Uniformity while the target varies is a separate input.

## Fixed-part theorem

Let $T$ be a fixed normal integral projective variety over $\mathbf C$, with finitely generated divisor class group and finitely generated Cox ring. Fix distinct prime Weil divisors $P_1,\ldots,P_r$ satisfying

$$
\boxed{h^0\!\left(T,\mathcal O_T\!\left(\sum_i m_iP_i\right)\right)=1
\quad\text{for every }(m_1,\ldots,m_r)\in\mathbf Z_{\ge0}^r.}
\tag{1}
$$

Here $\mathcal O_T(D)$ is the usual rank-one reflexive sheaf of a Weil divisor. Neither smoothness nor $\mathbf Q$-factoriality is required.

**Theorem.** For every finite collection $\mathscr F\subset\operatorname{Cl}(T)$, there are nonnegative integers $C_1,\ldots,C_r$ such that every nonzero section of class

$$
F+\sum_i m_i[P_i],
\qquad F\in\mathscr F,
\qquad m_i\in\mathbf Z_{\ge0},
$$

has zero divisor containing

$$
\boxed{\sum_i\max\{0,m_i-C_i\}P_i.}
\tag{2}
$$

In particular, if an effective integral divisor $A_+$ of that class does not contain $P_i$ whenever $m_i>0$, then

$$
\boxed{m_i\le C_i\quad\text{for every }i.}
\tag{3}
$$

The constants depend on the fixed target, its boundary divisors, and the finite class set. The theorem does not assume that $A_+$ avoids a divisor $P_i$ with $m_i=0$.

## Generators without boundary factors

Choose the canonical homogeneous Cox section $x_i$ with zero divisor $P_i$. Starting from any finite homogeneous generating set, divide each generator by all the $x_i$ factors appearing in its zero divisor. The quotient is again a homogeneous Cox section: vanishing along $P_i$ identifies it with a section of the class lowered by $[P_i]$.

Adding the $x_i$ and these finitely many quotients still generates the entire Cox ring. Quotients with zero divisor zero are scalar units and can be omitted. We therefore obtain generators

$$
\operatorname{Cox}(T)
=\mathbf C[x_1,\ldots,x_r,y_1,\ldots,y_N],
\tag{4}
$$

where the notation means generation, not algebraic independence, and each $y_j$ has a nonzero effective zero divisor $Q_j$ containing none of the $P_i$.

These are statements about homogeneous sections and their divisors, so they remain valid when the class group has torsion. The standard Cox-sheaf convention and homogeneous-section divisor correspondence are described in [Arzhantsev–Derenthal–Hausen–Laface, *Cox Rings*](https://arxiv.org/abs/1003.4229). No unique factorization of the ungraded ring is used here.

Put

$$
p_i=[P_i],\qquad q_j=[Q_j],
\qquad V=\operatorname{Cl}(T)\otimes_{\mathbf Z}\mathbf R.
$$

The classes $p_i$ are linearly independent in $V$. Otherwise an integral relation, after killing the finite class-group torsion, would yield

$$
\sum_i a_iP_i\sim\sum_i b_iP_i,
\qquad a_i,b_i\ge0,
$$

with unequal coefficient vectors. Both sides would be effective divisors in the one-dimensional section space supplied by (1). They must therefore be the same divisor, which forces $a_i=b_i$ for all $i$, a contradiction.

## Separation from the remaining generator classes

There is a stronger consequence of (1):

$$
\boxed{\sum_j u_jq_j\in\operatorname{span}_{\mathbf R}\{p_i\},
\quad u_j\ge0
\quad\Longrightarrow\quad u_j=0\text{ for all }j.}
\tag{5}
$$

Indeed, a nonzero solution of the displayed rational linear system has a nonzero rational solution. Clear denominators and class-group torsion, and split the coefficients in the boundary span into positive and negative parts. One obtains an actual linear equivalence

$$
\sum_j v_jQ_j+\sum_i b_iP_i
\sim\sum_i a_iP_i,
\qquad v_j,a_i,b_i\in\mathbf Z_{\ge0},
\qquad\sum_jv_j>0.
\tag{6}
$$

The right side cannot be zero, since a nonzero effective divisor has positive degree against an ample polarization. By (1), the left side must equal the right side as an effective divisor. This is impossible because the left side has a component outside the $P_i$.

Apply separation in the quotient $V/\operatorname{span}_{\mathbf R}\{p_i\}$. The finitely many images of $q_j$ have no nonzero nonnegative relation equal to zero, by (5). Thus a rational linear functional exists which is strictly positive on all of them. After clearing denominators, it gives

$$
\boxed{\ell(p_i)=0,
\qquad\ell(q_j)\in\mathbf Z_{>0}.}
\tag{7}
$$

Consequently the cone spanned by the $p_i$ is an exposed simplicial face of the effective cone. This face property is a conclusion of rigidity and finite generation, rather than an extra hypothesis.

## Every section has the claimed fixed factor

Fix $F\in\mathscr F$ and a nonzero section of class $F+\sum_i m_ip_i$. A homogeneous polynomial in the generators (4) represents it. Every monomial occurring in that polynomial has exponents $a_i,b_j\ge0$ satisfying

$$
\sum_i a_ip_i+\sum_j b_jq_j
=F+\sum_i m_ip_i
\quad\text{in }\operatorname{Cl}(T).
\tag{8}
$$

Applying $\ell$ gives

$$
\sum_j b_j\ell(q_j)=\ell(F).
\tag{9}
$$

Since all weights on the left are positive integers, there are only finitely many possible vectors $b$, independently of $m$. If $\ell(F)<0$, there are no sections and nothing to prove.

For any of these finitely many vectors which can occur, independence of the $p_i$ uniquely determines rational numbers $c_i(F,b)$ from

$$
F-\sum_jb_jq_j=\sum_i c_i(F,b)p_i
\quad\text{in }V.
\tag{10}
$$

Equation (8) then forces

$$
a_i=m_i+c_i(F,b).
\tag{11}
$$

The actual monomial can occur only when the right sides are nonnegative integers and the torsion part of (8) also agrees. These extra conditions only remove possibilities.

Choose $C_i$ to be nonnegative integers with $c_i(F,b)\ge-C_i$ for every possible pair $(F,b)$. There are finitely many such pairs. Every monomial representing every section in the theorem is then divisible by

$$
\prod_i x_i^{\max(0,m_i-C_i)}.
$$

The same is true of their sum, regardless of relations or cancellation in the Cox ring. Its zero divisor therefore contains (2). If $m_i>C_i$, that divisor contains $P_i$, proving (3).

This step explains why planes appearing only in the positive divisor cause no exception: no avoidance condition is imposed on them, while the exponents of every active negative-side plane are bounded separately.

## Bounded degree gives finitely many class shifts

Fix an ample Cartier divisor $A$ on $T$, and write $\deg_A D=A^{\dim T-1}D$ for a Weil divisor. Every generator in (4) has positive integral degree. An effective integral divisor $E$ supplies a nonzero homogeneous Cox section of class $[E]$. In any homogeneous polynomial representing it, choose one monomial with nonzero coefficient. Its degree equals $\deg_A E$.

If $\deg_A E\le M$, the sum of that monomial's generator exponents is at most $M$, since every generator has degree at least one. There are only finitely many such monomials, hence only finitely many possible full class-group degrees:

$$
\boxed{\{[E]\in\operatorname{Cl}(T):E\ge0,
\ E\text{ integral},\ \deg_A E\le M\}
\text{ is finite}.}
\tag{12}
$$

This proves the required finiteness in the class group itself, including torsion. A bound only on numerical classes would not be the same input.

## Disjoint positive and negative divisor relation

Fix $e_0$ and $M$. Suppose $\Gamma_+,\Gamma_-$ are effective $\mathbf Q$-divisors with disjoint supports, and for some integer $1\le e\le e_0$,

$$
e\Gamma_+\sim-eK_T+e\Gamma_-,
\qquad e\Gamma_+,e\Gamma_-\text{ integral}.
\tag{13}
$$

Assume

$$
\Gamma_-=\sum_i\alpha_iP_i+E,
\qquad\alpha_i\ge0,
\qquad E\ge0,
\qquad\deg_A E\le M,
\tag{14}
$$

where $E$ contains none of the $P_i$. Set $m_i=e\alpha_i\in\mathbf Z_{\ge0}$. The class shift is

$$
F_e=-e[K_T]+[eE].
\tag{15}
$$

Since $eE$ is integral and has degree at most $e_0M$, (12) makes the possible classes (15) a finite set. Apply the fixed-part theorem to the section with zero divisor $e\Gamma_+$. Disjointness ensures that it avoids $P_i$ whenever $m_i>0$, so every $m_i$ is bounded. Equation (13) consequently bounds

$$
\deg_A(e\Gamma_+)
=\deg_A F_e+\sum_i m_i\deg_A P_i.
$$

Thus

$$
\boxed{\deg_A\Gamma_++\deg_A\Gamma_-
\le C(T,A,\{P_i\},e_0,M).}
\tag{16}
$$

In particular, the desired bound for the positive part holds even when $\Gamma_+$ contains some of the other $P_i$. The proof only uses linear equivalence in (13); replacing it by numerical equivalence would require a separate argument.

For the rank-six application, one may take $e_0=12$ once the divisorial balance relation and the bounded nonplane remainder have been established. This note is a fixed-target statement. Passing to a family requires additional uniform data; finite generation separately on every fiber is not asserted here to supply that uniformity automatically. The [uniform Mori chamber argument](uniform-mori-chamber-rigid-boundary-bound.md) obtains the required bound for canonical Fano targets from finite uniform linear fixed-part maps, using the stated Choi–Li–Zhou family theorem without requiring bounds for full Cox generators.

## A smaller finite-generation input

For a fixed class $F$, define the multigraded module

$$
\mathcal M_F
=\bigoplus_{m\in\mathbf Z_{\ge0}^r}
H^0\!\left(T,\mathcal O_T\!\left(F+\sum_i m_iP_i\right)\right)
\tag{17}
$$

over $\mathbf C[x_1,\ldots,x_r]$, where multiplication uses the canonical plane sections. Finite generation of this module already implies the fixed-part conclusion. Indeed, if its homogeneous generators have multidegrees $a^{(1)},\ldots,a^{(s)}$, every section in multidegree $m$ is a sum of the generators multiplied by monomials $x^{m-a^{(j)}}$. All terms are divisible by $x_i^{\max(0,m_i-\max_j a_i^{(j)})}$.

Conversely, (2) allows every section to be divided by the indicated simultaneous boundary factor, leaving a multidegree in the finite box $0\le m_i\le C_i$. Bases of those finitely many finite-dimensional spaces generate $\mathcal M_F$. Thus the fixed-part conclusion is equivalent to finite generation of these shifted modules over the canonical boundary polynomial ring. Uniform generator multidegrees for the finitely many relevant offsets would suffice for the application, without uniform finite generation of the entire Cox ring.
