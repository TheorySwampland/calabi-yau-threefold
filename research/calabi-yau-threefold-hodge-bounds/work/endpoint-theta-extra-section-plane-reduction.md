# Endpoint theta extra-section plane reduction

Date: 2026-10-25. Status: new reductions of the extra-pencil-section obstruction, pending separate mathematical review. The condition $h^0(E+F)=2$ is automatic when the residual fixed divisor has degree at most one. Combined with the companion Castelnuovo refinement, the only remaining extra-section case is a basepoint-free plane net with $f=2$ and $h^0(E+F)=3$. Its plane map is birational or a double cover of a smooth plane curve. No bound on the multiplication cokernel and no unconditional selection of a suitable gonality pencil is obtained.

Subsequent update: the [extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md), together with the companion almost-minimal residual bound, removes that final plane net and proves $h^0(E+F)=2$ for every gonality pencil. The conditional plane-map and switching arguments below remain valid.

## Result

Use the accepted endpoint curve and residual-series notation:

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242,
$$

$$
k=\operatorname{gon}(C),\qquad
E\text{ a gonality pencil},\qquad
F=\operatorname{Fix}|A-E|,\qquad f=\deg F,
$$

$$
P=E+F,\qquad M=A-P,\qquad
n=h^0(M),\qquad \varepsilon=2n+k-2(b+2).
\tag{1}
$$

The line bundle $A$ is very ample, and $M$ is basepoint-free and birational. The [residual-series theorem](endpoint-theta-residual-birationality.md) gives

$$
0\le f\le3,\qquad f+\varepsilon\le3,
\qquad \varepsilon\equiv k\pmod2.
\tag{2}
$$

For $f=3$ it further gives

$$
\varepsilon=0,\qquad b-1\le k\le b+3,
\qquad k\text{ even}.
\tag{3}
$$

The new [Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md) improves (2) to $f+\varepsilon\le2$, removing $f=3$ from the actual endpoint. The degree-three calculations below are retained as valid auxiliary statements under the older bounds (2)–(3); they are not remaining endpoint alternatives.

**Theorem.** Every gonality pencil satisfies

$$
\boxed{f\le1\ \Longrightarrow\ h^0(P)=2.}
\tag{4}
$$

Under (2), if $h^0(P)>2$, then $h^0(P)=3$ and $f\in\{2,3\}$. With the Castelnuovo refinement, only $f=2$ remains; it has $\varepsilon=0$ and even $k$. Let $B=\operatorname{Fix}|P|$, set $P_0=P-B$, and put $j=f-\deg B$. The complete net $|P_0|$ has the following possibilities and status:

| $f$ | $\deg B$ | $\deg P_0$ | Degree onto the plane image | Endpoint status |
| --- | --- | --- | --- | --- |
| $2$ | $0$ | $k+2$ | $1$, or $2$ onto a smooth plane curve | Remains open |
| $3$ | $0$ | $k+3$ | $1$ | Excluded by the Castelnuovo refinement |
| $3$ | $1$ | $k+2$ | $1$ | Excluded by the Castelnuovo refinement |

In every birational case, the plane image has a point of multiplicity $j$, and every point of that image has multiplicity at most $j$. The distinguished point is the centre of the projection inducing the original gonality pencil.

In the double-cover case, $k$ is even, $\varepsilon=0$, and the smooth plane image has degree $(k+2)/2$. Riemann–Hurwitz requires

$$
\boxed{k(k-2)\le12b+32.}
\tag{5}
$$

These are necessary conditions on the remaining cases. No realization of any case by the endpoint curve or threefold is asserted.

## The two section-count exclusions

The detailed proofs and source calculation are in [the Noether and quadrisecant note](endpoint-theta-extra-section-quadrisecant.md). They supply the following two inputs.

First, $C$ admits no moving net of degree $k+1$. Such a net would embed $C$ as a smooth plane curve of degree $m=k+1$: failure to separate any length-two divisor would give a pencil of degree at most $k-1$. The exact Noether gonality sequence of a smooth plane curve, applied to $A$, then gives

