# Endpoint theta residual birationality

Date: 2026-10-23. Status: new curve-theoretic restriction under the established endpoint hypotheses; pending separate mathematical review. The argument applies to every gonality pencil and does not assume that these pencils vary in a positive-dimensional family.

## Result

Let $C$ be the smooth endpoint curve, with its very ample theta characteristic $A$:

$$
2A=K_C,\qquad \deg A=3b+6,\qquad g(C)=3b+7,
\qquad h^0(A)=b+2,\qquad b\ge242.
$$

The [theta-pencil theorem](endpoint-theta-pencil-rank-eight-family.md) gives

$$
c=\operatorname{Cliff}(C)\le b+3,
\qquad k=\operatorname{gon}(C)\le c+3\le b+6.
$$

Choose any gonality pencil $E$, and define

$$
T=H^0(C,A-E),\quad r=\dim T,\quad
F=\operatorname{Fix}|A-E|,\quad f=\deg F,\quad M=A-E-F.
$$

Then the complete basepoint-free series $|M|$ is birational onto its image, and

$$
\boxed{\deg F\le3.}
\tag{1}
$$

More precisely, its pencil-trick defect

$$
\varepsilon=2r+k-2(b+2)
$$

is a nonnegative integer with $\varepsilon\equiv k\pmod2$, and

$$
\boxed{f+\varepsilon\le3,\qquad f+\varepsilon\le b+3-c,
\qquad k+f+\varepsilon\le b+6.}
\tag{2}
$$

If $k=c+2$, the last right-hand side improves to $b+5$.

Consequently the positive-image common vertex curve in [the rank-six selection theorem](endpoint-theta-rank-six-common-vertex.md) has degree at most three. This does not establish $F=0$, produce another gonality pencil avoiding a specified point of $F$, or exclude a contracted common vertex curve on the smooth source.

## Numerical preparation

The halfcanonical pencil trick gives $r\ge b+2-\lfloor k/2\rfloor$. Thus $\varepsilon\ge0$ and

$$
n=r-1=b+1-\frac k2+\frac\varepsilon2,
\qquad d=\deg M=3b+6-k-f.
\tag{3}
$$

In particular $n\ge\lceil b/2\rceil-2\ge119$. Since $E+F$ is effective, $n\le h^0(A)-1=b+1$.

The line bundle $M$ contributes to the Clifford index: it has at least two sections, and

$$
K_C-M=A+E+F
$$

has at least $h^0(A)$ sections. Therefore

$$
c\le\operatorname{Cliff}(M)=d-2n=b+4-f-\varepsilon.
$$

Combining this with $k\le c+3$ initially yields

$$
k+f+\varepsilon\le b+7,
\qquad d\ge2b-1+\varepsilon.
\tag{4}
$$

We use the classical Castelnuovo bound in the following form. For an integral nondegenerate curve of degree $e$ in $\mathbf P^n$, put

$$
q=\left\lfloor\frac{e-1}{n-1}\right\rfloor.
$$

Its arithmetic genus is at most

$$
\pi(e,n)=q(e-1)-\frac{q(q+1)}2(n-1).
\tag{5}
$$

