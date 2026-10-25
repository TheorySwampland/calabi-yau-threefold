# Endpoint theta multiplication Koszul bound

Date: 2026-10-25. Status: proved quantitative upper bound and exact Koszul identification for the residual multiplication defect; pending separate mathematical review. The bound grows with the gonality and does not establish the desired defect bound of one.

## Result

Use the [residual-series notation](endpoint-theta-residual-birationality.md)

$$
K_C=2A,\qquad d=\deg A=3b+6,\qquad g=d+1,
\qquad h^0(A)=b+2,
$$

and let $E$ be a gonality pencil of degree $k$. Let $F$ be the fixed residual divisor and set

$$
M=A-E-F,\qquad P=E+F,\qquad
n=h^0(M),\qquad \varepsilon=2n+k-2(b+2).
\tag{1}
$$

Assume $h^0(P)=2$. The accepted residual-series theorem gives that $M$ is basepoint-free and birational, and that $\deg(M-P)>0$.

Write

$$
L=K_C-P=A+M,
\qquad
\kappa=\dim\operatorname{coker}
\bigl[H^0(M)\otimes H^0(L)\longrightarrow H^0(M+L)\bigr].
\tag{2}
$$

Then

$$
\boxed{0\le\kappa\le b-n=\frac{k-\varepsilon}{2}-2.}
\tag{3}
$$

The [boundary multiplication theorem](endpoint-theta-boundary-multiplication-defect.md) says that a rank-eight member of the actual general theta star requires $\kappa\ge2$. Combining it with (3) gives only $k\ge8+\varepsilon$, the same numerical restriction visible in the Steiner calculation. However, (3) also applies independently of the existence of a rank-eight member and can be combined with lower bounds on the multiplication defect.

There is an exact version of (3). For the point divisor $Z$ constructed below, let $\partial_Z$ be the connecting map in (8). Then

$$
\boxed{\kappa=b-n-\operatorname{rank}\partial_Z.}
\tag{4}
$$

Thus equality in the upper bound forces that connecting map to vanish for every admissible choice of $Z$.

## The evaluation-kernel filtration

