# Controlling the full canonical support over the conductor image

Date: 2026-10-28. Starting state: `f74f431`. Status: new deductions, pending separate mathematical review. The canonical modification is confined to the visible canonical support of the actual finite normal image. Its curve-centred exceptional divisor inventory is bounded in the residual source-prime-preserving case. Point-centred divisors are retained through a bounded weighted volume cost; their number is not bounded here.

## Actual model

Retain the actual full-base construction of [conductor-finite-model-production.md](conductor-finite-model-production.md#a-canonical-modification-retains-the-projection-polarization). Thus $X$ is the smooth strict Calabi–Yau source, the entire base scheme is retained, and the normal Stein image $Z$ carries an ample generated Cartier divisor $A_Z$ and the effective integral canonical Weil divisor $K_Z^\Omega$ of the original source volume form.

Its canonical modification and inherited polarization are

$$
h:Y\longrightarrow Z,\qquad P=h^*A_Z.
$$

The existing theorem supplies

$$
K=K_Y^\Omega\ge0,\quad K\text{ is }h\text{-ample},\quad
q=P^3>0,\quad d=KP^2\le3\Delta,
\tag{1}
$$

where $Y$ is canonical, $P$ is generated nef-big Cartier, and $\Delta$ depends only on the bounded polarized whole-base family. It also proves

$$
K+6P\text{ nef},\qquad N:=K+7P\text{ ample}.
\tag{2}
$$

The canonical divisor $K$ is integral Weil and $\mathbf Q$-Cartier. Its individual prime components need not be Cartier. In particular, products involving two copies of $K$ below can be rational numbers.

Separate its actual support according to its image under $h$:

$$
K=V+F_1+F_0,
\tag{3}
$$

where $V$ consists of components mapping to divisors, $F_1$ those mapping to curves, and $F_0$ those mapping to points. Every coefficient is retained. One has $P^2V=d$ and $P^2F_1=P^2F_0=0$.

## Every new extraction lies over the visible support

**Proposition.** The open set

$$
Z^\circ=Z\setminus\operatorname{Supp}K_Z^\Omega
$$

is Gorenstein canonical, and $h$ is an isomorphism over it.

**Proof.** On this open set the specified canonical Weil divisor is the zero divisor, so it is Cartier. Take a common smooth resolution of the rational map to the original smooth source $X$. The pullback of the source volume form has nonnegative order at every prime: its order is zero at a source divisor and is the nonnegative discrepancy of a valuation over smooth $X$ otherwise. Since the target canonical divisor on $Z^\circ$ is zero, these are precisely the discrepancies over that open set. Thus it is canonical. A canonical variety is Cohen–Macaulay, and its Cartier canonical divisor makes it Gorenstein. The canonical modification of a canonical open set is the identity, by uniqueness of the canonical modification. $\square$

The bounded visible cycle therefore contains every centre of a new extraction. This does not bound the number of point centres inside that cycle.

## The curve-centred charge is bounded

**Theorem.** With all coefficients as in (3),

$$
\boxed{0\le KPF_1\le6d+\frac{d^2}{q}.}
\tag{4}
$$

Moreover, write $F_1=\sum_i a_iE_i$ and $C_i=h(E_i)$. Then

$$
\boxed{
\sum_i a_i\deg_{A_Z}C_i
\le KPF_1
\le6d+\frac{d^2}{q}.
}
\tag{5}
$$

Repeated centre curves are counted with each actual exceptional prime; they are not merged or discarded. The charge $KPF_1$ is itself an integer, so the upper bound in (5) may be replaced by its floor.

**Proof.** Put $e=K^2P$. The Hodge-index inequality for the nef-big $P$ gives

$$
e\le\frac{(KP^2)^2}{P^3}=\frac{d^2}{q}.
$$

Nefness of $K+6P$ and $P$, paired with the effective Weil cycle $V$, gives $KPV\ge-6d$. Point-centred components have $KPE_i=0$, since $P|_{E_i}$ is trivial. Relative ampleness of $K$ makes $KPE_i>0$ for a curve-centred component. Consequently

$$
0\le KPF_1=e-KPV\le\frac{d^2}{q}+6d.
$$

It remains to retain the integral size of these positive contributions. A canonical threefold is Gorenstein at every codimension-two generic point: its transverse canonical surface singularities are Du Val; see [Gao–Yau–Zhou, Theorem 3.2, citing Reid's codimension-two theorem](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11244-Shing-Tung_Yau_563.pdf#page=8). Thus its non-Gorenstein locus is a finite set. Choose a general member of the free $|P|$ system avoiding that set and the finitely many exceptional images of non-generic fibres of the maps $E_i\to C_i$.

On its intersection with each $E_i$, the divisor $K$ is Cartier. The intersection is a cycle of fibres over a general hyperplane section of $C_i$ by $A_Z$. On each such fibre cycle, relative ampleness makes the $K$-degree a positive integer. Therefore

$$
KPE_i=\ell_i\deg_{A_Z}C_i\ge\deg_{A_Z}C_i\ge1,
\qquad\ell_i\in\mathbf Z_{>0},
$$

where $\ell_i$ is the degree of $K$ on the integral generic fibre over $\mathbf C(C_i)$. This includes any geometric fibre components and constant-field degree; neither normality of $E_i$ nor geometric irreducibility of its fibres is needed. Multiplying by the retained positive integers $a_i$ and summing proves (5) and the integrality assertion. $\square$

Here the codimension-two statement concerns the canonical **produced model** $Y$. It is not asserted for the earlier finite normal image $Z$.

Suppose additionally that the actual source subsystem contracts no genuine prime divisor of $X$. Then every $h$-exceptional prime is exceptional over $X$: a genuine source prime with $h$-image of dimension at most one would be contracted by that source map. Smoothness of $X$ makes its volume-form coefficient a positive integer. Thus (5) counts the **entire** curve-centred exceptional divisor inventory of $h$, rather than just its positive-coefficient part. In particular,

$$
\boxed{
\#\{E:h(E)\text{ is a curve}}
\le6d+\frac{d^2}{q}
\le18\Delta+9\Delta^2.
}
\tag{6}
$$

This additional source-prime condition is precisely the residual case after [the actual divisor-contraction boundedness theorem](birational-divisor-production.md). If source primes are contracted, their coefficient-zero exceptional divisors have not been counted by (3)–(6).

## The point-centred contribution remains in a full support bound

There is a bounded degree for the entire canonical support with respect to the ample integral Weil $\mathbf Q$-Cartier class $N=K+7P$:

$$
\boxed{
0\le N^2K
\le91d+\frac{21d^2}{q}+\frac{d^3}{q^2}.
}
\tag{7}
$$

**Proof.** Nefness of $K+6P$ and $P$, paired now with $K\ge0$, gives $e=K^2P\ge-6d$. Put $f=K^3$. The nef Khovanskii–Teissier inequality from the produced model gives

$$
N^3\le\frac{(7q+d)^3}{q^2}.
$$

Expanding and cancelling the common terms yields

$$
f+21e\le\frac{21d^2}{q}+\frac{d^3}{q^2}.
$$

Hence

$$
N^2K=f+14e+49d
\le\frac{21d^2}{q}+\frac{d^3}{q^2}-7e+49d
\le\frac{21d^2}{q}+\frac{d^3}{q^2}+91d.
$$

The lower bound follows from ampleness of $N$ and effectiveness of $K$. $\square$

For $F_0=\sum_j a_jE_j$, the exact retained point cost is

$$
\boxed{
0\le\sum_j a_j(K|_{E_j})^2
=N^2F_0
\le91d+\frac{21d^2}{q}+\frac{d^3}{q^2}.
}
\tag{8}
$$

Indeed $P|_{E_j}$ is trivial and $K|_{E_j}$ is ample. These positive squared degrees are rational; no uniform positive lower bound for them is supplied. Therefore (8) is not a bound on the number of point-centred prime divisors or on their individual coefficients. This is where the point inventory remains different from the integral curve charge in (5).

## The remaining support problem

The canonical modification is now confined to the bounded-degree visible support, and its full curve-centred exceptional inventory is bounded in the source-prime-preserving remainder. The full canonical support has the ample degree bound (7), with the point-centred weighted cost explicitly retained in (8).

The point-centred divisor count, their small rational squared degrees, the Cartier index and target middle intersection cohomology remain unbounded by this argument. No fixed volume correction is turned into a global adjoint-minimum descent, and no proper field or unrestricted Hodge bound is claimed.
