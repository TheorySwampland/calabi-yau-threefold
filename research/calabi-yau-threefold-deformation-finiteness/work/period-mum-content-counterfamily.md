# Trivial vanishing-lattice quotient does not bound MUM content

Date: 2026-10-14. Status: an explicit arithmetic counterfamily with exact symbolic verification. No polarized variation of Hodge structure or Calabi–Yau realization is asserted.

Continuation, 2026-10-14: the [parabolic pairing calculation](period-new-parabolic.md) leaves only Hodge degrees \((1,3)\). The [filtered tangent and canonical extension](period-new-filtered-tangent.md), [isolation at a common zero](period-common-zero-integrability.md), and [identity-tail neck exclusion](period-identity-tail-neck.md) impose further necessary conditions on a prescribed polarized realization. None proves existence, bounds the parameter \(n\), or makes this arithmetic family a counterexample to Calabi–Yau deformation finiteness.

## Statement

For every integer \(n\ge1\), there is a Zariski-dense representation

\[
\rho_n:\pi_1(\mathbf P^1\setminus S)\longrightarrow\operatorname{Sp}_4(\mathbf Z),
\qquad |S|=10,
\]

on one fixed unimodular symplectic lattice, with the following properties.

* One primitive peripheral monodromy \(T_n\) is regular unipotent, with cubic content
    \[
    \mu(T_n)=\gcd\{\text{entries of }(T_n-I)^3\}=4n^2.
    \]
* The other nine peripheral monodromies are primitive unit transvections of one common sign. Their vanishing vectors generate the entire integral lattice.
* Every peripheral rational conjugacy class is independent of \(n\).
* For the image \(\Gamma_n\), the determinant and trace gcd is
    \[
    q_{\Gamma_n}
    =\gcd_{g\in\Gamma_n}\det(g-I)
    =\gcd_{g\in\Gamma_n}\{\operatorname{tr}(\Lambda^2g)-2\operatorname{tr}(g)+2\}
    =1.
    \]

Thus a bound on this trace gcd alone cannot bound the cubic content of a peripheral regular unipotent, even with fixed puncture count, fixed rational local types, Zariski density, and primitive positive conifold factors. The [vanishing-lattice identity](period-vanishing-lattice.md) identifies exactly what the gcd does measure; this family separates that invariant from \(\mu\).

## A four-factor positive identity

Use the ordered basis \((e_1,e_2,f_1,f_2)\) of \(L=\mathbf Z^4\), and set

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad \omega(u,v)=u^tJv,
\qquad \tau_v=I+vv^tJ.
\]

Each \(\tau_v\) is integral symplectic; it is a primitive unit transvection when \(v\) is primitive in \(L\). Suppose that \(\omega(u,v)=3\). Then

\[
\boxed{\tau_u\tau_v\tau_{u+v}\tau_{2u+v}=I.}
\tag{1}
\]

To prove this, the rational plane \(W=\langle u,v\rangle_{\mathbf Q}\) is nondegenerate. All four transformations preserve \(W\) and fix \(W^\perp\) pointwise. In the ordered basis \((u,v)\), their restrictions are respectively

\[
\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
\begin{pmatrix}-5&12\\-3&7\end{pmatrix}.
\]

The first three multiply to

\[
\begin{pmatrix}7&-12\\3&-5\end{pmatrix}
=\begin{pmatrix}-5&12\\-3&7\end{pmatrix}^{-1}.
\]

Since \(L_{\mathbf Q}=W\oplus W^\perp\), this proves (1) on the full lattice. The identity itself does not require the four vectors to be primitive; that property will be checked for each use below.

## The nine-conifold factorization

Define

\[
\begin{aligned}
a&=e_1+ne_2,& b&=e_1-ne_2,& w&=e_2+3f_1,\\
d&=f_2,& r&=f_1,& s&=-3e_1+e_2.
\end{aligned}
\]

The two pairings \(\omega(b,w)=3\) and \(\omega(r,s)=3\) allow two applications of (1):

\[
\tau_b^{-1}=\tau_w\tau_{b+w}\tau_{2b+w},
\qquad
\tau_r\tau_s\tau_{r+s}\tau_{2r+s}=I.
\]

Consequently the nine positive factors

\[
\boxed{
P_n=
\tau_a\tau_w\tau_{b+w}\tau_{2b+w}\tau_d
\tau_r\tau_s\tau_{r+s}\tau_{2r+s}
=\tau_a\tau_b^{-1}\tau_d
}
\tag{2}
\]

give exactly the regular-unipotent matrix used in the [earlier conifold construction](period-conifold-factorization.md):

\[
P_n=
\begin{pmatrix}
1&-2n&0&2n\\
0&1&2n&0\\
0&0&1&0\\
0&-1&0&1
\end{pmatrix}.
\tag{3}
\]

Every vector in (2) has a coordinate equal to \(1\), except possibly

\[
2b+w=(2,1-2n,3,0)^t.
\]