The filtration used here is the one in the proof of [Pareschi, *Gaussian maps and multiplication maps on certain projective varieties*, Appendix Lemma 5, pp. 260–261](https://www.numdam.org/item/CM_1995__98_3_219_0.pdf#page=43). We give the construction in this specific situation; the birationality of $M$ ensures the required residual pencil is basepoint-free.

Choose a general divisor $D\in|M|$. Its image under the birational map defined by $M$ is a transverse hyperplane section in linear general position, and $D$ avoids the fixed base of $L$ and the support of $F$. Select $n-2$ of its points and call their sum $Z=p_1+\cdots+p_{n-2}$.

Those points impose $n-2$ independent conditions on $H^0(M)$, so $h^0(M-Z)=2$. Their span in the hyperplane containing $D$ contains no other point of $D$, by linear general position. Since that span lies in the same hyperplane, it meets the curve only in the selected points. The transversality of $D$ makes this intersection reduced. Hence $M-Z$ is a basepoint-free pencil.

Let $\mathcal M_M$ denote the kernel of evaluation by $H^0(M)$. Comparing evaluation by the residual pencil with the full evaluation gives

$$
0\longrightarrow M^{-1}(Z)
\longrightarrow\mathcal M_M
\longrightarrow\bigoplus_{i=1}^{n-2}\mathcal O_C(-p_i)
\longrightarrow0.
\tag{5}
$$

For completeness, the quotient of the two spaces of sections has dimension $n-2$ and evaluates isomorphically on $M|_Z$. Choose a basis diagonalizing these evaluations. The kernel of its sheaf evaluation onto $M|_Z$ is then the direct sum on the right of (5). The snake lemma gives the sequence.

Tensor (5) by $L$. Since $L-M=A$, this becomes

$$
0\longrightarrow A(Z)
\longrightarrow\mathcal M_M\otimes L
\longrightarrow\bigoplus_{i=1}^{n-2}L(-p_i)
\longrightarrow0.
\tag{6}
$$

The relevant cohomology dimensions are

$$
h^1(A(Z))=h^0(A(-Z))=b+4-n,
\qquad h^1(L(-p_i))=h^0(P(p_i))=2.
\tag{7}
$$

For the first equality of dimensions, choose a section of $P$ nonzero at every point of $Z$. Multiplication by it embeds the evaluation space of $M$ into that of $A$, so the selected points impose independent conditions on $H^0(A)$ as well. For the second, the points were chosen outside the base of $L=K_C-P$; Riemann–Roch then shows that adding any one of them does not increase $h^0(P)$.

Let

$$
\partial_Z:
\bigoplus_{i=1}^{n-2}H^0(L(-p_i))
\longrightarrow H^1(A(Z))
\tag{8}
$$

be the connecting map of (6). Since a curve has no second coherent cohomology, (6)–(7) give the exact count

$$
h^1(\mathcal M_M\otimes L)
=b+4-n-\operatorname{rank}\partial_Z+2(n-2)
=b+n-\operatorname{rank}\partial_Z.
\tag{9}
$$

## Counting the multiplication cokernel

Tensor the evaluation sequence for $M$ by $L$:

$$
0\longrightarrow\mathcal M_M\otimes L
\longrightarrow H^0(M)\otimes L
\longrightarrow M+L\longrightarrow0.
\tag{10}
$$

The target has $h^1(M+L)=h^0(P-M)=0$, because $\deg(M-P)>0$. Also $h^1(L)=h^0(P)=2$. The long exact sequence therefore gives

$$
h^1(\mathcal M_M\otimes L)=\kappa+2n.
\tag{11}
$$

Comparing (9) and (11) proves (4), and its nonnegative rank term proves (3). This argument does not require either $M$ or $L$ to be very ample.

## The precise Koszul group

Use the convention that $K_{p,q}(C,B,M)$ is the middle cohomology of

$$
\bigwedge^{p+1}H^0(M)\otimes H^0(B+(q-1)M)
\longrightarrow
\bigwedge^pH^0(M)\otimes H^0(B+qM)
\longrightarrow
\bigwedge^{p-1}H^0(M)\otimes H^0(B+(q+1)M).
\tag{12}
$$

Since $L=A+M$, the defect in (2) is exactly

$$
\operatorname{coker}\mu=K_{0,2}(C,A,M).
\tag{13}
$$

Its dual is the weight-zero group

$$
(\operatorname{coker}\mu)^*
\simeq K_{n-2,0}(C,A,M)
\simeq K_{n-2,1}(C,P,M),
\tag{14}
$$

after choosing a volume form on $H^0(M)$ to suppress the harmless one-dimensional determinant factor in Koszul duality. In this case (14) can be seen directly from the [dual-span calculation](endpoint-theta-boundary-multiplication-defect.md#the-full-theta-scroll-syzygy), without invoking any vanishing theorem. Indeed, $\operatorname{rank}\mathcal M_M=n-1$ and $\det\mathcal M_M=M^{-1}$, so

$$
\bigwedge^{n-2}\mathcal M_M\otimes A
\simeq\mathcal M_M^*\otimes P.
$$

The kernel-bundle description of (12) therefore identifies the middle quotient in (14) with

$$
\frac{H^0(\mathcal M_M^*\otimes P)}
{H^0(M)^*\otimes H^0(P)}.
\tag{15}
$$

Twisting the dual evaluation sequence by $P$ and applying Serre duality identifies (15) with the dual cokernel in (2). Thus the desired estimate $\kappa\le1$ is a small-dimensionality statement for this specific coefficient Koszul group. It is not ordinary projective normality of $M$.

## Why the standard vanishing criteria stop here

Green's $H^0$ lemma would make the multiplication in (2) surjective if

$$
h^1(L-M)\le h^0(M)-2.
$$

The statement is recalled, with its original theorem reference, in [Gallego–Purnaprajna, *Some results on surfaces of general type*, Lemma 2.7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/17864E5C05D908CB4D51C2EEFB5D1CC0/S0008414X00021246a.pdf). Here $L-M=A$, so the two sides are $b+2$ and $n-2$. The hypothesis misses by

$$
(b+2)-(n-2)=\frac{k-\varepsilon}{2}+2.
\tag{16}
$$

The refined mixed multiplication criteria in [Pareschi, Appendix Lemma 2 and Theorem 3, pp. 258–259](https://www.numdam.org/item/CM_1995__98_3_219_0.pdf#page=41) include the numerical requirement $\deg M+\deg L\ge3g-3$, as well as additional positivity assumptions. In the present situation

$$
\deg M+\deg L=3g-3-2\deg P<3g-3.
\tag{17}
$$

Thus those theorems do not establish vanishing here, even if their additional hypotheses were supplied. The alternative in Appendix Lemma 1 requires $\deg L-\deg M\ge g+1$, whereas the present difference is $g-1$.

The direct filtration retains a useful quantitative remainder, namely (3)–(4). A universal bound $\kappa\le1$ would require further information forcing sufficiently large rank in (8), or a new restriction on the coefficient Koszul group (14). Neither follows from the cited vanishing criteria.