This also bounds the genus of its normalization. See [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.1, formula (6) and Theorem 2.5](https://arxiv.org/pdf/math/0604517#page=4).

## The moving residual cannot be composed

Suppose the morphism defined by $|M|$ has degree $\delta\ge2$ onto its image. Factor it through the smooth normalization $B$ of that image:

$$
\pi:C\longrightarrow B,\qquad
M=\pi^*M_0,\qquad
\deg\pi=\delta,\qquad \deg M_0=e=d/\delta.
$$

Write $\gamma=g(B)$. The image is nondegenerate in $\mathbf P^n$, so $e\ge n$. On the other hand, (3) gives

$$
d-5n=-2b+1+\frac{3k}{2}-f-\frac{5\varepsilon}{2}
\le-\frac b2+10<0.
$$

Hence $2\le\delta\le4$. A gonality pencil on $B$ pulls back to $C$, giving

$$
k\le\delta\operatorname{gon}(B)
\le\delta\left\lfloor\frac{\gamma+3}{2}\right\rfloor.
\tag{6}
$$

For $\delta=3$ or $4$, formula (3) gives $e-1<2(n-1)$. Thus (5) has $q=1$ and $\gamma\le e-n$. Inserting this in (6) gives

$$
\left(3-\frac\delta2\right)k
\le(3-\delta)b+6+2\delta-f-\frac{\delta\varepsilon}{2}.
\tag{7}
$$

For $\delta=4$, this says $k\le14-b-f-2\varepsilon<0$, impossible. The two remaining degrees require separate arguments.

### The double-cover case

For $\delta=2$, formula (3) gives $e-1<3(n-1)$, so the quotient in (5) is one or two. If it is two, then

$$
\gamma\le 4+\frac k2-f-\frac{3\varepsilon}{2},
\qquad k\ge b-4+f+2\varepsilon.
$$

Equation (6) also gives $k\le\gamma+3$, and hence $k\le14-2f-3\varepsilon$, contradicting $b\ge242$. Thus the quotient is one and

$$
\gamma\le\frac b2+2-\frac{f+\varepsilon}{2}.
\tag{8}
$$

Every gonality pencil on $C$ factors through this double cover. Indeed, if a degree-$k$ map to $\mathbf P^1$ did not factor, its product with $\pi$ would be birational onto its image in $B\times\mathbf P^1$: the extension of function fields of degree two has no intermediate field. Adjunction on that product bounds the genus of the image's normalization by

$$
2\gamma+k-1\le2b+9-f-\varepsilon<3b+7=g(C),
$$

a contradiction. This is the usual Castelnuovo–Severi argument, here obtained from the arithmetic genus of a curve of the indicated two projection degrees.

In particular $E=\pi^*E_0$, and hence

$$
A=\pi^*L_0+F,\qquad L_0=E_0+M_0,
\qquad \deg L_0=\frac{3b+6-f}{2}.
$$

The injection $\pi^*L_0\hookrightarrow A$ induces $L_0\hookrightarrow\pi_*A$. Saturate it to a line subbundle $L\subset\pi_*A$. Riemann–Roch and $\chi(A)=0$ give

$$
\deg(\pi_*A)=2\gamma-2.
$$

Its quotient line bundle has degree at most

$$
2\gamma-2-\deg L_0
\le-\frac b2-1-\frac f2-\varepsilon<0.
$$

Thus every section of $A$ comes from $H^0(B,L)$. On a general length-two fibre of $\pi$, restriction of all these sections has image of dimension at most one. This contradicts very ampleness of $A$. Therefore $\delta=2$ is impossible.

### The triple-cover case

For $\delta=3$, equations (5)–(7) give

$$
\gamma\le1+\frac k6-\frac f3-\frac\varepsilon2,
\qquad 3k+2f+3\varepsilon\le24.
\tag{9}
$$

Hence $k\le8$ and $\gamma\le2$. As above, the prime degree of the cover implies that a gonality map either factors through $\pi$ or has birational product with it. The latter case would give

$$
g(C)\le3\gamma+2(k-1)\le20,
$$

which is impossible. Thus $E=\pi^*E_0$ and $k=3\operatorname{gon}(B)$ by minimality of $k$. If $\gamma=0$, then $k=3$; if $\gamma=1$ or $2$, then $k=6$. Using the parity of $\varepsilon$ in (9) gives

| $\gamma$ | $k$ | Necessary condition |
| --- | --- | --- |
| $0$ | $3$ | $f\le3$ |
| $1$ | $6$ | $f\le3$ |
| $2$ | $6$ | $f=\varepsilon=0$ |

Again write $A=\pi^*L_0+F$, where now $\deg L_0=b+2-f/3$, and saturate $L_0\hookrightarrow\pi_*A$ to a line subbundle $L$. Adjunction gives a nonzero map $\pi^*L\to A$, so

$$
b+2-f/3\le\deg L\le b+2.
\tag{10}
$$

For $\gamma=0$, the integer $f$ is zero or three. If $f=0$, then $h^0(L_0)=b+3>h^0(A)$, impossible. If $f=3$, then $h^0(L_0)=b+2=h^0(A)$, so every section comes from $L_0$ and fails to separate a length-two subscheme of a fibre.

For $\gamma=1$, (10) leaves $\deg L=b+1$ or $b+2$. In the latter case $h^0(L)=b+2$, and all sections again factor through $\pi$. In the former case the zero divisor $D$ of $\pi^*L\to A$ has degree three, while $h^0(L)=b+1$. Only one section modulo $H^0(L)$ is available. Since the pullback sections vanish on $D$, the restriction of $H^0(A)$ to $D$ has dimension at most one, contrary to separation of any length-two subscheme of $D$.

For $\gamma=2$, (10) gives $\deg L=b+2$. Put $\mathcal V=\pi_*A$. Finite duality and $A^2=K_C$ give a perfect symmetric pairing

$$
\mathcal V\otimes\mathcal V\longrightarrow K_B,
\qquad \mathcal V\cong\mathcal V^*\otimes K_B.
\tag{11}
$$

Concretely this is multiplication into $\pi_*K_C$ followed by the canonical trace to $K_B$. It is perfect also at ramification points. Because $\deg L^2>\deg K_B$, the line $L$ is isotropic. Its orthogonal quotient

$$
Q=L^\perp/L
$$

is a line bundle with $Q^2=K_B$. The outer quotient $\mathcal V/L^\perp\cong L^*\otimes K_B$ has negative degree. Thus all global sections of $\mathcal V$ lie in $L^\perp$ and map to $H^0(Q)$, a space of dimension at most one because $\deg Q=1$ on the genus-two curve.

If $H^0(Q)=0$, all sections come from $L$, which already contradicts very ampleness. Otherwise its unique section vanishes at a point $p\in B$. Evaluating the sections of $\mathcal V$ at $p$ then gives a subspace of the one-dimensional $L_p$. Finite-flat base change identifies this with restriction of sections of $A$ to the scheme-theoretic fibre $\pi^{-1}(p)$, of length three. Its restriction rank is at most one, contradicting separation of a length-two subscheme. This includes ramified fibres.

All possible composite degrees have been excluded. Therefore $|M|$ is birational.

## The moving residual does not compute the Clifford index

First exclude the exceptional curves in the degree theorem used below. A very ample line bundle $A$ of degree $g(C)-1$ with $h^0(A)\ge3$ cannot occur on a hyperelliptic or bielliptic curve. For a degree-two quotient $\rho:C\to B$ with $g(B)=\gamma\le1$, the rank-two bundle $\rho_*A$ has degree $2\gamma-2$.

If $\gamma=0$, its splitting on $\mathbf P^1$ has total degree $-2$. The condition $h^0(A)\ge3$ forces all sections into its sole positive summand. If $\gamma=1$ and the bundle were semistable, every saturated line arising from a nonzero section would have degree zero, as would its quotient, giving at most two sections. Thus it has a positive-degree saturated line subbundle, whose negative-degree quotient has no sections. In either case all sections restrict to a space of dimension at most one on a general length-two fibre, contradicting very ampleness.

[Coppens–Martens, *Secant spaces and Clifford's theorem*, Corollary 3.2.5, p. 205](https://www.numdam.org/item/CM_1991__78_2_193_0.pdf#page=14), states that a series of degree at most $g-1$ computing $c$ has degree at most $3(c+2)/2$ when $g>2c+5$, outside those two exceptional cases. Here

$$
g=3b+7>2c+5,
\qquad d\ge2b-1>\frac32(b+5)\ge\frac32(c+2).
$$

Thus $M$ cannot compute $c$. Integrality improves the inequality in (4) by one:

$$
c+1\le\operatorname{Cliff}(M)=b+4-f-\varepsilon.
$$

This proves the Clifford-index bounds in (2), including the stated improvement when $k=c+2$.

## The absolute fixed-divisor bound

Apply (5) to the birational image defined by $|M|$. Its normalization has genus $3b+7$, so $3b+7\le\pi(d,n)$. The quotient $q$ is at most four, because

$$
d-1-5(n-1)
=-2b+5+\frac{3k}{2}-f-\frac{5\varepsilon}{2}
\le-\frac b2+14<0.
$$

It is at least two: if $q=1$, then $\pi(d,n)=d-n\le n-1\le b$, too small. The three remaining values give

| $q$ | Castelnuovo bound $\pi(d,n)$ | Consequence |
| --- | --- | --- |
| $2$ | $3b+10-k/2-2f-3\varepsilon/2$ | $k+4f+3\varepsilon\le6$ |
| $3$ | $3b+15-3f-3\varepsilon$ | $f+\varepsilon\le2$ |
| $4$ | $2b+20+k-4f-5\varepsilon$ | $k\ge b-13+4f+5\varepsilon$ |

The first two rows give $f\le1$ and $f\le2$, respectively. In the last row, combine its lower bound for $k$ with (2):

$$
b-13+4f+5\varepsilon
\le k\le b+6-f-\varepsilon,
\qquad 5f+6\varepsilon\le19.
$$

Thus $f+\varepsilon\le3$ in every case, proving (1) and the first bound in (2). The largest possibility $f=3$ requires $q=4$, $\varepsilon=0$, and

$$
b-1\le k\le b+3,\qquad k\text{ even}.
\tag{12}
$$

## Consequence and remaining selection issue

The earlier exact-base calculation gives $\Xi=(s,t)_0$ for every rank-seven or rank-eight theta determinant. For general $t$ with fixed nonzero $s$, it gives $\Xi=F$. Hence this note also bounds that generic finite support base by three points counted with multiplicity.

For rank six, the existing common-vertex result gives $\deg\Gamma\le\deg F$, so a positive-image common vertex curve has degree at most three. Varying a gonality pencil can only change fixed divisors of this bounded length, but the argument does not show that their supports move or have empty common intersection.

For clarity, a residual basepoint has the exact Riemann–Roch characterization

$$
p\in F
\quad\Longleftrightarrow\quad
h^0(A+E+p)=h^0(A+E)+1.
$$

This condition does not by itself produce a degree-$k$ pencil different from $E$. Neither basepoint-freeness of some residual series nor removal of a fixed null curve has been proved here.

## Higher-Castelnuovo continuation

The [residual Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md) improves the bound to $f+\varepsilon\le2$ for every gonality pencil. The former boundary $f+\varepsilon=3$ would place the birational residual image above the first Eisenbud–Harris genus threshold, on a rational normal scroll whose ruling has degree at most eight; this contradicts the boundary's gonality lower bound. Thus $f=3$ and $\varepsilon=3$ no longer occur.

The [extra-section reduction](endpoint-theta-extra-section-plane-reduction.md) then leaves only $(f,\varepsilon,h^0(E+F))=(2,0,3)$ outside the two-section case. When $h^0(E+F)=2$, the independent [Artinian multiplication theorem](endpoint-theta-artinian-multiplication-obstruction.md) also gives $k+f\le b+4$. Neither statement bounds $b$ or proves the needed dependence of the two normal lift classes.

The subsequent [extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md) proves $h^0(E+F)=2$ for every pencil. The [final gonality-band reduction](endpoint-theta-final-gonality-band.md) then closes the entire theta family outside $F=\varepsilon=0$ and even $k\in\{b+2,b+3,b+4\}$. It uses the ruled-surface consequence of higher Castelnuovo theory to bound all excluded gonalities, then applies the existing rank-eight charge inequality and full-family rank-six closure.
