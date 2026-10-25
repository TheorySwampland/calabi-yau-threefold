# Endpoint theta residual Castelnuovo refinement

Date: 2026-10-25. Status: a new unconditional refinement of the residual-series bound within the established theta endpoint, pending separate mathematical review. The first higher-Castelnuovo theorem excludes the entire previous boundary $f+\varepsilon=3$. No rank-eight assumption, multiplication-cokernel estimate, or embedding of the threefold in a quadric is used.

## Result

Let $C$ be the smooth endpoint curve with its very ample theta characteristic $A$, so that

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{1}
$$

Choose any gonality pencil $E$ of degree $k$. Set

$$
T=H^0(C,A-E),\qquad n=\dim T,\qquad
F=\operatorname{Fix}|A-E|,\qquad f=\deg F,
\qquad M=A-E-F,
\tag{2}
$$

and put $\varepsilon=2n+k-2(b+2)$. Then

$$
\boxed{f+\varepsilon\le2.}
\tag{3}
$$

In particular $f\le2$ and $\varepsilon\le2$ for every gonality pencil. If $f=2$, then $\varepsilon=0$ and $k$ is even; if $f=1$, then $\varepsilon\le1$.

The [residual-birationality theorem](endpoint-theta-residual-birationality.md) already proves that $|M|$ is basepoint-free and birational, and gives $f+\varepsilon\le3$. We use that result without repeating its proof. The new input is the first Eisenbud–Harris refinement of the genus bound.

## A curve on a minimal-degree surface has a short ruling

Let $B\subset\mathbf P^r$, $r\ge6$, be an integral nondegenerate curve of degree $D>r-1$, contained in an integral surface of degree $r-1$. Its normalization has gonality at most

$$
\left\lfloor\frac{2D}{r-1}\right\rfloor.
\tag{4}
$$