Its constant coordinates \(2\) and \(3\) are coprime, so it too is primitive for every integer \(n\). Thus all nine factors are primitive unit transvections of the same sign on the fixed unimodular lattice. They are all conjugate in \(\operatorname{Sp}_4(\mathbf Z)\), since every primitive vector extends to an integral symplectic basis.

Set \(T_n=P_n^{-1}\). Direct multiplication in (3) gives

\[
(P_n-I)^4=0,
\qquad
(P_n-I)^3=-4n^2E_{13},
\qquad
(T_n-I)^3=4n^2E_{13}.
\tag{4}
\]

This proves regular unipotence and the claimed cubic content. Moreover,

\[
D_n=\operatorname{diag}(n,1,n^{-1},1)\in\operatorname{Sp}_4(\mathbf Q),
\qquad P_n=D_nP_1D_n^{-1},
\]

so the rational MUM conjugacy class is fixed as well. Map the ten positively oriented primitive peripheral generators to \(T_n\) followed by the nine factors in (2). Their product is the identity, defining the asserted punctured-sphere representation. The invariant \(\mu(T_n)\) distinguishes the integral local systems even after allowing a mapping class: the unique regular-unipotent puncture must be preserved, and both conjugation and inversion preserve this gcd.

## A determinant-one witness

Four of the displayed vanishing vectors form an integral basis:

\[
V=(a\ w\ r\ d)
=\begin{pmatrix}
1&0&0&0\\
n&1&0&0\\
0&3&1&0\\
0&0&0&1
\end{pmatrix},
\qquad \det V=1.
\tag{5}
\]

Hence the vanishing lattice equals \(L\), and the [lattice theorem](period-vanishing-lattice.md) gives \(q_{\Gamma_n}=1\) and zero integral coinvariant group.

There is also a direct single-word certificate, without using the full gcd theorem. Put

\[
G_n=\tau_a\tau_w\tau_r\tau_d\in\Gamma_n.
\]

For any four vectors \(v_1,\ldots,v_4\), telescoping the four-transvection product gives

\[
\tau_{v_1}\cdots\tau_{v_4}-I
=W(v_1\ v_2\ v_3\ v_4)^tJ,
\quad
W=(v_1,\tau_{v_1}v_2,\tau_{v_1}\tau_{v_2}v_3,
\tau_{v_1}\tau_{v_2}\tau_{v_3}v_4).
\]

The columns of \(W\) differ from the original columns only by combinations of preceding columns. Taking determinants therefore yields

\[
\det(G_n-I)=\det(V)^2=1.
\tag{6}
\]

All determinants in the gcd are integers and one equals \(1\), proving \(q_{\Gamma_n}=1\) directly.

## Zariski density

The image contains \(\tau_a,\tau_d,\tau_r=\tau_{f_1}\), and it also contains

\[
\tau_b=(\tau_w\tau_{b+w}\tau_{2b+w})^{-1}.
\]

It therefore contains the original group generated by \(\tau_a,\tau_b,\tau_{f_1},\tau_d\), whose Zariski density for every \(n\ne0\) was proved by the ten-dimensional Lie-algebra calculation in the [earlier construction](period-conifold-factorization.md#zariski-density). Thus \(\Gamma_n\) is Zariski dense, and its rational representation is absolutely irreducible and semisimple.

## A fourteen-puncture variant

To retain the earlier fourteen-puncture count exactly, replace \(w\) and \(s\) by

\[
w_2=e_2+2f_1,
\qquad s_2=-2e_1+e_2.
\]

For \(\omega(u,v)=2\), the product \(\tau_u\tau_v\tau_{u+v}\) acts as \(-I\) on \(\langle u,v\rangle_{\mathbf Q}\) and as \(I\) on its symplectic complement. Thus its square is the identity, giving the thirteen-factor formula

\[
P_n=
\tau_a\tau_{w_2}\tau_{b+w_2}\tau_b\tau_{w_2}\tau_{b+w_2}\tau_d
(\tau_r\tau_{s_2}\tau_{r+s_2})^2.
\tag{7}
\]

All these vectors are primitive, \(\det(a\ w_2\ r\ d)=1\), and the same density argument applies. This variant has the same \(T_n\), cubic content, and determinant gcd as the ten-puncture family.

## Verification and scope

The companion [symbolic certificate](period-mum-content-counterfamily.py) checks both positive identities on their rational planes, both full factorizations for a symbolic positive integer \(n\), the primitivity certificates, symplecticity, the nilpotence and cubic identities, rational conjugation, and the determinant-one witnesses. Run once from the repository root with:

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-mum-content-counterfamily.py

These are integral representations with the stated local linear-algebra data. Neither the condition \(q_{\Gamma_n}=1\), the primitive positive factorization, nor Zariski density supplies a global horizontal polarized Hodge filtration. No Calabi–Yau variation or threefold realizes this family by the argument here. The result only rules out deriving a bound on peripheral \(\mu\) from a bound on \(q_\Gamma\) together with the listed group-theoretic and local conditions.
