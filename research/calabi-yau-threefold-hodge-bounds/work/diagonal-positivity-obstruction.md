# Diagonal positivity and the remaining cotangent twist

## Status

New conditional deduction, pending review.

This note gives a sufficient geometric condition for the low-twist vanishings left open by the accepted jet-bundle cutoff. It also gives a degree bound when the lowest vanishing fails under that condition. It does not prove that a primitive very ample polarization satisfies the condition.

Let $X$ be a smooth complex projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be an ample Cartier divisor. Write

$$
d=H^3,\qquad c=c_2(X)H,\qquad e=c_3(X).
$$

On the blow-up

$$
f:B=\operatorname{Bl}_{\Delta}(X\times X)\longrightarrow X\times X
$$

let $E$ be the exceptional divisor and $H_i=f^*p_i^*H$. Put

$$
D_t=H_1+H_2-tE.
$$

The main conclusion is:

* If $D_4$ is nef, then $d\ge128$ and $H^q(X,\Omega_X^1(kH))=0$ for every $q>0$ and $k\ge3$.
* If $D_4$ is nef and $d\ge564$, the same vanishing holds for every $k\ge2$.
* Consequently, if $D_4$ is nef and $H^1(X,\Omega_X^1(2H))\ne0$, then $128\le d\le563$. If also $h^{1,1}(X)=1$, then $h^{2,1}(X)\le704$.
* For very ample $H$, the recent bound $e\ge-6c$ improves the second threshold to $d\ge541$ and the last bounds to $d\le540$ and $h^{2,1}(X)\le676$.

The bound $564$ uses classical blow-up, vanishing, and intersection theory, together with $c\ge0$ for a threefold with numerically trivial canonical class. The improvement to $541$ is explicitly separated because it uses Kanazawa's September 2026 preprint.

## Vanishing from the diagonal

For positive integers $a,b$, set

$$
L_{a,b}=aH_1+bH_2,\qquad A_{a,b}=L_{a,b}-4E.
$$

**Proposition.** If $A_{a,b}$ is nef and big, then

$$
H^q(X,\Omega_X^1((a+b)H))=0\qquad(q>0).
$$

The multiplication map for $aH,bH$ and the corresponding Gaussian map are also surjective.

**Proof.** The diagonal has codimension three, so $K_B=2E$. For $r\ge0$, the standard blow-up identities give

$$
f_*\mathcal O_B(-rE)=\mathcal I_\Delta^r,
\qquad
R^jf_*\mathcal O_B(-rE)=0\quad(j>0).
$$

For completeness, the higher-direct-image assertion follows from relative Serre vanishing for sufficiently large $r$ and descending induction using $\mathcal O_E(-rE)=\mathcal O_{\mathbb P(N_{\Delta/(X\times X)})}(r)$, whose higher direct images vanish for $r\ge0$.

Kawamata–Viehweg vanishing applied to

$$
L_{a,b}-2E=K_B+A_{a,b}
$$

therefore gives

$$
H^j(X\times X,\mathcal I_\Delta^2(aH\boxtimes bH))=0\qquad(j>0).
$$

Also

$$
L_{a,b}-3E=\frac34A_{a,b}+\frac14L_{a,b}
$$

is nef and big, because $L_{a,b}$ is the pullback of an ample divisor on $X\times X$. Applying the same vanishing theorem to $L_{a,b}-E$ gives

$$
H^j(X\times X,\mathcal I_\Delta(aH\boxtimes bH))=0\qquad(j>0).
$$

Now use $\mathcal I_\Delta/\mathcal I_\Delta^2\simeq\Omega_X^1$ in the exact sequence

$$
0\longrightarrow\mathcal I_\Delta^2(aH\boxtimes bH)
\longrightarrow\mathcal I_\Delta(aH\boxtimes bH)
\longrightarrow\Omega_X^1((a+b)H)
\longrightarrow0.
$$

It gives both the asserted higher-cohomology vanishing and surjectivity of the Gaussian restriction map. The diagonal ideal sequence similarly gives surjectivity of multiplication. When $a=b$, the Gaussian map factors through the antisymmetric summand and is the usual map from $\bigwedge^2H^0(X,aH)$, up to a nonzero scalar. $\square$

