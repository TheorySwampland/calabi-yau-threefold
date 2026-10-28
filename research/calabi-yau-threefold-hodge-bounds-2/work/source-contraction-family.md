# An actual source contraction family and its extraction jump

Date: 2026-10-28. Status: new global family construction, with proofs below, pending separate mathematical review. It contracts a genuine prime of the original smooth Calabi–Yau source and gives a precise degree reduction. Its intrinsic extraction becomes big at the contracting member. Thus source contraction and smaller degree, even in an actual family of global sections, do not alone produce the favorable lower field.

This is a general construction on every projective strict Calabi–Yau threefold after choosing a very ample line bundle. It is not a new collection of individual examples or an unbounded Hodge-number construction. It does not realize the required contraction in the actual minimum linear system: its deliberate common factor violates that system's established atomicity.

## Statement

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $A$ be very ample, and put $v=A^3$. There are global sections

$$
s,a,b\in H^0(X,A),\qquad c,d,u,w\in H^0(X,2A)
$$

and a Zariski-open neighbourhood $T$ of $0$ in $\mathbf A^1$, such that the rational maps

$$
\phi_t:X\dashrightarrow\mathbf P^3,
\qquad
\phi_t=[sa+tu:sb+tw:c:d]
\tag{1}
$$

have the following properties.

* For every $t\in T\setminus\{0\}$, $\phi_t$ is a finite morphism of degree $8v$. Its extraction support on $\mathbf P^3$ is empty, so $\kappa_{\rm exc}(X/K_t)=0$, where $K_t=\phi_t^*\mathbf C(\mathbf P^3)$.
* The central map has degree $4v$ and contracts the smooth ample prime $D=(s=0)$ onto the line $\ell=(z_0=z_1=0)$. Nevertheless $D$ belongs to its intrinsic mixed-sheet divisor, so $\kappa_{\rm exc}(X/K_0)=3$.
* The actual graph family has a smooth projective total space. Its central fibre is a reduced simple normal crossing union

    $$
    \operatorname{Bl}_{B}X\ \cup\ \bigcup_{p\in B}\mathbf P^3_p,
    \qquad |B|=4v.
    \tag{2}
    $$

    The main component maps to $\mathbf P^3$ with degree $4v$, and each additional $\mathbf P^3_p$ maps isomorphically to the target. Thus the full central degree is $4v+4v=8v$.

The normal closure of $K_0\subset\mathbf C(X)$ is of general type, and its normalization over the original $X$ is noncanonical. These consequences use the established intrinsic extraction and canonical-normalization results; no claim about the singularities of the generic normal closures is needed.

In particular, a favorable extraction condition on the general rational map need not survive a degree-lowering specialization on the same smooth source. The two maps do not have a common lower field: their extension degrees already differ.

## Producing the contracting member

Choose $s,a,b$ generally. Then $D=(s=0)$ is smooth and irreducible, $C=(a=b=0)$ is a smooth curve, and their intersection is finite. Choose $c,d$ generally in $H^0(X,2A)$. The following conditions hold simultaneously on a nonempty open set of these choices:

* $B=(s=c=d=0)$ consists of $4v$ distinct transverse points;
* $B$ is disjoint from $C$;
* $c,d$ have no common zero on $C$;
* the two pencils $[a:b]$ and $[c:d]$ are generically independent on $D$.

The first three assertions follow from Bertini and the expected dimensions of the corresponding intersections of generated ample systems. For the last assertion, resolve the two pencils on the smooth surface $D$. Their respective base sets are disjoint: one is $D\cap C$, the other is $B$. On this resolution, the intersection of the two pencil classes is

$$
(A|_D)\cdot(2A|_D)=2v>0.
\tag{3}
$$

The exceptional corrections have zero cross-intersection because the base sets are disjoint. If the product map had curve image, both classes would be pulled back from that curve and their intersection would vanish. Hence

$$
([a:b],[c:d]):D\dashrightarrow\mathbf P^1\times\mathbf P^1
$$

is dominant and generically finite, of degree $2v$.

The base ideal of $[sa:sb:c:d]$ is exactly the ideal of $B$. Away from $(s=0)$, a base point would require $a=b=c=d=0$, excluded by the choices. At a point of $B$, at least one of $a,b$ is a unit, so the local ideal is $(s,c,d)$, the maximal ideal of that smooth point. Consequently the ordinary point blowup

$$
\pi:W=\operatorname{Bl}_{B}X\longrightarrow X
$$

resolves the map. Its generated line bundle is

$$
M=2\pi^*A-\sum_{p\in B}E_p,
\qquad
M^3=8v-|B|=4v>0.
\tag{4}
$$

