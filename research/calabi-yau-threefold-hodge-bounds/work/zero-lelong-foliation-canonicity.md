# Zero Lelong number and occupied foliation canonicity

Batch-forty-three consequence: [elliptic normal linearization](canonical-vector-elliptic-linearization.md) forces the restricted vector twist to have order at most two and confines possible nilpotent residue to rank-one normal-derivative components. In the mixed configuration A≡B and A−B is torsion. The remaining configurations are not excluded.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. This note uses the accepted zero-Lelong theorem as an input and proves a new discrepancy criterion. Combined with an Atiyah lifting argument on elliptic curves, the criterion excludes two occupied vectors of arbitrary actual Weil degrees.

## Result

Keep the canonical endpoint and actual Weil grading of [the occupied boundary theorem](boundary-weil-form-structure.md). In particular,

$$
g:X\longrightarrow Y
$$

is crepant, $X$ is a smooth simply connected strict projective Calabi–Yau threefold, and $Y$ is projective, $\mathbf Q$-factorial and canonical with $K_Y\simeq\mathcal O_Y$. An occupied class $B$ is nonzero, nef and of numerical dimension one. It has no effective positive multiple. All occupied degrees lie on one numerical boundary ray, but their actual Weil classes, including torsion, remain distinct data.

The new conclusions are as follows.

* Every foliation defined by an occupied vector or an occupied integrable one-form has canonical singularities on $Y$.
* An occupied vector which preserves an accepted null elliptic curve vanishes identically on its finite formal uniformizing curve.
* If an occupied one-form $\alpha$ exists, every occupied vector vanishes along every reduced elliptic component of its coefficient zero scheme.
* Two occupied vectors cannot exist. Consequently

$$
\boxed{
n_1\le1,\qquad n_2\le1,\qquad
(n_1,n_2)\in\{(0,0),(1,0),(0,1),(1,1)\}.
}
\tag{1}
$$

In the mixed case, the new support statement is

$$
\boxed{
\operatorname{Supp}(\mathcal Z_\alpha)
\subseteq\operatorname{Supp}(\mathcal Z_v).
}
\tag{2}
$$

Equation (2) is a statement about reduced support. It does not identify the two full coefficient ideals or replace the full stack zero scheme in [the vector Atiyah residue map](vector-zero-atiyah-residue.md).

The remaining cases in (1), including the form-free endpoint, are not excluded.

## Accepted current input