This is the dimension-three version of the diagonal blow-up method used by Ciliberto–Lopez–Miranda for Gaussian maps on K3 surfaces. The coefficient $4$ here is forced by the codimension-three discrepancy $K_B=2E$ and the square $\mathcal I_\Delta^2$; it is not imported from the surface case.

Two immediate special cases are useful:

* $D_4$ nef and big implies the proposition for $(a,b)=(1,k-1)$ and every $k\ge2$.
* $D_2$ nef and big implies it for $(a,b)=(2,k-2)$ and every $k\ge4$.

## Mixed intersection

The normal bundle of the diagonal is $T_X$. Identify

$$
E=\mathbb P_{\mathrm{lines}}(T_X)=\mathbb P_{\mathrm{quot}}(\Omega_X^1),
\qquad p:E\longrightarrow X,
\qquad \zeta=c_1(\mathcal O_E(1))=-E|_E.
$$

With this convention, the projective bundle formula gives

$$
p_*\zeta^2=1,\qquad p_*\zeta^3=0,
\qquad p_*\zeta^4=-c_2(X),\qquad p_*\zeta^5=-c_3(X).
$$

Thus, writing $i:\Delta\hookrightarrow X\times X$,

$$
f_*E^3=[\Delta],\quad f_*E^4=0,
\quad f_*E^5=-i_*c_2(X),\quad f_*E^6=i_*c_3(X).
$$

Expansion gives the following formulas:

$$
\begin{aligned}
D_t^3H_2^3&=d(d-t^3),\\
D_t^4H_2^2&=4d(d-2t^3),\\
D_t^5H_2&=10d^2-40t^3d+t^5c,\\
D_t^6&=20d^2-160t^3d+12t^5c+t^6e.
\end{aligned}
$$

In particular, $D_4$ nef forces $d\ge128$ from $D_4^4H_2^2\ge0$. Hence

$$
D_4^3H_2^3=d(d-64)>0.
$$

For every positive integer $m$, all terms in $(D_4+mH_2)^6$ are nonnegative and its $D_4^3H_2^3$ term is positive. Therefore $D_4+mH_2$ is nef and big. Since

$$
A_{1,k-1}=D_4+(k-2)H_2,
$$

the proposition proves the vanishing for all $k\ge3$ under nefness of $D_4$ alone.

## Degree bound for the lowest twist

Nefness of $D_4$ also implies nefness on $E$ of

$$
\xi=\frac14D_4|_E=\zeta+\frac12p^*H.
$$

Let $\eta=p^*H$. The projective bundle formula gives

$$
\int_E\xi^3\eta^2=\frac32d,
\qquad
\int_E\xi^4\eta=\frac32d-c,
\qquad
\int_E\xi^5=\frac54d-\frac52c-e.
$$

Miyaoka's nonnegativity gives $c\ge0$, while the middle intersection gives $c\le3d/2$. Khovanskii–Teissier for the nef divisors $\xi,\eta$ gives

$$
\left(\frac32d-c\right)^2
\ge
\frac32d\left(\frac54d-\frac52c-e\right).
$$

Equivalently,

$$
e\ge-\frac14d-\frac12c-\frac{2c^2}{3d}.
\tag{1}
$$

Substitute this into the formula for $D_4^6$:

$$
\begin{aligned}
D_4^6
&\ge20d^2-11264d+10240c-\frac{8192c^2}{3d}\\
&\ge20d^2-11264d.
\end{aligned}
\tag{2}
$$

The last step uses $0\le c/d\le3/2$, so the omitted expression is $c(10240-8192c/(3d))\ge0$. In particular, $d\ge564$ implies $D_4^6>0$. A nef divisor with positive top self-intersection is big, proving the stated vanishing at $k=2$.

If instead $H^1(X,\Omega_X^1(2H))\ne0$ and $D_4$ is nef, then $D_4$ cannot be big, and (2) implies $d\le563$. Inequality (1), again using $0\le c/d\le3/2$, gives

$$
e\ge-\frac52d.
$$

When $h^{1,1}(X)=1$, the identity $e=2(1-h^{2,1}(X))$ therefore yields

$$
h^{2,1}(X)\le1+\frac54d\le704.
$$