Here the minimal-degree surface is a rational normal scroll, possibly a cone. The classification is recalled in [Eisenbud–Green–Hulek–Popescu, *Small schemes and varieties of minimal degree*, Theorem 0.1](https://eisenbud.github.io/papers/pdfs/2006-002.pdf#page=2). The linear, quadric and Veronese surface alternatives have ambient dimensions at most five and therefore do not occur here.

Write the scroll as $S(a_0,a_1)$ with $0\le a_0\le a_1$ and $a_0+a_1=r-1$. Its ruled resolution has a section $C_0$ and a fibre $G$ satisfying

$$
C_0^2=a_0-a_1,\qquad C_0G=1,\qquad G^2=0,
\qquad H=C_0+a_1G.
\tag{5}
$$

The hyperplane pullback is $H$. The strict transform of $B$ has class $uC_0+vG$. It is neither a fibre nor $C_0$, since either image would have degree at most $r-1$. Thus $u\ge1$, and its intersection with the distinct effective curve $C_0$ is nonnegative. Consequently

$$
v\ge u(a_1-a_0),\qquad
D=H(uC_0+vG)=ua_0+v
\ge ua_1\ge\frac{u(r-1)}2.
\tag{6}
$$

The ruling restricts to a map from the normalization of $B$ to $\mathbf P^1$ of degree $u$. This proves (4). The estimate remains valid when the scroll is a cone: the contracted section is still distinct from the strict transform, and the ruling is defined on its normalization.

## The last numerical boundary

Suppose $f+\varepsilon=3$. In the Castelnuovo table of the accepted residual-birationality proof, the quotient-two and quotient-three rows give $f+\varepsilon\le2$. Hence only its quotient-four row can occur. That row, together with the accepted upper gonality estimate, gives

$$
b-13+4f+5\varepsilon\le k\le b+6-f-\varepsilon.
\tag{7}
$$

Write $e=\varepsilon$, $f=3-e$, and $k=b+j$. Then (7) becomes

$$
e-1\le j\le3.
\tag{8}
$$

Set $z=j-e$. The integer $z$ lies in $\{-1,0,1,2,3\}$. The birational residual image $C_M$ has degree and ambient dimension

$$
D=\deg M=2b+3-z,\qquad
r=n-1=\frac b2+1-\frac z2.
\tag{9}
$$

The parity relation $\varepsilon\equiv k\pmod2$ makes $r$ integral. In the stated range $r\ge121$, and

$$
D=4(r-1)+z+3\ge2r+1.
\tag{10}
$$

Since $C$ is the normalization of $C_M$, its arithmetic genus satisfies $p_a(C_M)\ge3b+7$. No smoothness or linear normality of $C_M$ is asserted.

## The first higher-Castelnuovo threshold

For an integral nondegenerate curve of degree $D$ in $\mathbf P^r$, put

$$
q_1=\left\lfloor\frac{D-1}{r}\right\rfloor,
\qquad t_1=D-1-q_1r,
\qquad
\pi_1(D,r)=\binom{q_1}{2}r+q_1(t_1+1)
+\max\left\{0,\left\lfloor\frac{3-r+t_1}{2}\right\rfloor\right\}.
\tag{11}
$$

The Eisenbud–Harris theorem says that arithmetic genus strictly greater than $\pi_1(D,r)$, with $r\ge4$ and $D\ge2r+1$, forces containment in a surface of degree $r-1$. See [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, Theorem 2.7(a), §2.2](https://arxiv.org/pdf/math/0604517#page=5); formula (11) is his §2.3, formula (9), with $\alpha=1$.

Substitution of (9) into (11) gives the complete finite table:

| $z$ | $q_1$ | $t_1$ | $\pi_1(D,r)$ | $3b+7-\pi_1(D,r)$ |
| --- | --- | --- | --- | --- |
| $-1$ | $3$ | $r-3$ | $3b+3$ | $4$ |
| $0$ | $3$ | $r-2$ | $3b+3$ | $4$ |
| $1$ | $3$ | $r-1$ | $3b+4$ | $3$ |
| $2$ | $4$ | $0$ | $3b+4$ | $3$ |
| $3$ | $4$ | $1$ | $3b+5$ | $2$ |

Thus $p_a(C_M)>\pi_1(D,r)$ in every case. The theorem places $C_M$ on a minimal-degree surface. Equations (4), (9) and (10) now give

$$
k\le\left\lfloor\frac{2D}{r-1}\right\rfloor
=\left\lfloor8+\frac{2(z+3)}{r-1}\right\rfloor
\le8,
\tag{12}
$$

because $2(z+3)\le12<r-1$. But (8) gives $k=b+j\ge b-1\ge241$. This contradiction proves (3).

## Consequence for the multiplication route

The refinement removes the entire residual fixed-degree-three case and the defect-three case before any choice of rank-eight projection. In particular, every general rank-eight theta member has its exact finite base of length at most two, by the accepted common-zero formula. The conclusion also applies when the theta family has lower rank.

The [extra-section analysis](endpoint-theta-extra-section-plane-reduction.md) proves $h^0(E+F)=2$ when $f\le1$ and excludes the largest extra-section value when $f=2$. Together with (3), the only remaining extra-section case is

$$
\boxed{f=2,\qquad\varepsilon=0,\qquad h^0(E+F)=3.}
\tag{13}
$$

Consequently the exact formula in the [fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md) improves the opposite halfspinor section bound from eleven to nine; it equals eight when $f\le1$.

The independent [Artinian multiplication bound](endpoint-theta-artinian-multiplication-obstruction.md) gives $k+f\le b+4$ when $h^0(E+F)=2$. Neither refinement proves that the multiplication cokernel has dimension at most one or that the two actual normal classes are dependent. Thus the general rank-eight Hodge or volume bound remains open.

The subsequent [almost-minimal residual theorem](endpoint-theta-almost-minimal-residual-bound.md) proves $f+\varepsilon=2\Rightarrow k\le6$. Its [plane-net consequence](endpoint-theta-extra-net-double-cover-exclusion.md) excludes the former alternative (13), so $h^0(E+F)=2$ now holds for every gonality pencil. Accordingly the Artinian gonality bound is unconditional within the endpoint, and the opposite halfspinor has exactly eight sections on the stated constant-base open set.

The [low-sectional-genus ruling theorem](endpoint-theta-low-sectional-genus-ruling.md) similarly proves $f+\varepsilon=1\Rightarrow k\le6$. The [final gonality-band reduction](endpoint-theta-final-gonality-band.md) combines these results with the zero-defect range and the established charge inequality: every endpoint branch closes through its full theta family except $F=\varepsilon=0$ and even $k\in\{b+2,b+3,b+4\}$.

