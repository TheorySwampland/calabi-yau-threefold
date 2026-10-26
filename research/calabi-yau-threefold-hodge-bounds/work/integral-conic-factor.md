# Integral conic factor and square-zero accumulation

Date: 2026-10-13. Status: a new deduction from the normal conic restriction formula and cone geometry, pending independent review. This note closes the numerical-dimension-two alternative left in [conic-hessian-accumulation.md](conic-hessian-accumulation.md). Its remaining square-zero alternative is excluded using pairwise effectivity in [nef-square-zero-contraction-finiteness.md](nef-square-zero-contraction-finiteness.md).

Scope correction: 2026-10-27. The normal-divisor factor and accumulation arguments are unchanged. The former finite discard of arbitrary nonnormal divisors is restricted to the explicit conic class in [the corrected sign note](fixed-model-conic-sign-finiteness.md#nonnormal-divisor); applying the conclusions to all type-III contractions requires separate control of the other nonnormal members.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold. Write

$$
V=N^1(X)_{\mathbf R},\qquad \Lambda=N^1(X)_{\mathbf Z}/\mathrm{tors},
\qquad q_v(A,B)=vAB.
$$

Let $E$ be a normal exceptional divisor of a primitive type-III contraction, let $f\in N_1(X)_{\mathbf R}=V^*$ be its whole general conic fibre class, and assume $k=E^3<0$. Define

$$
\boxed{\gamma_E=-2E^2-\frac{k}{2}f.}
\tag{1}
$$

The following assertions hold without strict Chern positivity.

* The class $\gamma_E$ is a nonzero lattice point of $\Lambda^*=\operatorname{Hom}(\Lambda,\mathbf Z)$ in the closed Mori cone $\overline{\operatorname{NE}}(X)$.
* The rank-two form has the integral-factor decomposition

    $$
    \boxed{q_E=\frac14(f\otimes\gamma_E+\gamma_E\otimes f),
    \qquad \gamma_E(E)=-k>0.}
    \tag{2}
    $$

* For every fixed ample integral $H$ and real $J$, only finitely many such contractions satisfy

    $$
    H\gamma_E=\frac{2H^2E}{Hf}\le J.
    \tag{3}
    $$

    In fact, each fixed value of the vector $\gamma_E$ contributes at most two primitive contraction rays.

Now assume additionally

$$
c_2(X)D>0\qquad(0\ne D\in\operatorname{Nef}(X)_{\mathbf R}).
\tag{4}
$$

For every infinite sequence of distinct normal type-III exceptional divisors, every subsequential limit

$$
\frac{E_i}{H^2E_i}\longrightarrow\alpha
$$

is a nonzero real nef class satisfying

$$
\boxed{H^2\alpha=1,\qquad \alpha^2=0,\qquad
\operatorname{rank}q_\alpha\le2,\qquad c_2(X)\alpha>0.}
\tag{5}
$$

The sequence is assumed normal; no finite discard of arbitrary nonnormal divisors is used. The alternative $\nu(\alpha)=2$ is impossible for this sequence.

Consequently, (4) and

$$
\{0\ne\alpha\in\operatorname{Nef}(X)_{\mathbf R}:
\alpha^2=0,\ \operatorname{rank}q_\alpha\le2\}=\varnothing
\tag{6}
$$

imply finiteness of all primitive type-III contractions with normal exceptional divisor on $X$. If the nonnormal members outside the explicit semismooth smooth-centre conic class are independently known to be finite, all primitive type-III contractions are then finite. Unlike the criterion in [singular-cubic-type-iii-finiteness.md](singular-cubic-type-iii-finiteness.md), (6) only excludes low-rank singular classes in the actual real nef cone. The price for this weaker normal-divisor exclusion is hypothesis (4).

## An integral functional from the second factor

The normal conic restriction input is the two-dimensional rational image of $N^1(X)$ on $E$, with basis $K_E$ and the fibre divisor. The pairing in this basis is

$$
\begin{pmatrix}k&-2\\-2&0\end{pmatrix}.
$$

This is [Uehara, Fact (iii), p. 6](https://arxiv.org/pdf/math/0312498#page=6), with the normal Du Val case included in the existing geometric-input notes. For an ample integral divisor $A$, put

$$
m_A=A^2E>0,\qquad s_A=AE^2,\qquad d_A=Af>0.
$$

Write the rational restriction as

$$
A|_E\equiv-\frac{d_A}{2}K_E+b_Af.
$$

The coefficient $b_A$ varies linearly with $A$. The intersection identities are

$$
s_A=-\frac{d_Ak}{2}-2b_A,\qquad
m_A=\frac{d_A^2k}{4}+2d_Ab_A,\qquad
4b_A^2=s_A^2-m_Ak.
\tag{7}
$$

Since $k<0$ and $m_A>0$, the middle identity gives $b_A>0$. The last identity shows that the rational number $2b_A$ is an integer: its square is an integer. Moreover, $s_A^2-m_Ak>s_A^2$, so

$$
j_A=2b_A-s_A>0.
$$

Combining the first two identities in (7),

$$
j_A=-2s_A-\frac{k}{2}d_A
=\gamma_E(A),\qquad
2m_A=d_Aj_A.
\tag{8}
$$

Thus $\gamma_E(A)$ is a positive integer for every ample integral $A$. This argument does not require the extra sign $s_A>0$.

Every integral numerical divisor class $D$ is the difference of two ample integral classes: choose an ample integral $A_0$ and sufficiently large $N$, and write $D=(NA_0+D)-NA_0$. Therefore $\gamma_E(D)\in\mathbf Z$ for all $D\in\Lambda$, proving $\gamma_E\in\Lambda^*$. The statement concerns the dual divisor lattice. It does not assert that $\gamma_E$ is represented by an integral effective curve.

Equation (8) is a polynomial identity in $A$, because it holds on the ample cone. Polarization gives (2). Evaluating (1) on $E$ and using $Ef=-2$ gives

$$
\gamma_E(E)=-2k-\frac{k}{2}(-2)=-k.
$$

Finally, $\gamma_E$ is positive on the ample cone and hence nonnegative on its closure, the nef cone. Cone duality identifies the latter dual with $\overline{\operatorname{NE}}(X)$. Since its pairing with an ample class is positive, $\gamma_E\ne0$.

## A fixed factor gives at most two rays

Fix a nonzero covector $\gamma\in V^*$. Consider the real linear subspace

$$
U_\gamma=
\{u\in V:q_u=\tfrac14(\gamma\otimes\eta_u+\eta_u\otimes\gamma)
\text{ for some }\eta_u\in V^*\}.
\tag{9}
$$

Multiplication by a fixed nonzero linear form is injective, so the covector $\eta_u$ is unique and varies linearly with $u$. Every $q_u$ has rank at most two. An exceptional class with $\gamma_E=\gamma$ lies in $U_\gamma$ and has $\eta_E=f$.

Suppose at least one such exceptional class $e$ exists. Then $\gamma(e)=-e^3>0$. Symmetry of the cubic tensor, applied to $u,v\in U_\gamma$, gives

$$
\gamma(v)\eta_u-\gamma(u)\eta_v
=\bigl(\eta_v(u)-\eta_u(v)\bigr)\gamma.
\tag{10}
$$

Taking $v=e$ shows that every $\eta_u$ belongs to the fixed two-dimensional covector space

$$
L=\langle\gamma,f_e\rangle.
$$

The two generators are independent because $q_e$ has rank two. Thus every fibre class associated with $\gamma_E=\gamma$ lies in $L$. It spans an extremal ray of the closed Mori cone, and hence an extremal ray of

$$
\overline{\operatorname{NE}}(X)\cap L.
$$

This is a pointed closed cone in a two-dimensional vector space. It has at most two extremal rays. A primitive contraction ray determines its contraction and exceptional divisor, proving the claimed bound of two. This is the common-factor mechanism of [linear-hessian-contraction-finiteness.md](linear-hessian-contraction-finiteness.md), with the nonzero value $\gamma(e)$ selecting its common-kernel alternative directly.

For a fixed ample $H$, the set

$$
\{\gamma\in\overline{\operatorname{NE}}(X):0<H\gamma\le J\}
$$

is bounded. Indeed, the section $H\gamma=1$ of the closed Mori cone is compact because $H$ lies in the interior of its dual cone. A bounded set contains only finitely many points of $\Lambda^*$. Applying the preceding two-ray bound to each such lattice point proves (3).

## Elimination of numerical dimension two

Assume (4), fix a very ample integral $H$, and take an infinite sequence of distinct normal exceptional divisors. Put

$$
m_i=H^2E_i,\qquad s_i=HE_i^2,\qquad
k_i=E_i^3,\qquad c_i=c_2(X)E_i.
$$

The established compactness argument uses $E_i+4H$ nef, the compact slice $H^2D=1$, and strict Chern positivity. Bounded exceptional degree gives only finitely many divisors, so $m_i\to\infty$. Every subsequential limit $\alpha$ is nef with $H^2\alpha=1$ and $c_2(X)\alpha>0$.

The base genera $g_i$ are bounded on fixed $X$, and

$$
2k_i+c_i=\kappa_i,\qquad \kappa_i=12(1-g_i).
$$

Therefore $k_i<0$ eventually, $\alpha^3=0$, and $\operatorname{rank}q_\alpha\le2$. These inputs and their sources are recorded in [conic-hessian-accumulation.md](conic-hessian-accumulation.md).

For the eventual negative-cube terms set $j_i=H\gamma_{E_i}$. The bounded-factor theorem proves

$$
j_i\longrightarrow\infty.
\tag{11}
$$

The fibre degree $d_i=Hf_i$ also tends to infinity by the bounded-degree Hilbert-component argument in [fixed-model-conic-sign-finiteness.md](fixed-model-conic-sign-finiteness.md). Equation (8) gives $j_i/m_i=2/d_i\to0$. The scalar intersection identity is

$$
c_i m_i-4j_i s_i=\kappa_i m_i+2j_i^2.
$$

Divide by $m_i^2$ and use the normalization to obtain

$$
j_i\,H(E_i/m_i)^2\longrightarrow\frac{c_2(X)\alpha}{4}>0.
\tag{12}
$$

Combining (11) and (12) forces $H\alpha^2=0$. For nef $\alpha$ this is equivalent to $\alpha^2=0$ numerically, proving (5). In particular, no infinite normal exceptional sequence under (4) can have a nef limit of numerical dimension two.

If (6) holds, an infinite normal sequence would produce the forbidden class (5). Normal type-III contractions are therefore finite. Under (4), the specified nonnormal conic class is finite by the scoped Chern bound in the fixed-model sign note. Other nonnormal members require the additional finiteness hypothesis before this proves finiteness of all type-III contractions.

## Remaining boundary

Under (4), $\rho(X)>40$, and absence of a small contraction, the high-rank wall-accumulation argument implies that absence of a proper fibration forces infinitely many type-III contractions. If only finitely many nonnormal members lie outside the specified conic class, the present result then forces an actual nonzero real nef class $\alpha$ with $\alpha^2=0$ and $\operatorname{rank}q_\alpha\le2$. The numerical-dimension-two alternative is removed for that normal sequence. An infinite family in the remaining nonnormal class is not reduced to (5) by this argument.

Such an $\alpha$ need not be rational. Rationality would yield a semiample nef divisor with positive Chern pairing and hence a proper fibration, but no rationality assertion has been proved here. In the residual sequence, both $j_i=H\gamma_{E_i}$ and $d_i=Hf_i$ go to infinity, with $j_id_i=2m_i$.

The companion [square-zero finiteness note](nef-square-zero-contraction-finiteness.md) uses the cross-intersections of distinct exceptional divisors and their ruling fibres. It rules out the simultaneous normal escape and proves normal type-III finiteness under strict Chern positivity, with the same additional nonnormal issue for an unrestricted conclusion. The present factor argument remains the arithmetic input which first forces the normal sequence to the square-zero boundary; neither note gives a uniform bound across Calabi–Yau threefolds.
