# Fixed ruled multiple and the anticanonical obstruction

Date: 2026-10-23. Status: new deduction in the coefficient-one branch of [ruled-rounding-normality-obstruction.md](ruled-rounding-normality-obstruction.md), pending separate mathematical review. In the range $n\le2u+2$, all positive multiples of the fixed prime have an exact cohomology polynomial, and its dualizing sheaf has no negative-power section. The complete restriction filtration explains why repeating the section-count inequality cannot bound $u$ in this range. The range $n>2u+2$ and an absolute volume bound remain open.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $E\simeq\mathbb F_n$ be a smooth prime divisor and $F\ne E$ an effective prime divisor. Assume

$$
P=F+\frac12E\text{ is nef and big},\qquad
P|_E\equiv uf,\quad u\ge0,
$$

$$
h^0(X,F+E)=1,\qquad h^0(X,rF)=1\quad(r\ge1).
\tag{1}
$$

Here $f$ is a ruling fibre, and $s$ is the section with $s^2=-n$. Write $a=F^3$. The preceding note proves

$$
H^i(X,F)=0\ (i>0),\qquad
\chi(\mathcal O_F)=1,\qquad c_2(X)F=12-2a,\qquad a\le-1.
\tag{2}
$$

Add the numerical hypothesis

$$
\boxed{n\le2u+2.}
\tag{3}
$$

Then for every integer $r\ge1$,

$$
\boxed{
h^2(X,rF)=h^3(X,rF)=0,\qquad
h^1(X,rF)=1-r-\frac a6(r^3-r).
}
\tag{4}
$$

Moreover $F$ is a projective integral Gorenstein surface, whether or not it is normal, and

$$
\boxed{H^0(F,\omega_F^{-k})=0\qquad(k\ge1).}
\tag{5}
$$

Thus no effective anticanonical multiple is allowed on this surviving prime. If $F$ is smooth, it is rational and $-K_F$ is not pseudoeffective. These assertions concern $F$ on the stated smooth threefold model; they are not transported through arbitrary flops without tracking its surface geometry.

## Even filtration

Adjunction and restriction of $P$ give

$$
E|_E=K_E=-2s-(n+2)f,
\qquad
F|_E\sim s+\left(u+\frac{n+2}{2}\right)f.
\tag{6}
$$

The fibre coefficient in (6) is integral. In particular $2u$ is an integer. For $m\ge1$, start from the integral nef-big divisor $2mP=2mF+mE$. Kawamata–Viehweg vanishing kills its higher cohomology. The quotient of $\mathcal O_X(2mP)$ by $\mathcal O_X(2mF)$ has a filtration with $m$ terms

$$
\mathcal O_E\left(2ks+\bigl(2mu+k(n+2)\bigr)f\right),
\qquad k=0,\ldots,m-1.
\tag{7}
$$

For the ruling $p:E\to\mathbf P^1$, a line bundle $\mathcal O_E(bs+cf)$ with $b\ge0$ has pushforward $\bigoplus_{i=0}^b\mathcal O_{\mathbf P^1}(c-in)$ and zero first higher direct image. The least summand degree in (7) is

$$
2mu+k(2-n)\ge2u(m-k)\ge0,
\tag{8}
$$

by (3). Every term therefore has vanishing higher cohomology, and the same holds for their successive extensions. The long exact sequence gives $H^2(X,2mF)=0$.

The section count of the $k$-th term is

$$
(2k+1)(2mu+2k+1).
$$

Its sum over (7) is exactly

$$
\boxed{\left(2u+\frac43\right)m^3-\frac m3.}
\tag{9}
$$

This calculation uses the actual full filtration and does not assume a split formal neighborhood of $E$.

## Odd filtration

For $m\ge0$, the rounded integral divisor

$$
A_m=\left\lceil(2m+1)P\right\rceil
=(2m+1)F+(m+1)E
$$

is acyclic in positive degree. Indeed, $A_m-(K_X+\tfrac12E)=(2m+1)P$ is nef and big, and $(X,\tfrac12E)$ is klt. Its restriction to $E$ has ruling degree $-1$:

$$
A_m|_E\sim-s+\left((2m+1)u-\frac{n+2}{2}\right)f.
\tag{10}
$$

Both direct images of (10) under $p$ vanish. Thus $A_m-E=(2m+1)F+mE$ has the same cohomology as $A_m$.

