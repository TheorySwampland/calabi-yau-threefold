# A positive two-conifold MUM product preserves cubic content

Date: 2026-10-16. Batch 34. Status: an exact classification for the original MUM matrix of the [ten-puncture family](period-mum-content-counterfamily.md). It applies to arbitrary real vanishing vectors, and then specializes to every integral primitive pair. No braid-attainability assumption or finite-field refinement is needed.

## Classification

Fix \(n>0\), \(J=\left(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\right)\), polarization \(S=-J\), and \(\tau_v=I+vv^tJ\). Put

\[
T_n=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},
\qquad (T_n-I)^3=4n^2e_1e_1^tJ.
\tag{1}
\]

Call a regular unipotent matrix positive MUM when its primitive cubic form \(S(U-I)^3\) is positive semidefinite and nonzero, in the [fixed period-action convention](period-node-sign.md#nilpotent-criterion).

For arbitrary real vectors \(v,w\), the product

\[
B=T_n\tau_v\tau_w
\tag{2}
\]

is positive MUM if and only if

\[
\boxed{
v=xe_1+tf_2,\qquad w=pe_1+sf_2,
\qquad t^2+s^2<1.
}
\tag{3}
\]

In this case

\[
\boxed{(B-I)^3=4n^2(1-t^2-s^2)e_1e_1^tJ.}
\tag{4}
\]

If \(n\) is a positive integer and \(v,w\) are integral, (3) forces \(t=s=0\). If both vectors are primitive, then

\[
\boxed{
v,w\in\{e_1,-e_1\},\qquad
B=T_n\tau_{e_1}^2,\qquad
\mu(B)=4n^2.
}
\tag{5}
\]

Here \(\mu(B)\) is the gcd of the entries of \((B-I)^3\). Thus an exact positive MUM node of the prescribed two-conifold form retains the entire original cubic content. The result is a necessity statement for actual transported conifolds; it does not assert that the pair in (5) occurs in the required braid orbit.

## A determinant sandwich

Let \(U\) be any positive regular unipotent symplectic matrix and write

\[
(U-I)^3=\kappa uu^tJ,\qquad \kappa>0.
\]

For \(\varepsilon\in\{1,-1\}\), the rank-one determinant update gives

\[
\det(U\tau_a^\varepsilon-I)
=\varepsilon\kappa\,\omega(u,a)^2,
\qquad \omega(u,a)=u^tJa.
\tag{6}
\]

Indeed, set \(R=U-I\). Regular nilpotence gives \(\operatorname{adj}R=-R^3\), while \(Uu=u\). Hence the update term is

\[
\varepsilon a^tJ\operatorname{adj}(R)Ua
=-\varepsilon\kappa(a^tJu)(u^tJUa)
=\varepsilon\kappa\omega(u,a)^2.
\]

Suppose now that (2) is positive MUM, with cubic \((B-I)^3=\lambda bb^tJ\), \(\lambda>0\). The same intermediate matrix has two expressions:

\[
P=T_n\tau_v=B\tau_w^{-1}.
\]

Applying (6) on its two sides yields

\[
4n^2\omega(e_1,v)^2
=\det(P-I)
=-\lambda\omega(b,w)^2.
\tag{7}
\]

Both sides must vanish. In particular \(\omega(e_1,v)=0\). The identity

\[
\tau_v\tau_w=\tau_w\tau_{\tau_w^{-1}v}
\]

allows the same argument with \(w\) first, proving \(\omega(e_1,w)=0\). Thus both vectors lie in \(e_1^\perp\). All three factors of (2) fix \(e_1\), so regularity of \(B\) gives

\[
\ker(B-I)=\mathbf R e_1.
\tag{8}
\]

This step uses positivity on both ends of the product. The negative-MUM examples with small cubic content do not satisfy its hypothesis.

## The induced negative unipotent

Set \(N=\log B\), \(L=\mathbf R e_1\), and \(V_2=L^\perp/L\). For a regular nilpotent, \(\operatorname{im}N=L^\perp\), and the induced \(\overline N\) on \(V_2\) is nonzero with square zero. Choose a cyclic vector \(h\). The classes of \(Nh,N^2h\) form a basis of \(V_2\), and the induced alternating form satisfies

\[
\overline S([Nh],\overline N[Nh])
=S(Nh,N^2h)
=-S(h,N^3h)<0.
\tag{9}
\]

The quotient monodromy \(Q=\overline B=I+\overline N\) is therefore a negative nonidentity unipotent on this two-dimensional quotient. In coordinates \((\overline e_2,\overline f_2)\), this means

\[
Q=I-c\ell\ell^tJ_2,
\qquad c>0,\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{10}
\]

In particular \(Q_{12}\le0\). This opposite sign is forced by the cubic polarization; it is not an independent hypothesis on a component limit.

Write

\[
v=(x,y,0,t)^t,\qquad w=(p,q,0,s)^t.
\]

The original quotient matrix is the negative unit transvection

\[
\overline T_n=
\begin{pmatrix}1&0\\1&1\end{pmatrix}
=\tau_{(0,1)}^{-1}.
\]

Consequently

\[
Q=\tau_{(0,1)}^{-1}\tau_{(y,t)}\tau_{(q,s)}.
\tag{11}
\]

Put \(m=ys-tq\). Direct multiplication gives the two exact identities

\[
f:=\operatorname{tr}Q-2
=y^2+q^2-m^2+myq,
\qquad Q_{12}=m^2+f.
\tag{12}
\]

Unipotence gives \(f=0\); negativity gives \(Q_{12}\le0\). Thus \(m=0\), and (12) then forces \(y=q=0\). Formula (11) reduces to

\[
Q=
\begin{pmatrix}1&0\\1-t^2-s^2&1\end{pmatrix}.
\tag{13}
\]

Being negative and nonidentity is exactly the condition \(t^2+s^2<1\). This proves the necessity of (3). In the integral setting, the fact that \(\overline T_n\) is a **negative unit** transvection now forces both projected conifold vectors to vanish.

## Cubic calculation and sufficiency

For the vectors in (3), put

\[
A=x^2+p^2,\qquad H=xt+ps,\qquad C=t^2+s^2.
\]

The two conifold factors commute, and (2) is explicitly

\[
B=
\begin{pmatrix}
1&2nC-H&A-2nH&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1-C&H-2n&1
\end{pmatrix}.
\tag{14}
\]

Its displacement has fourth power zero and cubic

\[
(B-I)^3=4n^2(1-C)e_1e_1^tJ.
\]

For \(C<1\) this cubic is nonzero with the positive sign, proving sufficiency as well as (4). If the vectors are integral, \(C<1\) implies \(C=0\); their primitivity then gives (5).

## Consequence for the remaining branch

In the [three-conifold branch reduction](period-global-tc3-budget.md#boundary-rank-budget), the remaining positive-outer core has local displacement ranks \((3,1,4)\), with the rank-three node supplied by a \(TC^2\) child. The core sees the original-marking product \(B=T_n\tau_v\tau_w\); the child sees \(B^{-1}\).

**Corollary.** The actual remaining three-conifold branch is excluded as \(n\to\infty\).

The core limit is absolutely irreducible, and its limiting rank-three node is positive MUM. The new [carrier lattice compactness lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) supplies bounded integral bases in the core's Hodge frame. It therefore retains the full real symplectic Jordan type and sign of the exact peripheral matrices, after passage to a subsequence. In particular, the exact \(B\) is eventually positive MUM. Formula (5) now gives \(\mu(B)=4n^2\), with no further assumption on the internal character matching of the \(TC^2\) child.

The [content argument for a new MUM node](period-global-tc3-budget.md#the-content-argument-for-a-new-mum-node) consequently forces zero outer energy on this core, contradicting its positive-outer hypothesis. This uses compactness on the absolutely irreducible core; it does not infer sign retention merely from convergence on a finite collar.

## New certificate

The companion [certificate](period-tc2-positive-mum.py) checks the original determinant update, the two quotient identities (12), and the full matrix, nilpotence, and cubic formulas (14). The sign and quotient deductions are proved above, rather than inferred from finite searches. No earlier certificate is rerun.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-tc2-positive-mum.py
```
