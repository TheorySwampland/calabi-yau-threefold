# Schur index and the surface threshold

Date: 2026-10-25. Status: exact representation and restriction identities, with a uniform cohomological obstruction on the smooth proportional-square branch. These deductions do not produce a rational selector or exclude the full \(\mathrm{SU}_3\) residual. Independent mathematical review remains pending.

## Result

Changing from symmetric powers to arbitrary Schur representations does not remove the Euler obstruction in the smooth Euler-zero branch. This remains true for representations whose highest weights grow arbitrarily quickly, and for arbitrary nonnegative combinations of them. On the Chern-zero hyperplane, every rank-normalized index is the same cubic. For the smooth residual relation \(\beta^2=\kappa c_2(X)\), leaving that hyperplane gives a universal quadratic-Casimir threshold: above the threshold the threefold has forced second cohomology and the ample surface has forced first cohomology.

There is also an exact restriction identity on a canonical target. For a reflexive tangent representation \(\mathcal E\) of rank \(r\), its dual \(\mathcal E^*\), an integral \(P\) in the rational envelope, and a Cartier surface \(S\in|H|\),
\[
\boxed{
\begin{aligned}
&\chi_Y\bigl((\mathcal E\oplus\mathcal E^*)\otimes(P-H)\bigr)
+\chi_S\bigl((\mathcal E\oplus\mathcal E^*)|_S\otimes P|_S\bigr)\\
&\hspace{35mm}=\frac{rP^3}{3}+d(\mathcal E),
\qquad
d(\mathcal E)=\operatorname{length}\mathcal Ext_Y^1(\mathcal E,\mathcal O_Y).
\end{aligned}}
\tag{SC1}
\]
Thus, whenever \(d(\mathcal E)=0\) and \(P^3\le0\), making the shifted threefold index positive forces a negative surface index. The local defect is retained explicitly; this statement does not eliminate the positive-defect mechanism of the [reflexive-duality selector](general-reflexive-duality-selection.md).

The all-Schur MCM and local connection consequence is developed separately in [Schur defect and connection](general-schur-defect-connection.md). The present note addresses the complementary obstruction when a cubic term remains, and the failure of representation changes to improve the smooth restriction threshold.

## Exact canonical restriction

Use the canonical setting of [reflexive duality](general-reflexive-duality-selection.md): \(Y\) is a projective Gorenstein canonical threefold with trivial canonical bundle and a smooth strict crepant source; \(\beta\) is nef of numerical dimension two and intrinsically Chern-zero; \(W\) is its minimal rational envelope. In particular, the intrinsic Chern functional and every singular-curve degree vanish on \(W\).

Let \(\mathcal E\) be the reflexive sheaf associated on \(Y_{\mathrm{reg}}\) to an algebraic \(\mathrm{SL}_3\)-representation. Its first Chern character is zero, and its second Chern character is a scalar multiple of \(c_2(T_{Y_{\mathrm{reg}}})\). The same singular Riemann–Roch localization and Gorenstein duality used for symmetric powers therefore give
\[
\chi_Y(\mathcal E\otimes P)+\chi_Y(\mathcal E^*\otimes P)
=\frac{rP^3}{3}+d(\mathcal E)
\qquad(P\in W).
\tag{SC2}
\]
This is the general paired identity in [Schur defect and connection](general-schur-defect-connection.md). It does not require Euler zero or a vanishing cubic.

Multiplication by a local equation of \(S\) is injective on the torsion-free sheaf \(\mathcal E\). Hence
\[
0\longrightarrow\mathcal E(P-H)
\longrightarrow\mathcal E(P)
\longrightarrow\mathcal E|_S(P|_S)
\longrightarrow0
\tag{SC3}
\]
is exact, and the same holds for the dual. Adding their Euler identities proves (SC1). The restriction in this formula is the ordinary coherent restriction, not a subsequently taken reflexive hull; no local-freeness assertion on \(S\) is needed.