The [numerical-dimension-one current theorem](nef-dimension-one.md#current-and-cohomology), based on [Lazić–Oguiso–Peternell, Theorem 3.8](https://arxiv.org/html/1601.01273#S3), supplies the following input. If $B$ is a nonzero rational boundary class as above, every closed positive current representing $g^*B$ has zero Lelong number everywhere. The same holds after pulling such a current to a higher smooth model.

Indeed, a Cartier multiple of $g^*B$ is nef of numerical dimension one and is not semiample: semiampleness would give a nonzero section of a positive multiple of $B$ on $Y$. Scaling the class does not affect the assertion that all Lelong numbers vanish.

This input concerns every positive current in the class. It is stronger than the existence of one current with minimal singularities and zero Lelong numbers. The argument below needs the former statement.

## A discrepancy criterion retaining exceptional correction

Let $\mathcal F$ be a foliation on $Y$ such that

$$
K_{\mathcal F}\sim_{\mathbf Q}B
\tag{3}
$$

for a boundary class satisfying the preceding current input. Choose any smooth projective model

$$
f:Z\longrightarrow Y
$$

dominating $X$, and let $\mathcal G$ be the saturated transform of $\mathcal F$. Write the actual discrepancy formula

$$
K_{\mathcal G}
\sim_{\mathbf Q} f^*B+A,
\qquad
A=\sum_E a_E E,
\tag{4}
$$

where the sum is over the $f$-exceptional primes. No sign is assumed for $A$.

The variety $Z$ is non-uniruled. Equivalently here, its canonical bundle is pseudoeffective, since it is birational to $X$. Apply [Campana–Păun, Theorem 1.3 with zero boundary](https://www.numdam.org/item/10.1007/s10240-019-00105-w.pdf), to the torsion-free image of $\Omega_Z^1\to\mathcal G^*$. Its determinant is $K_{\mathcal G}$, so this line bundle is pseudoeffective. Thus there is a closed positive $(1,1)$-current

$$
S\in c_1(K_{\mathcal G}).
\tag{5}
$$

Push it forward to $Y$. The resulting current

$$
T=f_*S
\tag{6}
$$

has local potentials and represents $c_1(B)$. Here the exceptional correction in (4) is allowed: on the complement of the exceptional image, the metric is a metric on $B$, and its positive local weights extend across the codimension-two exceptional image. This is the current-extension argument in [Das–Hacon, proof of Lemma 2.6](https://arxiv.org/html/2306.11708#S2), where the upstairs class also differs from a pullback by an exceptional real divisor. In the present quotient endpoint, the extension may equivalently be checked on finite smooth quotient charts. Taking a Cartier multiple handles the $\mathbf Q$-line bundle.

The pullback $f^*T$ is therefore a well-defined positive current. Write $f=g\circ h$; then

$$
f^*T=h^*(g^*T).
$$

The current $g^*T$ represents $g^*B$, so the accepted input gives

$$
\nu(f^*T,E)=0
\quad\text{for every prime }E\subset Z.
\tag{7}
$$

The currents $S$ and $f^*T$ agree off the exceptional divisor. Their difference is a closed current of order zero supported there. The support theorem consequently makes it a real linear combination of the integration currents of exceptional primes. Its cohomology class is $[A]$ by (4). Exceptional prime classes are independent over $Y$: an exceptional real divisor numerically trivial over $Y$ is both relatively nef and relatively anti-nef, so the negativity lemma makes it zero. It follows that the current identity is exactly

$$
S=f^*T+\sum_E a_E[E].
\tag{8}
$$

Taking generic divisorial Lelong numbers in (8), and using (7), gives

$$
\boxed{a_E=\nu(S,E)\ge0.}
\tag{9}
$$

Any exceptional valuation occurs on a smooth model dominating $X$, so (9) proves that $\mathcal F$ has canonical singularities.

The proof does not require $K_{\mathcal G}=f^*B$ on an initial resolution, and it does not assume that Weil-twisted tensor pullbacks have no poles. Every exceptional correction is kept in (4) and is determined in (8).

## Application to an occupied form

An occupied vector of Weil degree $B$ gives a saturated rank-one foliation with tangent determinant $\mathcal O_Y(-B)$. An occupied one-form of degree $B$ is integrable by the accepted null-form argument and defines a saturated rank-two foliation with normal determinant $\mathcal O_Y(B)$. The absence of divisorial zeros, together with $K_Y\simeq\mathcal O_Y$, gives in either case

$$
K_{\mathcal F}\sim_{\mathbf Q}B.
\tag{10}
$$

The criterion therefore applies to both kinds of occupied foliation.

For the codimension-one foliation needed below, canonicity also holds on each finite smooth uniformizing chart. One can use [Spicer, Proposition 2.3.5 and Corollary 2.3.7](https://escholarship.org/content/qt6b09m4t1/qt6b09m4t1.pdf): for a finite morphism, the foliated Riemann–Hurwitz correction is

$$
\sum_E\epsilon(E)(r_E-1)E,
\qquad \epsilon(E)\in\{0,1\}.
\tag{11}
$$

Because a quotient chart is quasi-étale, its foliation canonical class is the pullback of $K_{\mathcal F}$. On higher models the corresponding discrepancy is

$$
a_{E'}=r_Ea_E+\epsilon(E)(r_E-1).
\tag{12}
$$

Thus nonnegative downstairs discrepancies remain nonnegative upstairs. Conversely, a negative discrepancy on a smooth quotient chart forces a negative downstairs discrepancy. This retains the ramification correction and does not equate stack and coarse discrepancies without it.

## An Atiyah lift cannot act freely on an elliptic curve

Since a form is occupied, $Y$ has quotient singularities everywhere. Let $\mathcal Y$ be its smooth canonical stack and let

$$
0\ne v\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L),
\qquad \mathcal L=\mathcal O_{\mathcal Y}(B).
$$

Fix an ample Cartier line bundle $A$ on $Y$, and use the same symbol for its pullback to $\mathcal Y$. The Atiyah algebra of $A$ sits in

$$
0\longrightarrow\mathcal O_{\mathcal Y}
\longrightarrow\operatorname{At}(A)
\longrightarrow T_{\mathcal Y}
\longrightarrow0.
\tag{13}
$$

The [actual-Weil scalar acyclicity theorem](weil-boundary-acyclicity-and-collar-obstruction.md) gives $H^1(\mathcal Y,\mathcal L)=0$. Tensor (13) by $\mathcal L$. Every $v$ lifts to a section of $\operatorname{At}(A)\otimes\mathcal L$, equivalently a holomorphic differential operator

$$
\mathscr D_v:A\longrightarrow A\otimes\mathcal L
\tag{14}
$$

of order at most one whose symbol is $v$. Its Leibniz rule is

$$
\mathscr D_v(fs)=f\mathscr D_v(s)+v(f)s.
\tag{15}
$$

Uniqueness also follows from $H^0(\mathcal L)=0$, although existence is sufficient here.

Let $C$ be an accepted null elliptic curve preserved by $v$, and let $C'$ be its finite formal uniformizing elliptic curve. Pull the operator and the line bundles to that formal neighbourhood. Preservation of the reduced curve means that its ideal $I_{C'}$ satisfies

$$
v(I_{C'})\subseteq I_{C'}\mathcal L.
$$

Equation (15) then makes $\mathscr D_v$ descend to a differential operator on $A|_{C'}$ with symbol

$$
v|_{C'}\in H^0(C',T_{C'}\otimes\mathcal L|_{C'}).
\tag{16}
$$

The twist has degree zero on $C'$. If (16) is nonzero, the equality $T_{C'}\simeq\mathcal O_{C'}$ shows that $\mathcal L|_{C'}$ is trivial and that the symbol is nowhere zero. After choosing this trivialization, $v|_{C'}$ is a nowhere-zero ordinary vector field. Multiplying the restricted operator by its dual holomorphic one-form gives a holomorphic connection on $A|_{C'}$.

A line bundle on a compact smooth curve admitting a holomorphic connection has degree zero. But $C'\to C\subset Y$ is finite and nonconstant and $A$ is ample, so

$$
\deg(A|_{C'})>0.
\tag{17}
$$

This contradiction proves

$$
\boxed{v|_{C'}=0.}
\tag{18}
$$

Only restriction of the lifted operator to the reduced curve was used in this lemma. The lemma makes no assertion that every section of the full coefficient zero scheme is determined by that restriction.

## Excluding two occupied vectors

Suppose there are two independent occupied vectors

$$
v\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L_1),
\qquad
w\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L_2).
\tag{19}
$$

Their line bundles can have different actual Weil degrees. The accepted finite-section theorem makes them generically independent. With the volume form $\Omega$, their wedge gives the nonzero occupied one-form

$$
\alpha=\iota_w\iota_v\Omega
\in H^0(\mathcal Y,\Omega^1_{\mathcal Y}\otimes\mathcal L_1\otimes\mathcal L_2).
\tag{20}
$$

Its actual degree is $B_1+B_2$, including torsion. The accepted boundary theorem gives a nonempty elliptic coefficient zero set for $\alpha$. It also proves that every occupied vector preserves its full coefficient ideal: locally, $\alpha(v)=0$ and integrability give

$$
\mathcal L_v\alpha=h\alpha,
\qquad
v(\alpha_i)=h\alpha_i-\sum_j\alpha_j\partial_i v_j.
\tag{21}
$$

The function $h$ extends across the codimension-two zero set. Preservation of the radical in characteristic zero makes $v$ and $w$ tangent to every reduced elliptic component.

Apply (18) separately to $v$ and $w$ on any such component $C$. On its smooth uniformizing chart,

$$
v|_C=w|_C=0,
\qquad
\alpha\in I_C^2\Omega^1\otimes\mathcal L_1\otimes\mathcal L_2.
\tag{22}
$$

Blow up the smooth curve. The ambient discrepancy is one, while every coefficient of the raw pullback of $\alpha$ vanishes along the exceptional divisor to order at least two. Saturating the pulled-back conormal therefore gives

$$
a(E',\mathcal F)\le1-2=-1.
\tag{23}
$$

This contradicts the canonicity proved in (9) and transferred to the chart by (12). Equivalently, blow up the reduced closed stack curve first and take its coarse modification; (12) gives a negative discrepancy on a projective birational model of $Y$. The local exceptional valuation is thus not being treated as an unproved global algebraic valuation.

It follows that $n_2\le1$. Together with the accepted $n_1\le1$, this proves (1). The same Atiyah argument applied to any mixed pair proves (2), without needing two vectors.

## Remaining issue

Every occupied vector still has the full stack coefficient zero scheme from the previous batch, with

$$
h^0(\mathcal Z_v,\mathcal L|_{\mathcal Z_v})
\ge\left\lceil\frac{\rho(Y)}2\right\rceil.
$$

The discrepancy argument does not turn these sections into sections on the reduction or supply an upper bound for their nilpotent contribution. It removes the two-vector pattern by combining global current rigidity with the action of an Atiyah lift on a preserved elliptic curve. The remaining occupied cases require a further argument, and a form-free endpoint still requires production of a suitable tensor or a different obstruction.
