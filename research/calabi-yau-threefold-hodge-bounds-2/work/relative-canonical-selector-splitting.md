# Exact relative canonical splitting for a selector pencil

Date: 2026-10-28. Status: new scoped derivation, pending separate mathematical review. A single normal Du Val pencil member makes the entire pencil graph canonical, including over its bad special fibres. The relative pluricanonical direct images then have an exact splitting and multiplication filtration. These formulas supply a reference for a genuine canonical-volume deficit; they do not bound the selector volume absolutely.

## Result

Let $X$ be a smooth connected strict complex projective Calabi–Yau threefold, and let $H$ be an integral nef-big divisor. Put

$$
R=\bigoplus_{n\ge0}R_n,
\qquad R_n=H^0(X,nH),
\qquad V=H^3,
\qquad c=c_2(X)H,
\qquad r=\dim R_1.
$$

Choose independent sections $s,t\in R_1$ with no common prime divisor. Assume that their pencil contains at least one normal member $S_0$ with Du Val singularities. In the actual minimum-selector setting, section atomicity supplies the common-prime exclusion for every pencil. A general pencil meets the required member locus whenever the complete system has general normal Du Val member.

Let

$$
\pi:B=\operatorname{Bl}_{(s,t)}X\longrightarrow X,
\qquad f:B\longrightarrow\mathbf P^1
$$

be the scheme-theoretic pencil graph, let $q:W\to B$ be a smooth projective resolution, and put $g=fq$. Then $B$ is normal canonical Gorenstein and, for every integer $n\ge1$,

$$
\boxed{
E_n:=g_*\omega_{W/\mathbf P^1}^{\otimes n}
\simeq
\bigoplus_{j=0}^{n} A_j\otimes\mathcal O_{\mathbf P^1}(2n-j),
\qquad A=R/(s,t).
}
\tag{1}
$$

The vector-space splitting depends on graded lifts of $A$ into $R$. Its successive slope pieces are intrinsic. Their multiplicities are

$$
\boxed{
\dim A_0=1,\quad
\dim A_1=r-2,\quad
\dim A_2=V+1,\quad
\dim A_j=V(j-1)\quad(j\ge3).
}
\tag{2}
$$

In particular every slope of $E_n$ lies between $n$ and $2n$, and the slope-$2n$ piece has multiplicity one. Moreover

$$
\boxed{\operatorname{vol}(K_{W/\mathbf P^1})=4V,}
\tag{3}
$$

while the canonical volume of its smooth generic surface is $V$.

There is no special-fibre torsion correction between these direct images on $W$ and those computed from the graph's relative dualizing line bundle. This is not an assertion of fibrewise cohomology-and-base-change for every resolved special fibre.

## A single canonical member controls the whole graph

The absence of a common prime makes $C=(s=t=0)$ a codimension-two regular intersection. The graph is the hypersurface

$$
\{\lambda s+\mu t=0\}\subset X\times\mathbf P^1,
$$

so it is integral, lci and Gorenstein. If $F$ denotes the pullback of a point of $\mathbf P^1$ and $E$ its scheme-theoretic exceptional Cartier divisor, then

$$
E\sim\pi^*H-F,
\qquad
K_B\sim E,
\qquad
K_{B/\mathbf P^1}\sim\pi^*H+F.
\tag{4}
$$

To establish normality, work at the generic point of any reduced component of $C$. Since $S_0$ is normal, it is smooth at the generic point of this curve. Its equation is a regular parameter $x$ in the two-dimensional regular local ring transverse to the curve. Modulo $x$, the other pencil equation has the form $uy^m$ with $u$ a unit. The graph charts have the transverse equation $zx=uy^m$ and the complementary regular chart. They are normal in codimension one. Away from the exceptional divisor the graph is isomorphic to the smooth $X$, and loci over closed points of $C$ have codimension at least two. Thus $B$ is regular in codimension one. Its lci property gives $S_2$, proving normality.