If \(d(\mathcal E)=0\), \(P^3\le0\), and the first term in (SC1) is positive, then
\[
h^1\!\left(S,(\mathcal E\oplus\mathcal E^*)|_S\otimes P|_S\right)
\ge
\chi_Y\!\left((\mathcal E\oplus\mathcal E^*)\otimes(P-H)\right)
-\frac{rP^3}{3}>0.
\tag{SC4}
\]
This follows from \(h^1=h^0+h^2-\chi\) on a surface. Thus a positive shifted index cannot be combined with vanishing of this surface first cohomology. This is an obstruction to that particular restriction argument, not a claim that every conceivable surface argument fails.

Quotient germs have MCM covariant modules for every finite-dimensional representation, so \(d(\mathcal E)=0\) applies there. For nonquotient germs, a positive defect remains a separate term and must not be discarded. The identity also does not assert that every lattice approximant has nonpositive cube.

## Character for every highest weight

Now let \(X\) be a smooth projective Calabi–Yau threefold. Write \(E_{a,b}\) for the bundle associated to the irreducible \(\mathrm{SL}_3\)-representation of highest weight \((a,b)\), where \(a,b\ge0\) and \((1,0)\) is the tangent representation. Set
\[
\begin{aligned}
r_{a,b}&=\frac{(a+1)(b+1)(a+b+2)}2,\\
A_{a,b}&=\frac{a^2+ab+b^2+3a+3b}{12},\\
B_{a,b}&=\frac{(a-b)(2a+b+3)(a+2b+3)}{120}.
\end{aligned}
\tag{SC5}
\]
Up to the top degree on \(X\),
\[
\boxed{
\frac{\operatorname{ch}(E_{a,b})}{r_{a,b}}
=1-A_{a,b}c_2(X)+B_{a,b}c_3(X).
}
\tag{SC6}
\]

Here is an algebraic derivation from the symmetric character already used in [symmetric Euler selection](general-symmetric-euler-selection.md). For the standard three-dimensional representation \(V\), contraction gives the representation-ring identity
\[
[E_{a,b}]
=[\operatorname{Sym}^aV\otimes\operatorname{Sym}^bV^*]
-[\operatorname{Sym}^{a-1}V\otimes\operatorname{Sym}^{b-1}V^*],
\tag{SC7}
\]
where a negative symmetric power means zero. Equivalently, the first tensor product decomposes into the representations \(E_{a-k,b-k}\) for \(0\le k\le\min(a,b)\). For \(s_m=\binom{m+2}{2}\), the symmetric character is
\[
\frac{\operatorname{ch}(\operatorname{Sym}^mT_X)}{s_m}
=1-\frac{m(m+3)}{12}c_2(X)
+\frac{m(m+3)(2m+3)}{120}c_3(X).
\tag{SC8}
\]
Duality preserves the degree-two term and negates the degree-three term. Multiply the two characters in (SC7) and subtract. Since neither character has a degree-one term, no additional cross term contributes in dimension three. The resulting rank, degree-two coefficient and degree-three coefficient are exactly (SC5)–(SC6).

For example, \((a,b)=(1,0)\) gives \(r=3\), \(A=1/3\), \(B=1/6\), recovering \(\operatorname{ch}(T_X)=3-c_2(X)+c_3(X)/2\). Interchanging \(a,b\) preserves \(A\) and negates \(B\), as duality requires.

The Todd class is \(1+c_2(X)/12\). Riemann–Roch therefore gives the exact formula
\[
\boxed{
\frac{\chi(X,E_{a,b}\otimes L)}{r_{a,b}}
=\frac{L^3}{6}
+\left(\frac1{12}-A_{a,b}\right)c_2(X)L
+B_{a,b}c_3(X).
}
\tag{SC9}
\]

## The cubic survives every nonnegative combination

Assume first that \(c_3(X)=0\). If \(c_2(X)L=0\), then (SC9) reduces to
\[
\boxed{\chi(X,E\otimes L)=\operatorname{rk}(E)\frac{L^3}{6}}
\tag{SC10}
\]
for every actual tensor representation \(E\). Complete reducibility extends the irreducible calculation to all representations. In particular, (SC10) remains exact when the highest weights depend on \(L\), with no growth restriction.