The morphism $W\to\mathbf P^3$ is therefore dominant and generically finite, of degree $4v$. The strict transform of $D$ maps onto $\ell$ by $[c:d]$. This is an actual contraction of a divisor represented on $X$, rather than only of an exceptional divisor of $W\to X$.

## Why recovering the divisor does not repair extraction

The valuation argument is also developed in the companion [product-subsystem-contraction.md](product-subsystem-contraction.md). Blow up the target line:

$$
S=\operatorname{Bl}_{\ell}\mathbf P^3,
\qquad Q\simeq\mathbf P^1\times\mathbf P^1
$$

with $Q$ the exceptional divisor. The rational map of $D$ to $Q$ is precisely the dominant product map in (3). Thus the represented source valuation $\operatorname{ord}_D$ restricts to $\operatorname{ord}_Q$ on $K_0$, with ramification index one and residue degree $2v$.

There is another extension of the same target valuation. Blow up the curve $C=(a=b=0)$ on the source and denote its exceptional prime by $F_C$. At its generic point, $s$ is a unit. The leading ratio $[a:b]$ varies along the exceptional $\mathbf P^1$, while $[c:d]|_C$ is a finite map of degree

$$
(2A)\cdot C=2v.
\tag{5}
$$

Consequently $F_C$ also dominates $Q$, has ramification index one over $Q$, and has residue degree $2v$. It is exceptional over the original smooth $X$.

Here is the same comparison in target coordinates. On the chart $d\ne0$, put

$$
U=\frac{sa}{d},\qquad V=\frac{sb}{d},\qquad T_0=\frac cd.
$$

The line is $(U=V=0)$, and the target exceptional divisor has coordinates $(U/V,T_0)$. At $D$ the transverse order comes from $s$, while at $F_C$ it comes from the ideal $(a,b)$. In both cases $U,V$ have order one and the residues $(a/b,c/d)$ are algebraically independent. This identifies the restricted valuations, including their index one.

