# Small stable bundles on unbounded canonical surfaces

Date: 2026-10-14. Status: an explicit comparison showing that the existence of a stable rank-three bundle with the restricted tangent bundle's Chern classes does not bound the canonical degree. This strengthens the previous surface comparison, without giving a Calabi–Yau extension or a counterexample to deformation finiteness.

## Result

There exist smooth simply connected surfaces \(S_k\) with primitive very ample canonical bundle such that

\[
K_{S_k}^2\longrightarrow\infty,
\qquad c_2(S_k)-K_{S_k}^2=12,
\]

and rank-three vector bundles \(E_k\) satisfying

\[
\boxed{
c_1(E_k)=0,\qquad c_2(E_k)=12,
\qquad E_k\text{ is slope-stable with respect to }K_{S_k}.
}
\tag{1}
\]

For an actual primitive Calabi–Yau section \(S\), the earlier restriction result makes \(T_X|_S\) stable for sufficiently large degree, with the same rank and Chern classes. Thus adding these bundle properties to the numerical and integral surface conditions still does not force boundedness. The missing information includes the actual tangent or conormal sequence and its ambient realization.

## Bundle on the quadric

Write \(Q=\mathbf P^1_u\times\mathbf P^1_v\), and set

\[
D=\begin{pmatrix}0&0&0\\0&1&0\\0&0&2\end{pmatrix},
\qquad
C=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
\]

Define

\[
A(v)=v_0I+v_1D,\qquad B(u)=u_0I+u_1C,
\]

and let \(E_0\) be the cokernel in

\[
0\longrightarrow\mathcal O_Q(-1,-1)^3
\xrightarrow{\binom{A(v)}{B(u)}}
\mathcal O_Q(-1,0)^3\oplus\mathcal O_Q(0,-1)^3
\longrightarrow E_0\longrightarrow0.
\tag{2}
\]

This is an exact sequence of vector bundles. If \(A(v)\) is singular, its kernel is one coordinate axis, since its three eigenvalue zeros are distinct. If \(B(u)\) is singular, its kernel is an eigenspace of the cyclic matrix \(C\), and every nonzero eigenvector has three nonzero coordinates. The two kernels never meet nontrivially. Thus the first map in (2) has rank three everywhere, including the nine pairs at which both blocks are singular.

Let \(x,y\) denote the two ruling classes, so \(x^2=y^2=0\) and \(\int_Qxy=1\). Equation (2) gives

\[
\operatorname{ch}(E_0)
=3e^{-x}+3e^{-y}-3e^{-x-y}
=3-3xy.
\]

Consequently

\[
\operatorname{rk}E_0=3,
\qquad \det E_0\simeq\mathcal O_Q,
\qquad c_2(E_0)=3.
\tag{3}
\]

On a general fiber with \(v\) fixed, the block \(A(v)\) is invertible. Eliminating the corresponding summand in (2) identifies the restriction of \(E_0\) with \(\mathcal O_{\mathbf P^1}^3\). The same argument using \(B(u)\) proves triviality on a general fiber of the other ruling.

## Stability for every ample class

The cohomology of (2) gives \(H^0(Q,E_0)=0\): both middle summands have no sections, and \(H^1(Q,\mathcal O_Q(-1,-1))=0\).

To compute the dual sections, write a section of the dual middle term as two row vectors

\[
\ell(u)=u_0\ell_0+u_1\ell_1,
\qquad m(v)=v_0m_0+v_1m_1.
\]

It belongs to \(H^0(Q,E_0^*)\) precisely when

\[
\ell(u)A(v)+m(v)B(u)=0.
\]

Comparing the four bihomogeneous coefficients gives

\[
m_0=-\ell_0,\qquad
\ell_1=\ell_0C,\qquad
m_1=-\ell_0D,\qquad
\ell_0(CD-DC)=0.
\]

Here

\[
CD-DC=\begin{pmatrix}0&1&0\\0&0&1\\-2&0&0\end{pmatrix},
\qquad \det(CD-DC)=-2.
\]

Thus \(H^0(Q,E_0^*)=0\) as well.

Now let \(F\subset E_0\) be a saturated subsheaf of rank one or two, with \(\det F=\mathcal O_Q(a,b)\). Restriction to general fibers of the two rulings gives