More generally, (SC10) holds without assuming \(c_3(X)=0\) for every self-dual representation, or for any combination whose total degree-three character vanishes. A direct sum of a representation and its dual is an example. Full \(\mathrm{SU}_3\) holonomy does not change these identities.

Consequently a negative cubic cannot be dominated by increasing the Schur degree or changing the ratio of the two highest weights. Any finite nonnegative combination, normalized by its total weighted rank, still has index \(L^3/6\). This observation applies directly to the numerical obstruction in [tangent rank and approximation](general-tangent-rank-approximation.md): growing representation size does not itself supply a positive term competing with a diverging negative cubic. Singular local defects or nonzero constant representation indices are additional data, not consequences of the smooth character formula.

## Surface character

Let \(S\in|H|\) be a smooth ample surface. Adjunction gives
\[
K_S=H|_S,
\qquad
\chi(\mathcal O_S)=\frac{2H^3+c_2(X)H}{12}.
\tag{SC11}
\]
Surface Riemann–Roch and (SC6) imply
\[
\boxed{
\frac{\chi(S,E_{a,b}|_S\otimes L|_S)}{r_{a,b}}
=\frac{L^2H-LH^2}{2}+\frac{H^3}{6}
+\left(\frac1{12}-A_{a,b}\right)c_2(X)H.
}
\tag{SC12}
\]
The term involving \(B_{a,b}\) disappears on the surface. In particular, ampleness of \(\beta|_S\) does not replace \(c_2(X)H\) by the vanishing quantity \(c_2(X)\beta\).

## Uniform quadratic-Casimir threshold

Impose the smooth residual relation
\[
\beta^2=\kappa c_2(X),\qquad \kappa>0,
\qquad c_2(X)\beta=0,
\tag{SC13}
\]
from [the full Chern face](general-full-chern-face-selection.md). Assume \(c_3(X)=0\); alternatively, use only representation combinations whose degree-three characters vanish.

Take integral approximants in the minimal rational envelope,
\[
P_j=t_j\beta+\delta_j\in W,
\qquad t_j\to\infty,\qquad \delta_j\text{ bounded},
\]
and fix an integral divisor \(u\) with \(d=c_2(X)u>0\). Put
\[
L_j=P_j-u,\qquad h=c_2(X)H>0.
\tag{SC14}
\]
Since \(c_2(X)|_W=0\), relation (SC13) gives \(\beta^2\delta_j=0\), and hence
\[
c_2(X)L_j=-d,
\qquad L_j^3=-3\kappa d\,t_j^2+O(t_j),
\qquad L_j^2H=\kappa h\,t_j^2+O(t_j).
\tag{SC15}
\]

At each \(j\), allow any finite collection of representations and nonnegative weights \(w_{ij}\). Set
\[
R_j=\sum_iw_{ij}r_{ij}>0,
\qquad
\overline A_j=\frac{\sum_iw_{ij}r_{ij}A_{ij}}{R_j}.
\tag{SC16}
\]
Let \(I_{X,j}\) and \(I_{S,j}\) denote the corresponding weighted indices divided by \(R_j\). Equations (SC9), (SC12) and (SC15) give
\[
\boxed{
\begin{aligned}
I_{X,j}&=d\left(\overline A_j-\frac{\kappa t_j^2}{2}\right)+O(t_j),\\
I_{S,j}&=h\left(\frac{\kappa t_j^2}{2}-\overline A_j\right)+O(t_j).
\end{aligned}}
\tag{SC17}
\]
Both error constants are independent of the representations and their weights. They depend only on the fixed numerical data and the bound on \(\delta_j\). In fact the representation term cancels exactly:
\[
\frac{I_{X,j}}d+\frac{I_{S,j}}h
=\frac{L_j^3}{6d}
+\frac{L_j^2H-L_jH^2}{2h}
+\frac{H^3}{6h}.
\tag{SC18}
\]

For a single family with \(a_j/t_j\to p\) and \(b_j/t_j\to q\), the common threshold is
\[
\boxed{p^2+pq+q^2=6\kappa.}
\tag{SC19}
\]
Nonnegative mixtures replace the quadratic expression by its rank-weighted average. They do not move the threshold. The critical band of width \(O(t_j)\) in \(\overline A_j-\kappa t_j^2/2\) is not decided by the leading calculation.