$$
\frac{m(m-3)}6-1\le\frac{m^2-9}{8},
\qquad m^2-12m+3\le0.
\tag{6}
$$

This excludes $m\ge12$, whereas the endpoint genus requires $m\ge40$. The cited note records the precise primary theorem and the derivation of (6).

Second, the possibility $f=3$, $h^0(P)=4$ is impossible. Gonality forbids any effective divisor $D$ of length four with $h^0(P-D)\ge2$. Applying this to the tautological rank-four bundle $\mathcal E=P^{[4]}$ on $C^{(4)}$ forces

$$
\int_{C^{(4)}}\bigl(c_2(\mathcal E)^2-c_1(\mathcal E)c_3(\mathcal E)\bigr)=0.
$$

For $d_P=\deg P=k+3$, the integral equals

$$
Q(d_P,g)=
\frac{(d_P-2)(d_P-3)^2(d_P-4)}{12}
-\frac g2(d_P^2-7d_P+13-g).
\tag{7}
$$

Equations (3) give $d_P\ge244$ and $g\le3d_P+1$, on which

$$
Q(d_P,g)\ge
\frac{d_P\,[d_P^2(d_P-30)+227d_P-258]}{12}>0.
$$

The source note proves the vanishing using a nowhere-zero section on $C^{(4)}\times\operatorname{Gr}(2,4)$, so no expected-codimension hypothesis is imposed on a secant locus. It also gives the tautological filtration and complete diagonal intersection calculation behind (7).

To deduce the section-count assertions, put $q=h^0(P)$. Subtracting $q-2$ general points leaves a pencil, so gonality gives $q\le f+2$. Equality with $f>0$ would, after subtracting $f-1$ general points, give a net of degree $k+1$, which has just been excluded. Thus $q\le f+1$ when $f>0$. This proves (4), restricts the extra-section cases to $(f,q)=(2,3),(3,3),(3,4)$, and (7) removes the last case.

Since $B\subseteq F$, the moving net $P_0$ has degree $k+f-\deg B$. A moving net has degree at least $k+1$, and equality is excluded by (6). Therefore

$$
0\le\deg B\le f-2,
\qquad j=f-\deg B\in\{2,3\}.
\tag{8}
$$

## Degree of the plane map

Let $\varphi:C\to D\subset\mathbf P^2$ be the map of $P_0$, let $\delta$ be its generic degree, and let $m=\deg D$. Then

$$
\delta m=k+j.
$$

Projection from a smooth point of the integral plane curve $D$, followed by $\varphi$, gives a pencil of degree $\delta(m-1)$. Minimality of $k$ yields

$$
k\le\delta(m-1)=k+j-\delta,
\qquad\boxed{\delta\le j.}
\tag{9}
$$

If $\delta=j\ge2$, the image is smooth. Otherwise projection from a singular point of multiplicity at least two would give a pencil of degree at most

$$
\delta(m-2)=k-j<k.
$$

For $f=2$, equation (8) has $B=0$ and $j=2$, so (9) leaves precisely the two possibilities in the first row. If $\delta=2$, the image is smooth of degree $m=(k+2)/2$ and genus $\gamma=k(k-2)/8$. Riemann–Hurwitz gives

$$
3b+7=g(C)\ge2\gamma-1,
$$

which is (5). The parity of $k$ and $f+\varepsilon\le3$ force $\varepsilon=0$.

Suppose $f=3$. If $j=3$, degree two is impossible because $k+3$ is odd by (3). Degree three would have smooth plane image of genus $\gamma=k(k-3)/18$. Riemann–Hurwitz and $k\ge b-1$ would imply

$$
3b+7\ge3\gamma-2
\ge\frac{(b-1)(b-4)}6-2,
$$

or $b^2-23b-50\le0$, contrary to $b\ge242$. If $j=2$, degree two would likewise imply

$$
3b+7\ge\frac{k(k-2)}4-1
\ge\frac{(b-1)(b-3)}4-1,
$$