\[
a\le0,\qquad b\le0,
\]

because each resulting subsheaf embeds into a trivial bundle on \(\mathbf P^1\). For any ample class \(L=\mathcal O_Q(U,V)\), where \(U,V>0\), a nonnegative slope for \(F\) would therefore require \(a=b=0\). Taking the top exterior power of the inclusion, and extending across its finite exceptional set, would then produce a nonzero section of either \(E_0\) or \(\bigwedge^2E_0\simeq E_0^*\). Both are impossible. Hence \(E_0\) is stable with respect to every ample class on \(Q\).

## Pullback to the canonical surface

Use the degree-four smooth bidouble covers \(\pi_k:S_k\to Q\) constructed in [the primitive canonical-surface comparison](primitive-canonical-surface.md). They have

\[
K_{S_k}=\pi_k^*\mathcal O_Q(U,V),
\quad U=12k+9,\quad V=12k+10,
\quad K_{S_k}^2=8UV.
\tag{4}
\]

The cited construction establishes simple connectedness, canonical primitivity and very ampleness, as well as \(c_2(S_k)-K_{S_k}^2=12\).

Set \(E_k=\pi_k^*E_0\). The base \(Q\) has trivial étale fundamental group, so \(\pi_k\) is genuinely ramified in the sense of [Biswas–Das–Parameswaran, Definition 2.1](https://arxiv.org/pdf/2203.03246#page=2). Their [Theorem 1.2, equivalently Theorem 2.5](https://arxiv.org/pdf/2203.03246#page=2) says that finite separable genuinely ramified pullback preserves stability with respect to the pulled-back polarization. Apply it with \(\mathcal O_Q(U,V)\). This proves \(K_{S_k}\)-stability of \(E_k\), and (3) gives

\[
c_1(E_k)=0,\qquad
\int_{S_k}c_2(E_k)=\deg(\pi_k)\int_Qc_2(E_0)=12.
\]

This proves (1). The external theorem supplies only stability under this finite pullback; the explicit bundle construction, its stability on \(Q\), and its Chern calculation were given above.

## Obstructed bundle deformation

For a rank-three stable bundle with \(c_1=0,c_2=12\) on a surface \(S\), Riemann–Roch gives

\[
\chi(\operatorname{End}_0E)=8\chi(\mathcal O_S)-72.
\]

Stability gives \(h^0(\operatorname{End}_0E)=0\), and consequently the fixed-determinant virtual dimension is

\[
h^1(\operatorname{End}_0E)-h^2(\operatorname{End}_0E)
=72-8\chi(\mathcal O_S).
\tag{5}
\]

For (4), \(\chi(\mathcal O_{S_k})=1+K_{S_k}^2/6\). Thus (5) equals \(64-4K_{S_k}^2/3\) and tends to minus infinity despite the explicit existence of stable bundles.

In fact \(h^1(Q,\operatorname{End}_0E_0)=10\). Its Euler characteristic is \(8-6\cdot3=-10\), its \(H^0\) vanishes by stability, and its \(H^2\) is dual to \(\operatorname{Hom}(E_0,E_0(-2,-2))\), which vanishes by the slope inequality. The split trace summand \(\mathcal O_Q\subset\pi_{k*}\mathcal O_{S_k}\) and projection formula embed this ten-dimensional group into \(H^1(S_k,\operatorname{End}_0E_k)\). Equation (5) therefore forces

\[
h^2(S_k,\operatorname{End}_0E_k)
\ge8\chi(\mathcal O_{S_k})-62.
\]

These growing obstruction spaces explain why a negative expected dimension is not a nonexistence argument.

## Ambient condition still missing

No identification of \(E_k\) or \(E_k^*\) with a restricted ambient tangent bundle is asserted. In particular, the construction does not give an exact sequence

\[
0\longrightarrow\mathcal O_{S_k}(-K_{S_k})
\longrightarrow E_k^*\longrightarrow\Omega^1_{S_k}\longrightarrow0
\]

arising from a smooth threefold embedding. The previous low-degree pencil already excludes every \(S_k\) from being a primitive ample divisor in a smooth Picard-one Calabi–Yau threefold. The present comparison isolates another insufficient replacement for that ambient structure; it leaves the unrestricted primitive-degree and deformation-finiteness problems open.