By inversion of adjunction, $(X,S_0)$ is plt. The precise Cartier-divisor form is stated, for example, in [Höring–Secci, Theorem 2.7, printed p.1026](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DAE7545205334638AA4AE4F26CB60672/S1474748024000604a.pdf/fano-fourfolds-with-large-anticanonical-base-locus.pdf#page=6), citing Kollár–Mori, Theorem 5.50. For every exceptional divisorial valuation $v$ over smooth $X$, integrality therefore gives

$$
A_X(v)-1\ge v(S_0)\ge v(s,t).
\tag{5}
$$

Choose the canonical divisors compatibly with the volume form on $X$; the regular-ideal blowup formula in (4) is then $K_B=\pi^*K_X+E$ as a divisor identity. On a resolution of the graph, the coefficient of the pullback of $E$ at $v$ is $v(s,t)$, while the coefficient of the pulled-back volume form from $X$ is $A_X(v)-1$. Hence

$$
a(v;B)=A_X(v)-1-v(s,t)\ge0
\tag{6}
$$

for every divisor exceptional over $B$. Such a divisor is also exceptional over $X$, since the graph morphism to $X$ is birational and every prime on $X$ has its strict transform on the graph. This proves that $B$ is canonical.

Write $K_W=q^*K_B+G$ with $G\ge0$ exceptional. Normality gives $q_*\mathcal O_W(nG)=\mathcal O_B$ for every $n\ge0$: a rational function with poles only on an exceptional divisor has no pole at any prime of the normal target. Projection formula gives

$$
\boxed{q_*\omega_{W/\mathbf P^1}^{\otimes n}
=\omega_{B/\mathbf P^1}^{\otimes n}}
\qquad(n\ge1).
\tag{7}
$$

Consequently a bad special pencil member does not create an extra torsion quotient in the relative direct images under the present hypotheses. The one Du Val member has already controlled every graph discrepancy.

## The relative exact sequence

Twist the hypersurface sequence of $B\subset X\times\mathbf P^1$ by $\mathcal O(nH,n)$. Formula (4) gives

$$
0\longrightarrow\mathcal O((n-1)H,n-1)
\longrightarrow\mathcal O(nH,n)
\longrightarrow\omega_{B/\mathbf P^1}^{\otimes n}
\longrightarrow0.
$$

The first higher direct image of the left term vanishes: for $n\ge2$ this is nef-big Kawamata–Viehweg vanishing, and for $n=1$ it is $H^1(X,\mathcal O_X)=0$. Combining with (7), one obtains globally on the entire base

$$
\boxed{
0\longrightarrow R_{n-1}\otimes\mathcal O(n-1)
\xrightarrow{\lambda s+\mu t}
R_n\otimes\mathcal O(n)
\longrightarrow E_n\longrightarrow0.
}
\tag{8}
$$

The map is injective on every fibre because a nonzero pencil member is a nonzerodivisor on the integral $X$. Thus its cokernel is a vector bundle. Singular or nonreduced special surface members do not invalidate the exact sequence.

## The free graded module and its splitting

The elements $s,t$ form a regular sequence in $R$. Indeed $R$ is a domain. If $tf=sh$ is a homogeneous relation, their absence of common prime divisors on smooth $X$ forces $f$ to be divisible by $s$ at every codimension-one point. The quotient is a regular section of the appropriate power of $H$, by normality. Thus $t$ is a nonzerodivisor modulo $s$.

The subring $\mathbf C[s,t]$ is a polynomial ring: a homogeneous polynomial relation would make the nonconstant rational function $s/t$ algebraic over $\mathbf C$. Choose homogeneous vector-space lifts of a basis of $A=R/(s,t)$. Graded induction gives a surjection

$$
\mathbf C[s,t]\otimes_{\mathbf C} A\longrightarrow R.
$$

The regular-sequence Hilbert-series identity says that the two sides have equal dimension in every degree, so the map is an isomorphism of graded $\mathbf C[s,t]$-modules. This free module can have infinitely many homogeneous generators, with finitely many in each degree; no finite module-rank claim is made.

For each fixed lift of degree $j$, the corresponding block of (8) is the standard quotient

$$
\operatorname{Sym}^{n-j-1}\langle s,t\rangle\otimes\mathcal O(n-1)
\longrightarrow
\operatorname{Sym}^{n-j}\langle s,t\rangle\otimes\mathcal O(n),
$$

whose cokernel is $\mathcal O(2n-j)$. When $j=n$, the source block is zero. Summing the blocks proves (1).

## Multiplicity and volume

Nef-big vanishing and Riemann–Roch give

$$
\dim R_n=\frac V6n^3+\frac c{12}n\quad(n\ge1),
\qquad \dim R_0=1,
\qquad r=\frac V6+\frac c{12}.
\tag{9}
$$

Taking the second finite difference of this Hilbert function gives (2), including the separate degree-zero correction responsible for $A_2=V+1$.

Taking global sections in (8) gives, for $n\ge2$,

$$
\begin{aligned}
h^0(W,nK_{W/\mathbf P^1})
&=(n+1)\dim R_n-n\dim R_{n-1}\\
&=\frac V6(4n^3-3n^2+n)+\frac c6n.
\end{aligned}
\tag{10}
$$

The cubic leading coefficient proves (3). There is also a direct intersection explanation: $K_{B/\mathbf P^1}=\pi^*H+F$ is nef, $F^2=0$, and $(\pi^*H)^2F=V$. Thus its cube is $V+3V=4V$, and the exceptional correction on $W$ does not change volume by (7).

The rank of $E_n$ is $\dim R_n-\dim R_{n-1}$. For $n\ge2$ it equals

$$
\frac V2n(n-1)+r.
\tag{11}
$$

This is the plurigenus of the smooth generic surface of $g$, so that surface has canonical volume $V$. In degree one, the rank is $r-1$.

## Multiplication and the intrinsic slope filtration

For fixed $n$, filter $E_n$ by the pieces of slope at least $2n-j$. The filtration is intrinsic as the Harder–Narasimhan filtration; the choice of lifts only splits it. Its associated piece is

$$
\operatorname{gr}_j E_n=A_j\otimes\mathcal O(2n-j).
\tag{12}
$$

The product of a degree-$i$ lift and a degree-$j$ lift in $R$ is a sum of terms

$$
p_{i+j-k}(s,t)\,a_k,\qquad k\le i+j,
$$

where the polynomial has degree $i+j-k$. After quotienting by the universal linear relation, these polynomials are sections of $\mathcal O(i+j-k)$. Therefore relative multiplication respects the index filtration:

$$
F_{\le i}E_m\otimes F_{\le j}E_n
\longrightarrow F_{\le i+j}E_{m+n}.
\tag{13}
$$

On the index-$i+j$ associated piece, only the constant coefficient survives, and the map is precisely

$$
A_i\otimes A_j\longrightarrow A_{i+j}
$$

with the line-bundle twists in (12). Thus the associated-graded multiplication records the actual quotient algebra $R/(s,t)$, not merely its Hilbert function.

## Consequence for a descent strategy

Every pencil satisfying the stated hypotheses has exactly the same slope multiplicities determined by $(V,r)$. In particular the identity $h^0(E_n(-2n))=1$ is already built into (1): its unique contribution is $A_0\otimes\mathcal O$. Neither this equality, global generation, nor a comparison of the splitting types among such pencils creates a smaller-volume divisor.

The relative volume $4V$ and generic canonical volume $V$ remain proportional to the unknown selector volume. The quotient algebras $R/(s,t)$ may have different multiplication as the pencil varies, but the multiplicities in (2) allow unbounded $V$. No contradiction to the actual minimum follows from these numerical data alone.

A strict generic canonical-volume drop must therefore leave the present canonical-member-and-nef-trace setting. In particular, it cannot be attributed solely to special-fibre torsion while retaining one normal Du Val member: the graph-canonicity argument excludes that correction globally. A pencil whose every member is noncanonical or nonnormal may have a genuine generic-rank defect relative to the raw dualizing sequence; that is different information and has not been controlled here. A non-nef trace likewise lies outside the vanishing and volume computation used above.

The result identifies the exact reference algebra against which such a different-pencil defect would have to be measured. It does not construct a pencil with a sufficiently large defect, prove a smaller integral movable volume, or settle the unrestricted Hodge-bound question.