or $b^2-16b-29\le0$, again impossible. Hence both $f=3$ plane maps are birational.

Finally the original two sections of $E$, multiplied by the section of $F$ and then divided by $B$, form a two-dimensional subspace of $H^0(P_0)$. They correspond to all lines through one point $q\in\mathbf P^2$. Their complete base divisor on $C$ is $F-B$, of degree $j$. When $\varphi$ is birational, the length of the pullback of the point ideal is the sum of the multiplicities of the branches of $D$ at $q$, hence equals $\operatorname{mult}_qD$. Therefore that multiplicity is $j$. Projection from any other point of larger multiplicity would give a pencil of degree smaller than $k$, proving the final assertion in the theorem.

## What switching inside the net can achieve

Let $D'$ be an effective divisor of degree $f$ such that

$$
E'=P-D'
$$

has at least two sections. It is then a complete basepoint-free gonality pencil, since its degree is $k$. Its residual series is

$$
A-E'=M+D'.
\tag{10}
$$

When $f=2$, the net $P$ is basepoint-free. The line bundle $K_C-M=A+P$ is very ample: tensoring a very ample line bundle with a globally generated one preserves very ampleness. Therefore every length-two divisor imposes two independent conditions on $H^0(A+P)$. Riemann–Roch gives

$$
h^0(M+D')-h^0(M)
=2-\bigl(h^0(A+P)-h^0(A+P-D')\bigr)=0.
$$

Since $M$ is basepoint-free, equation (10) has fixed divisor exactly $D'$. Thus

$$
F'=D',\qquad E'+F'=P,\qquad h^0(E'+F')=3.
\tag{11}
$$

Switching gonality pencils within this net cannot remove the extra section.

The same obstruction holds when $f=3$ and $\deg B=1$. A degree-$k$ pencil $E'=P-D'$ must have no fixed point, so $D'$ contains $B$. Write $D'=B+D_2$. Since $B\subseteq F$, one has $h^0(M+B)=h^0(M)$, while

$$
K_C-(M+B)=A+P_0
$$

is very ample. The preceding length-two argument applied to $D_2$ gives $h^0(M+B+D_2)=h^0(M)$. Hence (11) holds again.

Under the older bounds, the only within-net switching opportunity not excluded by the preceding argument is $f=3$ with $P$ basepoint-free. This case is absent from the current endpoint, but has the following precise conditional criterion. Write

$$
\Delta=h^0(M+D')-h^0(M)\ge0.
$$

The new pencil-trick defect is $\varepsilon'=2\Delta$, since the original $\varepsilon$ is zero. Applying the accepted bound $f'+\varepsilon'\le3$ to $E'$ gives $\Delta\in\{0,1\}$. If $\Delta=0$, (11) still holds. If $\Delta=1$, then $f'\le1$, and (4) proves

$$
\boxed{h^0(E'+F')=2.}
\tag{12}
$$

Thus a switch succeeds precisely when $D'$ fails to impose three independent conditions on $A+P=K_C-M$. Because $A+P$ is very ample, its restriction rank on $D'$ is then exactly two. The original net must simultaneously have a two-dimensional subspace vanishing on $D'$. Equivalently, in this birational plane-model case, one needs a triple-point pullback divisor that imposes only two conditions in the $A+P$ embedding. Existence of such a divisor is not proved here.

## Consequence for the multiplication criterion

The [boundary multiplication theorem](endpoint-theta-boundary-multiplication-defect.md#conditional-hodge-closure) closes the endpoint if some gonality pencil has $h^0(E+F)=2$ and the associated multiplication cokernel has dimension at most one. The section-count hypothesis is now automatic for $f\le1$.

After the Castelnuovo refinement, the sole extra-section obstruction is $f=2$, $\varepsilon=0$, $h^0(P)=3$, with $P$ basepoint-free and its plane map as in the first row of the table. Equation (11) shows that switching gonality pencils within this fixed net preserves the extra section. The multiplication cokernel is not bounded here, the two actual normal classes are not proved dependent, and these reductions do not establish the uniform Hodge bound.