## Actual cohomology above the threshold

Suppose the weights in (SC16) are nonnegative integers, and write \(E_j\) for the corresponding direct sum. If, for some fixed \(\epsilon>0\),
\[
\overline A_j-\frac{\kappa t_j^2}{2}\ge\epsilon t_j^2,
\tag{SC20}
\]
then (SC17) yields
\[
h^1(S,E_j|_S\otimes L_j|_S)
\ge R_jh\epsilon t_j^2-O(R_jt_j).
\tag{SC21}
\]
Thus the obstruction is actual nonvanishing on the ample surface, not merely a lack of a uniform vanishing theorem.

There is also forced second cohomology on \(X\). Relation (SC13) makes \(c_2(X)\) nonnegative on the pseudoeffective divisor cone, since the square of a nef class is nonnegative on effective divisors and their limits. Therefore \(L_j\), whose Chern degree is negative, is not pseudoeffective. The class \(-L_j\) is not pseudoeffective either for large \(j\), because \((-L_j)H^2=-t_j\beta H^2+O(1)<0\).

The [tensor-section obstruction](general-prime-free-null-selection.md#the-determinant-gap) applies to every \(\mathrm{SL}_3\)-representation and its dual: it is a direct summand of a cotangent tensor power, using the volume form to identify tangent factors with second exterior cotangent powers. A nonzero section after twisting by a line bundle would make the twist pseudoeffective. Consequently
\[
H^0(X,E_j\otimes L_j)=H^3(X,E_j\otimes L_j)=0.
\tag{SC22}
\]
Serre duality is used for degree three. Hence \(h^2\ge\chi\), and (SC17) gives
\[
\boxed{
h^2(X,E_j\otimes L_j)
\ge R_jd\epsilon t_j^2-O(R_jt_j).
}
\tag{SC23}
\]
No upper bound on the highest weights is needed for (SC21)–(SC23). The symmetric-power threshold from [prime-free stability](general-prime-free-null-selection.md) is therefore the special case \((a,b)=(m,0)\) of an obstruction shared by every Schur shape and every actual direct sum.

## Virtual cancellation

Let \(V=\sum_iv_iE_i\) be a virtual representation of rank zero. Assume \(c_3(X)=0\), or that its total degree-three character vanishes, and put
\[
C=\sum_iv_ir_iA_i.
\tag{SC24}
\]
For a twist with \(c_2(X)L=-d\), formulas (SC9) and (SC12) give exactly
\[
\boxed{
\chi_X(V\otimes L)=Cd,
\qquad
\chi_S(V|_S\otimes L|_S)=-Ch.
}
\tag{SC25}
\]
On the Chern-zero hyperplane the virtual threefold index is zero. Thus removing the cubic by a rank-zero subtraction does not retain an independent positive index there; away from it, the surface contribution reverses the threefold contribution exactly.

Moreover, virtual subtraction does not preserve the cohomological sign used in an effectivity argument. Knowing that each actual twisted bundle has Euler characteristic at most zero imposes no sign on a difference of those characteristics. Additional exactness or control of the cohomology of a complex would be needed; the representation-ring identity alone supplies neither.

## Remaining geometric input

The calculations do not bound the rank of the tangent Hessian and do not force a product cover. Their general conclusion is that the smooth Euler-zero obstruction survives every Schur choice, arbitrary growth of representation size, nonnegative mixing, and formal rank cancellation. Full \(\mathrm{SU}_3\) holonomy supplies stability and the absence of symmetric differentials, but does not add a term to these indices.

On canonical targets, positive local Ext defects and individual singular Riemann–Roch indices remain possible additional inputs. The exact paired restriction formula (SC1) preserves their contribution. After those terms vanish, any successful route needs geometric information beyond these Euler characters, such as a controlled connection, a global tensor, or a rational nef class obtained by another construction. Neither the ample surface nor the Casimir calculation currently supplies that information.