The final integer bound uses $d\le563$. This conclusion bounds the failure branch under diagonal nefness; it does not bound all threefolds satisfying diagonal nefness merely from the displayed inequalities.

## Optional sharper bound

Assume now that $H$ is very ample. Kanazawa's Theorem 5.3 gives $e\ge-6c$. Combining it with (1), and writing $x=c/d\in[0,3/2]$, gives

$$
\frac{D_4^6}{d}
\ge20d+\max\left\{
-10240-12288x,
-11264+10240x-\frac{8192}{3}x^2
\right\}.
$$

The first expression inside the maximum decreases with $x$, while the second increases on $[0,3/2]$. Their unique intersection in that interval is

$$
x_0=\frac{33-\sqrt{1065}}8.
$$

Consequently $D_4$ is big as soon as

$$
d>512+\frac{384}{5}(33-\sqrt{1065})
=540.082861\ldots.
$$

Thus $d\ge541$ suffices. Failure of the $k=2$ vanishing under $D_4$ nef forces $d\le540$, and for $h^{1,1}=1$ the preceding bound gives $h^{2,1}\le676$.

A separate observation for the weaker divisor $D_2$ is

$$
D_2^6=20d^2-1280d+384c+64e
\ge20d(d-64).
$$

Hence, for very ample $H$, $D_2$ nef and $d\ge65$ imply vanishing of all higher cohomology of $\Omega_X^1(kH)$ for $k\ge4$.

## Geometric obstruction

For $d\ge564$, a nonzero $H^1(X,\Omega_X^1(2H))$ forces $D_4$ to be non-nef; the threshold is $541$ with the optional input. A nonzero $H^1(X,\Omega_X^1(kH))$ for any $k\ge3$ forces non-nefness of $D_4$ without a degree hypothesis. In either case there is an integral curve $\Gamma\subset B$ with

$$
(H_1+H_2-4E)\Gamma<0.
$$

This has two concrete forms.

* If $\Gamma$ is not contained in $E$, let $C$ be its normalization and $u,v:C\to X$ the two projection maps. The coincidence ideal $(u,v)^{-1}\mathcal I_\Delta\cdot\mathcal O_C$ is invertible, say $\mathcal O_C(-Z)$. The inequality reads

    $$
    \deg u^*H+\deg v^*H<4\deg Z.
    $$

* If $\Gamma\subset E$, its normalization determines a map $u:C\to X$ and a quotient line bundle $u^*\Omega_X^1\twoheadrightarrow Q$. Then

    $$
    2\deg u^*H+4\deg Q<0.
    $$

Thus a surviving obstruction at large degree gives either a curve correspondence with excessive coincidence along the diagonal or an explicitly negative cotangent quotient relative to $H/2$.

Primitivity and Picard rank one do not establish the required nefness. Indeed, any smooth rational curve $R$ has a quotient $\Omega_X^1|_R\twoheadrightarrow\Omega_R^1=\mathcal O_{\mathbb P^1}(-2)$, so $D_4$ nef would force $H\cdot R\ge4$. If $X$ contains an $H$-line, the strict transform of $R\times\{x\}$ for $x\in R$ also has negative intersection with $D_4$. No assertion of a universal diagonal Seshadri bound is being made.

## Source

* Ciliberto–Lopez–Miranda, [On the corank of Gaussian maps for general embedded K3 surfaces](https://arxiv.org/abs/alg-geom/9411008), §2: antecedent of the diagonal blow-up and Kawamata–Viehweg method. The threefold proposition above is proved directly.
* Kanazawa, [Chern bounds and tangent geometry of polarized Calabi–Yau threefolds](https://arxiv.org/html/2609.17513v2), Proposition 5.1 and Theorems 5.2–5.3: source locations for the standard $c\ge0$ input, the projective-bundle/Khovanskii–Teissier method, and the optional new inequality $e\ge-6c$ respectively. The blow-up intersection and degree calculations above are independent derivations.

The most immediate next geometric question is whether a failure of diagonal nefness in the primitive Picard-rank-one case can itself be converted into bounded degree or into a controlled family of curve correspondences. This note proves the vanishing branch and identifies the exact curve obstruction; it does not settle that remaining question.
