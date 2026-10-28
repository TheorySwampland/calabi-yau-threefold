# Sections on a birational adjoint model

Date: 2026-10-28. Status: new uniform section lower bound for the proposed birational adjoint class, with proof below, pending separate mathematical review. The exceptional canonical divisor is retained throughout. The result supplies sections proportional to the adjoint volume on every admissible smooth model. It does not transfer the original Calabi–Yau minimum's atomicity or covering-curve floor.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $T$ be any smooth projective variety birational to $X$, and let $L$ be an integral Cartier divisor such that

$$
L\text{ is nef and big},
\qquad A:=L-K_T\text{ is nef and big}.
\tag{1}
$$

Set $\nu=L^3$. Then

$$
\boxed{
36h^0(T,L)\ge3L^2A+LA^2+A^3>\nu.
}
\tag{2}
$$

In particular,

$$
\boxed{h^0(T,L)>\nu/36.}
\tag{3}
$$

There is also the canonical intersection budget

$$
\boxed{0\le K_TL^2\le\frac23\nu.}
\tag{4}
$$

These conclusions do not require $L^3$ to minimize anything. They therefore apply to every pair in the actual invariant

$$
\mu_{\rm adj}(X)=
\min\{L^3:(T,L)\text{ satisfies (1), }T\text{ smooth projective and birational to }X\}
$$

studied in [adjoint-minimum-production.md](adjoint-minimum-production.md). That note owns its existence, uniform birational-system construction, and actual blowup alternatives.

## Birational canonical and Euler data

The source volume form gives an effective canonical divisor on $T$. Its section ring is birationally that of $X$, so

$$
K_T\ge0,\qquad \operatorname{vol}(K_T)=0.
\tag{5}
$$

One can see regularity by resolving the birational map to the smooth source and pushing the pulled-back volume form to $T$. Birational invariance of the structure-sheaf cohomology gives

$$
\chi(\mathcal O_T)=\chi(\mathcal O_X)=0.
$$

Hirzebruch–Riemann–Roch therefore also gives

$$
K_Tc_2(T)=-24\chi(\mathcal O_T)=0.
\tag{6}
$$

This is a numerical equality, not the assertion $K_T=0$. The latter is generally false on the models under consideration.

## Riemann–Roch with the exceptional term retained

Because $L-K_T=A$ is nef and big, Kawamata–Viehweg vanishing gives $H^i(T,L)=0$ for $i>0$. Riemann–Roch in dimension three consequently yields

$$
\begin{aligned}
12h^0(T,L)
&=L(L-K_T)(2L-K_T)+Lc_2(T)\\
&=L^2A+LA^2+Lc_2(T).
\end{aligned}
\tag{7}
$$

By (6), $Lc_2(T)=Ac_2(T)$.

We use [Broustet–Höring, *Effective non-vanishing conjectures for projective threefolds*, arXiv:0811.3059v2, Corollary 3.13](https://arxiv.org/pdf/0811.3059). Its hypotheses are that the smooth projective variety has pseudoeffective canonical divisor, the twisting divisor $A$ is nef, and $K_T+A$ is nef. They hold by (1) and (5). In dimension three, taking its ample polarization to the nef limit $A$ gives

$$
Ac_2(T)\ge-\frac23K_TA^2-\frac13A^3
=-\frac23LA^2+\frac13A^3.
\tag{8}
$$

The limit is legitimate because the inequality is linear in the polarization. It does not require $A$ to be ample or $T$ to be minimal. Combining (7) and (8) proves

$$
36h^0(T,L)\ge3L^2A+LA^2+A^3.
\tag{9}
$$

To compare this expression with $L^3$, apply the algebraic Morse inequality for two nef Cartier classes, [Boucksom–Favre–Jonsson, *Differentiability of volumes of divisors and a problem of Teissier*, Proposition 3.3](https://arxiv.org/pdf/math/0608260):

$$
\operatorname{vol}(L-A)\ge L^3-3L^2A.
$$

Its left side is zero by (5). Hence

$$
3L^2A\ge L^3.
\tag{10}
$$

The remaining terms in (9) are positive, since $L,A$ are nef and big and $A^3>0$. This proves (2)–(3). Finally,

$$
K_TL^2=L^3-L^2A\le\frac23L^3,
$$

and effectivity of $K_T$ gives its nonnegativity. This proves (4).

## Why the old coefficient cannot be copied

The source formula $h^0(X,H)=H^3/6+c_2(X)H/12$ does not remain valid with $H$ replaced by $L$ on a nonminimal birational model.

For an actual blowup $\pi:T=\operatorname{Bl}_qX\to X$ of a smooth point, take an ample $H$ and an integer $b\ge0$ for which

$$
L=\pi^*H-bE,
\qquad L-K_T=\pi^*H-(b+2)E
$$

are nef and big. Vanishing and the point-jet length give the exact identity

$$
\boxed{
h^0(T,L)
=\frac{L^3}{6}+\frac{c_2(X)H}{12}
-\frac{b^2}{2}-\frac b3.
}
\tag{11}
$$

The negative terms are genuine. To obtain an actual family in this scope, fix any ample $H_0$ and a point $q$, choose $0<\beta<\epsilon(H_0;q)$, and take $H=nH_0$, $b=\lfloor\beta n\rfloor$. Both required classes are ample for sufficiently large $n$. The negative quadratic term in (11) then dominates its linear Chern term, so $h^0(T,L)<L^3/6$. This family is not asserted to realize the global adjoint minimum. It shows why a new estimate such as (3) is needed even inside the actual admissible class.

## The covering-curve and atomicity gates

The companion minimization argument produces alternatives involving $A=L-K_T$: small $A^3$, a covering family of curves of small $A$-degree, or a covering family of surfaces of small $A^2$-degree. Its proof uses actual admissible point blowups and the Ein–Küchle–Lazarsfeld theorem, rather than a transferred source curve floor.

For a general member $C$ of a covering curve family, effectivity of $K_T$ gives

$$
L\cdot C=A\cdot C+K_T\cdot C,
\qquad K_T\cdot C\ge0.
\tag{12}
$$

The aggregate inequality (4) does not give a proved uniform bound for the last term along the low-$A$-degree families. Thus these alternatives are not yet bounded $L$-degree families, and still less bounded-degree families for an integral trace on a smooth Calabi–Yau source. No assertion that the missing term is realized with arbitrary prescribed size is needed for this gap.

Likewise, the earlier atomicity proof used the minimum among integral big movable source classes and a program on a smooth $K$-trivial model. Here a moving part obtained from $|L-D|$ is not automatically an admissible competitor: after resolving its base, one must still prove that both the resulting integral divisor and its difference with the new canonical divisor are nef and big. Removing a fixed divisor or changing the subsystem does not supply that second condition.

No counterexample to atomicity at a true global adjoint minimizer is claimed. Rather, no proof of that property has been obtained, and the original source argument does not establish it. The same distinction applies to a proposed covering-curve floor for $A$.

## Outcome

The admissible class retains a linear supply of sections, with the uniform bound (3), and a controlled global canonical intersection (4). These conclusions include arbitrary effective exceptional canonical divisors and require no point-only resolution hypothesis.

They are valid inputs for the companion adjoint-minimum program. They do not turn its low-$A$-degree alternatives into a bounded source class, prove atomicity, or justify applying the original Calabi–Yau minimum's covering-curve theorem to $T$. Those are the remaining production requirements; no unrestricted Hodge bound follows from this note.
