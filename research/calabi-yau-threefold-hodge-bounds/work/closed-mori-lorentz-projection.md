# Closed Mori projection of the Lorentz face

Date: 2026-10-16. Status: new deductions from the accepted Lorentz-face theorem, pending separate independent review. No abundance theorem for an arbitrary nef divisor is assumed.

## Setting and result

Retain the canonical endpoint of [The radical nef face is a Lorentz cone](lorentz-radical-nef-face.md). Write

$$
V=N^1(Y)_{\mathbf R},\qquad
R=\operatorname{rad}q_D,\qquad
W=\mathbf RD\oplus R,
$$

and let $Q$ be the rational form of signature $(1,r)$, where $r=\dim R$, normalized by $Q(D,D)=1$. The accepted statements are

$$
AB=Q(A,B)D^2\quad(A,B\in W),\qquad
\mathcal C:=\operatorname{Nef}(Y)\cap W
=\{A:Q(A,A)\ge0,\ Q(D,A)\ge0\}.
\tag{1}
$$

Choose an ample Cartier divisor $H$ and put $c=D^2H>0$. Define linear maps

$$
\pi:N_1(Y)_{\mathbf R}\longrightarrow W,
\qquad Q(\pi(\gamma),A)=A\gamma\quad(A\in W),
\tag{2}
$$

$$
s:W\longrightarrow N_1(Y)_{\mathbf R},
\qquad s(A)=\frac{AH}{c}.
\tag{3}
$$

Then

$$
\boxed{\pi\circ s=\operatorname{id}_W,\qquad
\pi(\overline{\operatorname{NE}}(Y))
=\pi(\overline{\operatorname{Mov}}_1(Y))=\mathcal C.}
\tag{4}
$$

In particular these linear images are closed; this is a conclusion, not an assumption about linear images of closed cones.

The entire closed null face satisfies

$$
\boxed{G_D:=\overline{\operatorname{NE}}(Y)\cap D^\perp
=\overline{\operatorname{NE}}(Y)\cap W^\perp.}
\tag{5}
$$

Consequently

$$
\dim\operatorname{span}G_D
\le\rho(Y)-r-1=\operatorname{rank}q_D-1.
\tag{6}
$$

This extends the earlier actual-curve annihilation to limiting classes. The new ingredient is the full nef neighbourhood of $D$ in $W$; the earlier cohomological restriction to actual curves alone did not imply (5).

## Positive section and closed image

The future Lorentz cone is self-dual for $Q$:

$$
\{u\in W:Q(u,A)\ge0\text{ for every }A\in\mathcal C\}
=\mathcal C.
\tag{7}
$$

For $\gamma\in\overline{\operatorname{NE}}(Y)$ and $A\in\mathcal C$, nefness gives $A\gamma\ge0$. Thus (2) and (7) give $\pi(\gamma)\in\mathcal C$.

For $A,B\in W$, equation (1) gives

$$
B\,s(A)=\frac{BAH}{c}=Q(A,B),
$$

so $\pi(s(A))=A$. If $A\in\mathcal C$, then $AH$ belongs to the closed movable curve cone. Indeed, approximate $A$ and $H$ by ample rational classes; sufficiently divisible representatives have complete intersections moving through general points, and their numerical products converge to $AH$. This argument also works on the normal projective endpoint, by choosing the complete intersections in sufficiently divisible very ample linear systems. Therefore

$$
s(\mathcal C)\subseteq\overline{\operatorname{Mov}}_1(Y)
\subseteq\overline{\operatorname{NE}}(Y).
$$

This proves (4).

For (5), a class $\gamma$ in the Mori cone has $D\gamma=Q(D,\pi\gamma)$. The only future Lorentz vector orthogonal to the timelike vector $D$ is zero. Hence $D\gamma=0$ if and only if $\pi\gamma=0$, equivalently $W\gamma=0$. Taking dimensions proves (6). Alternatively, nefness of $D\pm\epsilon M$ for small $\epsilon$ proves $M\gamma=0$ directly for every $M\in R$.

No equality in (6) is asserted. A face of a nonpolyhedral cone need not have a dual face whose span is the whole annihilator.

## A boundary null face has exactly one projected direction

Let $L\in\partial\mathcal C\setminus\{0\}$. The Lorentz equality case says

$$
\mathcal C\cap L^{\perp_Q}=\mathbf R_{\ge0}L.
$$

It follows from (2)–(4) that

$$
\boxed{
\pi\bigl(\overline{\operatorname{NE}}(Y)\cap L^\perp\bigr)
=\mathbf R_{\ge0}L.}
\tag{8}
$$

The same equality holds with the closed movable cone in place of the Mori cone. The explicit lift is $s(L)$: it is nonzero, $Ls(L)=0$, and

$$
Ds(L)=Q(D,L)>0.
\tag{9}
$$

Thus the closed $L$-null face always strictly exceeds the common null face $G_D$.

For two distinct future isotropic rays $L_1,L_2$, their sum is timelike. Therefore

$$
\boxed{
\overline{\operatorname{NE}}(Y)\cap L_1^\perp\cap L_2^\perp=G_D.}
\tag{10}
$$

This describes intersections of all boundary null faces without asserting that any of their additional directions are represented by actual null curves.

## An actual curve can single out only a rational boundary ray

Suppose an integral curve $C$ satisfies $LC=0$ for a boundary class $L$. Either $DC=0$, in which case $WC=0$, or $DC>0$. In the latter case (8) gives

$$
\pi([C])=aL\qquad(a>0).
\tag{11}
$$

Both the form $Q$ and the numerical curve functional are rational, so $\pi([C])$ is rational. Consequently the ray of $L$ is rational. Moreover (10) shows that this curve is null against no second boundary ray.

Hence every irrational boundary ray has exactly the same actual null curves as $D$. The accepted [elliptic null-curve theorem](elliptic-null-curve-separation.md) makes these curves pairwise disjoint smooth elliptic curves, with no covering family and only finitely many in each bounded ample degree. Thus all the additional closed null directions supplied by (9) at an irrational ray are necessarily limits of positive-degree curves.

For a rational boundary ray, actual curves outside the common null locus may occur; the argument neither creates nor excludes them. Only finitely many rational boundary rays can be singled out by curves of bounded $H$-degree: bounded-degree cycles occupy a finite-type Chow parameter space, which has finitely many connected components and hence only finitely many numerical classes. The set of boundary rays singled out by actual curves is therefore countable, and an infinite collection needs unbounded curve degree.

## The remaining geometric obstruction

Every nonzero rational boundary class is noneffective and has numerical dimension one, by [Rational boundary rays](rational-boundary-rays-of-lorentz-face.md). Its pullback to the strict smooth Calabi–Yau source has nef dimension three, by [Nef divisor of numerical dimension one](nef-dimension-one.md). In particular, no actual $L$-null family covers $Y$.

The nonzero movable-limit class $s(L)$ in (8) cannot be a finite positive combination of numerical classes of actual covering families. If such a representation existed, nefness of $L$ and $Ls(L)=0$ would force every summand to have zero $L$-degree, contradicting nef dimension three. Adding a class of $G_D$ to such a putative positive representation does not repair it: $L$ is also zero on $G_D$, so the same argument applies to every covering-family summand.

The exact projection (4) and annihilation (5) are stronger closed-cone information than the earlier actual-curve statement. They still do not establish a finite representation by covering families. In particular, neither rationality of $s(L)$ nor closedness of the projected cone provides the missing geometric realization. An absolute radical bound remains open.