For $m\ge1$, the quotient by $\mathcal O_X((2m+1)F)$ now has filtration terms

$$
\mathcal O_E\left((2k+1)s+
\bigl((2m+1)u+(k+\tfrac12)(n+2)\bigr)f\right),
\qquad k=0,\ldots,m-1.
\tag{11}
$$

The least pushforward degree is at least $2u(m-k)\ge0$, just as in (8). These terms and their successive extensions have no higher cohomology. Hence $H^2(X,(2m+1)F)=0$. The sum of their section counts is

$$
\boxed{\left(u+\frac23\right)m(m+1)(2m+1).}
\tag{12}
$$

The case $m=0$ is already (2). Thus the even and odd filtrations prove the $H^2$ assertion of (4) for every positive integer.

## The cohomology polynomial

Since $F$ is nonzero effective, $H^3(X,rF)=H^0(X,-rF)^*=0$. Threefold Riemann–Roch and (2) give

$$
\chi(X,rF)=\frac{ar^3}{6}+\frac{(12-2a)r}{12}
=r+\frac a6(r^3-r).
\tag{13}
$$

Combining (13), the proved $H^2$ and $H^3$ vanishings, and $h^0(X,rF)=1$ proves the remaining formula in (4).

This makes the limitation of all repeated section counts explicit. For $a=-1$,

$$
h^1(X,rF)=\frac{(r-1)(r-2)(r+3)}6\ge0,
$$

and decreasing $a$ increases this value. Therefore nonnegativity for every $r$ gives exactly the existing condition $a\le-1$; it gives no further condition on $u$. The $u$ terms in (9) and (12) cancel the corresponding terms in Riemann–Roch for the rounded nef divisors. This is a proved cancellation in the stated range, not a construction of unbounded Calabi–Yau threefolds.

## Anticanonical consequence

For $r\ge2$, adjunction on the effective Cartier divisor $F\subset X$ gives

$$
0\longrightarrow\mathcal O_X((r-1)F)
\longrightarrow\mathcal O_X(rF)
\longrightarrow\omega_F^r\longrightarrow0.
\tag{14}
$$

Equation (4) and $H^3(X,(r-1)F)=0$ make $H^2(F,\omega_F^r)=0$. Serre duality for the projective Gorenstein surface $F$ identifies its dual with $H^0(F,\omega_F^{1-r})$. Varying $r\ge2$ proves (5), without a normality or rational-singularity hypothesis.

If $F$ is smooth, the case $r=2$ of (14), together with $h^0(X,F)=h^0(X,2F)=1$ and $H^1(X,F)=0$, gives $h^0(F,2K_F)=0$. Also $q(F)=0$ by (2). Castelnuovo's rationality criterion therefore makes $F$ rational; see [Zariski, *On Castelnuovo's criterion of rationality*, Illinois Journal of Mathematics 2 (1958), pp. 303–315](https://doi.org/10.1215/ijm/1255454536).

For this smooth rational surface, suppose $-K_F$ were pseudoeffective. Its rational surface Zariski decomposition is $-K_F=Q+N$, with $Q$ nef, $N\ge0$, and $QN=0$; rationality and orthogonality are the surface case of [Boucksom, *Divisorial Zariski decompositions on compact complex manifolds*, §4](https://sebastien.boucksom.perso.math.cnrs.fr/publis/divisorial.pdf). For a sufficiently divisible integer $b>0$, $bQ$ and $bN$ are integral. Since $K_FQ=-Q^2$, surface Riemann–Roch gives

$$
\chi(F,bQ)=1+\frac{b^2+b}{2}Q^2\ge1.
$$

Moreover $H^2(F,bQ)=H^0(F,K_F-bQ)^*=0$, because the canonical divisor of a rational surface is not pseudoeffective. Thus $bQ$ is effective, and adding $bN$ makes $-bK_F$ effective, contrary to (5). Hence $-K_F$ is not pseudoeffective.

The obstruction still permits smooth rational surfaces with no anticanonical multiple, and says nothing equivalent for a singular normalization without additional comparison. If $n>2u+2$, some line-bundle summands in (7) or (11) can have nonzero $H^1$; the argument does not discard their extension maps or assert (4) in that range. No upper bound for $u$ or for the minimum movable volume follows here.