Thus $D$ is a represented source sheet sharing its target valuation with an exceptional source sheet. In the notation of [big-extraction-geometry.md](big-extraction-geometry.md#the-source-boundary-theorem),

$$
D\subseteq D_{\rm mix},
\qquad
\boxed{\kappa_{\rm exc}(X/K_0)=\kappa(X,D_{\rm mix})=3.}
\tag{6}
$$

The residue degrees in (3) and (5) add up to the whole degree $4v$. The issue is therefore not a possible unaccounted-for sheet. Recovering the contracted source prime produces an explicit mixed fibre over $Q$.

This differs from the previous [finite-projection obstruction](jet-map-family-production.md). The central map really contracts a source prime and is not source-saturated on $\mathbf P^3$. The new obstruction appears when that source prime is recovered: the same first-coordinate factorization creates the curve $C$, and its exceptional ruling supplies the competing exceptional sheet.

Since $D$ is ample, (6) is unchanged by any birational change of the target field's model. The comparison $\kappa_{\rm exc}\le\kappa(L)$ makes the normal closure $L$ general type. If $\operatorname{Norm}_L(X)$ were canonical, the nonextracting model construction in [cubic-residual-bound.md](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer) would force intrinsic extraction dimension zero, contradicting (6).

## A genuine one-parameter family

Choose $u,w\in H^0(X,2A)$ generally. At every $p\in B$, require

$$
a(p)w(p)-b(p)u(p)\ne0.
\tag{7}
$$

Each is the complement of a proper linear hyperplane in the parameter space of $(u,w)$, since at least one of $a(p),b(p)$ is nonzero and $2A$ is generated. Finitely many such conditions are compatible; no simultaneous arbitrary value interpolation is being assumed.

For a general pair $(u,w)$, the two sections $sa+u,sb+w$ have no common zero on the curve $(c=d=0)$. Therefore $\phi_1$ is a morphism. The set of parameter values where (1) has a base point is closed, by properness of $X$, and is not all of $\mathbf A^1$. Remove its finitely many nonzero values. On the resulting $T$, every $\phi_t$ with $t\ne0$ is given by four generating sections of the ample $2A$, hence is finite. Its degree is

$$
\deg\phi_t=(2A)^3=8v.
\tag{8}
$$

Because $X$ is already normal and finite over the target, it is the normalization of $\mathbf P^3$ in its own field inclusion. No prime of that normalization is exceptional over $X$. Thus its target extraction support is empty and

$$
\boxed{\kappa_{\rm exc}(X/K_t)=0\quad(t\ne0),
\qquad\kappa_{\rm exc}(X/K_0)=3.}
\tag{9}
$$

This is an actual specialization statement, not a proposed deformation of a branch equation. Every coefficient in (1) is an existing global section on the same smooth source.

## The flat graph and the missing degree

The total base ideal near $(p,0)\in X\times T$ is generated by

$$
sa+tu,\quad sb+tw,\quad c,\quad d.
$$

Condition (7) makes the coefficient matrix of $(s,t)$ invertible in the local ring. Since $(s,c,d)$ is a regular system of parameters at $p$, the total base ideal is exactly

$$
(s,t,c,d)=\mathfrak m_{(p,0)}.
\tag{10}
$$

Elsewhere there is no total base locus after the chosen shrinking. Blowing up these $4v$ disjoint smooth points of the fourfold $X\times T$ therefore resolves the actual graph. The blowup of the section ideal gives the graph via its Rees algebra; this is the standard [blowup construction and universal property](https://stacks.math.columbia.edu/tag/01OF).

Write

$$
\Pi:\mathcal W=\operatorname{Bl}_{B\times\{0\}}(X\times T)\longrightarrow X\times T.
$$

Its total space is smooth. Its fibres away from zero are $X$. The central fibre is the union (2): the strict transform $W=\operatorname{Bl}_B X$ and one exceptional $\mathbf P^3_p$ for each point. Each meets $W$ in its exceptional plane $E_p\simeq\mathbf P^2$; the other components are disjoint. In a blowup chart, the base parameter has the form $t=x\tau$, so this central divisor is reduced with simple normal crossings. The morphism to the smooth curve $T$ is flat because its local rings are torsion-free over the base discrete valuation ring. This is also the point-centre instance of the [deformation-to-the-normal-cone calculation](https://stacks.math.columbia.edu/tag/0FBG).

The four first-order parts in (10) give a basis of the cotangent space at $(p,0)$. Therefore their induced map

$$
\mathbf P^3_p\longrightarrow\mathbf P^3
$$

is a projective linear isomorphism. The central graph morphism has total target degree

$$
\boxed{4v+\sum_{p\in B}1=8v.}
\tag{11}
$$

The apparent drop to $4v$ occurs only when the main component representing the source field is selected. The remaining degree is carried by actual additional components of the flat graph limit.

The canonical class records the same category change. Since each blowup centre has codimension four and $K_{X\times T/T}=0$,

$$
K_{\mathcal W/T}=3\sum_{p\in B}\mathbf P^3_p.
\tag{12}
$$

The pullback of the original source volume form has this vertical divisor. The central fibre is reducible, and these vertical components are not a multiple of the whole fibre. Hence the integral-central-fibre argument in [cubic-map-family-production.md](cubic-map-family-production.md) does not apply. The example exhibits the permitted escape explicitly; it does not silently assume an irreducible Calabi–Yau smoothing of an extracting normalization.

## The actual incidence cost

For a fixed $X,A$, keep the first two target coordinates marked. Inside

$$
H^0(X,2A)\times H^0(X,2A),
$$

the pairs of the form $(sa,sb)$ with $s,a,b\in H^0(X,A)$ have generic dimension $3h^0(A)-1$. Indeed, for a general such pair the unique common prime factor is $(s=0)$, and its factorization is unique up to the single scaling $(s,a,b)\mapsto(\lambda s,\lambda^{-1}a,\lambda^{-1}b)$.

Consequently the closure of this explicitly parameterized locus has codimension

$$
\begin{aligned}
2h^0(2A)-3h^0(A)+1
&=\frac{13}{6}A^3+\frac1{12}c_2(X)\cdot A+1,
\end{aligned}
\tag{13}
$$

where Riemann–Roch and Kodaira vanishing give the equality. This is a codimension in the ordered section space with the first coordinate pair distinguished; it is not a codimension assertion for all possible contraction loci modulo target automorphisms.

The calculation illustrates why a dimension count for unrestricted sections does not by itself force this particular contraction. Here the locus is produced by its factorization parameterization, and its degree and extraction are then computed. Its codimension grows with the polarization; no bound in terms of source Hodge numbers alone is deduced.

## Relevance to the minimum system

The construction deliberately has two independent sections $sa,sb$ divisible by the same nonzero prime $D$. For an actual minimum selector $H$ in the nonfibred class, the established atomicity statement is

$$
h^0(X,H-D)\le1
\quad\text{for every nonzero effective prime }D.
\tag{14}
$$

Thus the central subsystem cannot occur in $|H|$. It occurs in the larger system $|2A|$, with source degree $4A^3$, and does not supply a bounded-degree map independent of the chosen volume. The full-system high-span curve image required by the minimum route has not been produced here.

The new result is nevertheless stronger than another conditional incidence criterion: it gives actual maps, an actual source-prime contraction, an exact degree drop, a flat graph degeneration, and an intrinsic explanation of the failure. A successful residual construction must control the **other** extensions of the recovered target valuation, not merely cause a source prime to contract. In the explicit family, those other extensions are forced by the curve $(a=b=0)$.

The uniform Hodge-number proposition remains unresolved. No new uniformly bounded source sector follows from this family.
