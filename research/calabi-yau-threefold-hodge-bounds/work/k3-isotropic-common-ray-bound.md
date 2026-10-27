# Common isotropic ray in a K3 path

Date: 2026-10-27. Status: a complete conditional bound for the internal defect of a smooth K3-interface path. It uses the previously established cap bound and normal-defect identity; it does not treat two distinct nonzero endpoint rays.

## Statement

Consider a normally matched path with smooth projective components, one-boundary K3 caps at its endpoints, and arbitrary smooth internal K3 links. Identify the double K3 surfaces using the link correspondences. Suppose both endpoint normal classes are nef and non-big, and that their mutual intersection is zero. This includes the case where either normal is zero.

If at least one normal is nonzero, there is a primitive nef isotropic class \(F\) and integers \(m_-,m_+\ge0\) such that

\[
N_-=m_-F,\qquad N_+=m_+F,\qquad d=m_-+m_+.
\tag{1}
\]

For each internal link let \(c_i\) count its interior fixed curves, let \(2p_i\) count its isolated fixed points, and let \(G_i\) be the sum of the fixed-curve genera. Then

\[
\boxed{\ \sum_i(c_i+p_i)\le34d,\qquad \sum_iG_i\le d.\ }
\tag{2}
\]

If both endpoint normals vanish, both quantities in (2) vanish. These estimates allow an arbitrary number of internal links. They do not require a common chosen polarization on all K3 surfaces or a regular ruling of each link.

## Total defect

Two nonzero nef isotropic classes on a K3 surface have zero intersection precisely when they lie on the same ray. This is the equality case of the surface Hodge index theorem. A rational ray has a unique primitive integral generator, so the endpoint classes have the form (1).

The [arbitrary-link divisor budget](link-divisor-budget.md) supplies an actual effective integral divisor \(E_i\) for each link. Normal matching and transport through the boundary isomorphisms give

\[
E:=\sum_iE_i\sim N_-+N_+=dF.
\tag{3}
\]

The assertion concerns this total effective divisor, rather than only its numerical class or the support of its negative part. If both normals vanish, \(E\) is an effective linearly trivial divisor and hence is zero.

The primitive nef isotropic class defines a genus-one fibration

\[
f:S\longrightarrow\mathbb P^1,\qquad
\mathcal O_S(F)\simeq f^*\mathcal O_{\mathbb P^1}(1),\qquad
f_*\mathcal O_S=\mathcal O_{\mathbb P^1}.
\tag{4}
\]

The primitive K3 pencil has no multiple fiber. By the projection formula, all sections of \(\mathcal O_S(dF)\) are pulled back from \(\mathbb P^1\). Consequently every member of \(|dF|\), including the actual divisor (3), is a sum of scheme-theoretic fibers:

\[
E=\sum_t a_t f^{-1}(t),\qquad a_t\in\mathbb Z_{\ge0},\qquad \sum_ta_t=d.
\tag{5}
\]

The pencil statement and the absence of multiple fibers are in [Huybrechts, *Lectures on K3 surfaces*, Chapter 2, Proposition 3.10 and Remark 3.13](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

## Fiber coefficient bound

For a scheme-theoretic fiber \(T=\sum_j n_jC_j\), put \(w(T)=\sum_jn_j\). Kodaira's table gives the following possibilities. The table is reproduced in [Huybrechts, Chapter 11, Theorem 1.9, pages 211–212](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

| Fiber type | Sum of component multiplicities \(w(T)\) | Bound needed here |
| --- | ---: | ---: |
| Smooth fiber, \(\mathrm I_1\), or \(\mathrm{II}\) | \(1\) | \(1\) |
| \(\mathrm I_n\), \(n\ge2\) | \(n\) | \(19\) |
| \(\mathrm{III}\) or \(\mathrm{IV}\) | \(2\) or \(3\) | \(3\) |
| \(\mathrm I_n^*\), \(n\ge0\) | \(2n+6\) | \(34\) |
| \(\mathrm{IV}^*\), \(\mathrm{III}^*\), or \(\mathrm{II}^*\) | \(12\), \(18\), or \(30\) | \(30\) |

For completeness, the bounds \(n\le19\) and \(n\le14\) do not require a section of the genus-one fibration. The components of a reducible fiber with \(r+1\) components span a negative definite rank-\(r\) lattice in \(F^\perp/\mathbb RF\). This quotient has dimension \(\rho(S)-2\le18\). Thus \(r\le18\). For \(\mathrm I_n\) the rank is \(n-1\), and for \(\mathrm I_n^*\) it is \(n+4\). Hence every fiber satisfies

\[
w(T)\le34.
\tag{6}
\]

All components of a singular fiber have rational normalization. A smooth fiber is a single genus-one curve. Writing the actual total divisor as \(E=\sum_C b_CC\), equations (5) and (6) therefore imply

\[
\sum_Cb_C\le34d,\qquad
\sum_Cb_C\,g(\widetilde C)\le d.
\tag{7}
\]

Apply the divisor budget to each \(E_i\) and add. This gives (2), even when a single fiber is divided among several link defects and even when a component occurs repeatedly.

## Smoothing consequence

Suppose the path occurs in the established smooth-component semistable setting and its smooth fiber \(X\) is a strict projective Calabi–Yau threefold. Write

\[
A=\sum_i(c_i+p_i),\qquad G=\sum_iG_i.
\tag{8}
\]

The link cohomology and smoothing calculation in [the divisor budget](link-divisor-budget.md) gives, for an integer \(0\le r\le22\),

\[
b_2(X)=b_2(W_-)+b_2(W_+)+A-r-1,
\tag{9}
\]

\[
b_3(X)=b_3(W_-)+b_3(W_+)+44+2G-2r.
\tag{10}
\]

The cap vanishings \(h^1(\mathcal O_{W_i})=h^2(\mathcal O_{W_i})=0\) are those already established for this strict smoothing setting. They imply \(e(W_i)=2+2b_2(W_i)-b_3(W_i)\), which also derives (10) from the Euler formula in the cited note.

Let \(B_2,B_3,M\) be the uniform constants from [the nef isotropic cap bound](nef-isotropic-k3-cap-bound.md), so that \(b_2(W_i)\le B_2\), \(b_3(W_i)\le B_3\), and \(m_i\le M\). Then

\[
\begin{aligned}
h^{1,1}(X)+h^{2,1}(X)
&\le 2B_2+B_3+35d+20\\
&\le2B_2+B_3+70M+20.
\end{aligned}
\tag{11}
\]

When one normal is zero, the last term \(70M\) can be replaced by \(35M\); when both vanish, it is zero. This is a uniform Hodge bound for the common-ray branch, obtained from a bound on the actual total defect and not merely from the endpoint Betti bounds.

## Remaining case

If both endpoint normals are nonzero and their primitive rays \(F_-,F_+\) are distinct, then \(F_-\cdot F_+>0\), and

\[
(N_-+N_+)^2=2m_-m_+(F_-\cdot F_+)>0.
\tag{12}
\]

The total defect is then big and is not a sum of fibers of one pencil. The argument above provides no bound for \(F_-\cdot F_+\). That case needs additional control from actual ambient restriction cones or another geometric mechanism.
