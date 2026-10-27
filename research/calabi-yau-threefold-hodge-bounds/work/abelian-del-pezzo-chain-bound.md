# Abelian del Pezzo chain bound

Date: 2026-10-27. Status: new uniform bound for an explicit degeneration branch, pending separate mathematical review. Arbitrarily many smooth internal abelian links are allowed. The branch condition is that the two rational endpoint programs, run with the actual polarization, terminate in del Pezzo Mori fibrations. The proof does not assume one constant polarization on all transported interfaces, and it does not require a product-interface cover.

## Result

Let $\mathcal X\to\Delta$ be a projective semistable degeneration with smooth total space, smooth projective irreducible components of $X_0$, and

$$
\omega_{X_0}\simeq\mathcal O_{X_0},\qquad
K_{X_t}\simeq\mathcal O_{X_t},\qquad
H^1(X_t,\mathcal O_{X_t})=H^2(X_t,\mathcal O_{X_t})=0.
\tag{1}
$$

Suppose there is an abelian double surface. The [abelian-interface reduction](abelian-interface-albanese-constraint.md) makes the incidence graph a path, with only abelian double surfaces and no triple intersection. Assume both endpoint Albanese boundary maps have connected fibers, so their general surface fibers are rational. Fix a relatively ample polarization and run the [polarized Mori program](rational-abelian-cap-polarized-mmp.md) on each endpoint.

If both terminal contractions are del Pezzo fibrations over the endpoint Albanese elliptic curves, then

$$
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)
\le45{,}934{,}949{,}999.}
\tag{2}
$$

The constant is deliberately coarse. The geometric result is uniformity over all such endpoint caps, all smooth internal links, all path lengths, and all gluing isogeny degrees. It does not include terminal conic output and does not reduce arbitrary strict projective Calabi–Yau threefolds to this degeneration branch.

## Terminal normal ray

Identify the interfaces with an abelian surface $A$ through the internal orbit correspondences. Let $C_-,C_+$ be the connected elliptic fiber classes of the endpoint boundary Albanese maps. Their complementary pullback lines give

$$
\nu=C_-\cdot C_+\in\mathbf Z_{>0}.
\tag{3}
$$

This integer can be arbitrarily large; it is not set equal to one.

At endpoint $i\in\{-,+\}$, write $W_i$ for the terminal del Pezzo model, $N_i^0$ for its boundary normal, and

$$
d_i=N_i^0\cdot C_i=K_{F_i}^2\in\{1,\ldots,9\},
\quad
n_i=-\frac{(N_i^0)^2}{2d_i},
\quad
Q_i=\frac{N_i^0+n_iC_i}{d_i}.
\tag{4}
$$

The normal of any smooth anticanonical abelian cap is not big. Since $N_i^0\cdot C_i>0$, positive square would select its ample sign, a contradiction. Hence $n_i\ge0$. One has

$$
Q_i^2=0,\qquad Q_i\cdot C_i=1,\qquad
N_i^0=d_iQ_i-n_iC_i.
\tag{5}
$$

The rational isotropic class $Q_i$ is nef. Indeed the positive cone of an abelian surface is its ample cone, and $Q_i\cdot C_i>0$ selects the positive closure. Thus $Q_i$ is a rational elliptic ray, with no assertion that it is the class of a primitive elliptic curve.

## Polarization cancellation through every link

Use the notation of [the transport note](abelian-link-polarization-transport.md#endpoint-cancellation). The endpoint center divisors are $D_i$, the weighted corrections are $E_i$, and the total internal normal defect is $F$. The terminal polarizations have restrictions

$$
H_i^0=t_iN_i^0+u_iC_i,\qquad t_i,u_i>0,
\qquad 0\le E_i\le t_iD_i.
\tag{6}
$$

Let $L$ be the sum of the polarization degrees along the internal ruling fibers and put $T=t_-+t_++L$. The total effective integral budget is

$$
S=N_-^0+N_+^0=D_-+D_++F\ge0.
\tag{7}
$$

The actual polarization transport, rather than an assumed common transported class, proves that

$$
T N_-^0+u_-C_- -u_+C_+\quad\text{and}\quad
T N_+^0+u_+C_+ -u_-C_-
\tag{8}
$$

are nef. Their effective expressions are given in equation (19) of the transport note.

Put $a=Q_-\cdot C_+$ and $b=Q_+\cdot C_-$. Intersecting (8) with the respective nef $Q_i$ gives

$$
u_-\ge a u_+ +Tn_-,\qquad
u_+\ge b u_- +Tn_+.
\tag{9}
$$

Thus $ab\le1$, and equality is impossible. If $ab=1$, both $n_i$ vanish and $u_-=a u_+$. The first nef class in (8) then has zero intersection with $Q_-$, so it is proportional to $Q_-$. After subtracting $Td_-Q_-$, this would make $u_-C_--u_+C_+$ proportional to an isotropic class. But its square is $-2\nu u_-u_+<0$. Therefore

$$
\boxed{ab<1.}
\tag{10}
$$

## Uniform total defect

The orthogonal complement of $\langle C_-,C_+\rangle$ is negative definite by Hodge index. Write

$$
\begin{aligned}
Q_-&=\frac a\nu C_-+\frac1\nu C_++v_-,\\
Q_+&=\frac1\nu C_-+\frac b\nu C_++v_+,
\end{aligned}
\qquad
v_\pm\perp C_-,C_+.
\tag{11}
$$

Equation (5) gives $v_-^2=-2a/\nu$ and $v_+^2=-2b/\nu$. Cauchy–Schwarz for the negative definite complement yields

$$
\frac{(1-\sqrt{ab})^2}{\nu}
\le J:=Q_-\cdot Q_+
\le\frac{(1+\sqrt{ab})^2}{\nu}
<\frac4\nu\le4.
\tag{12}
$$

In particular $J>0$. Let $S_0=d_-Q_-+d_+Q_+$. It is ample, and $S_0-S=n_-C_-+n_+C_+$ is nef. Since $S$ is nef on the abelian surface, (12) gives

$$
0\le S^2\le S_0^2=2d_-d_+J<648.
\tag{13}
$$

The integral square on an abelian surface is even, so $S^2\le646$. Pairing (7) with $Q_i$ gives

$$
0\le S\cdot Q_- =d_+J-n_--a n_+,
\qquad
0\le S\cdot Q_+ =d_-J-n_+-b n_-.
\tag{14}
$$

Consequently $n_-,n_+<36$.

Put $q=\operatorname{lcm}(d_-,d_+)\le72$. Since $(N_i^0)^2$ is even, $d_in_i$ is an integer. Therefore

$$
H_*:=qS_0=q\bigl(N_-^0+N_+^0+n_-C_-+n_+C_+\bigr)
\tag{15}
$$

is an integral ample class. Its degree on the full defect is bounded by

$$
\boxed{H_*\cdot S\le qS_0^2<46656,
\qquad H_*\cdot S\le46655.}
\tag{16}
$$

These are the same numerical bounds as for the [direct pair](abelian-cap-polarized-defect-bound.md), now obtained on the original abelian surface and through every internal link.

## Total topology correction

Let $r_i$ be the number of boundary-curve blowups at endpoint $i$. For internal link $j$, use the [fixed-locus notation](abelian-interface-albanese-constraint.md#internal-action-and-normal-defect): $c_j$ fixed curves of total genus $G_j$ and $2p_j$ isolated fixed points. Define

$$
N_{\mathrm{eff}}=r_-+r_++\sum_j(c_j+p_j),
\qquad
G_{\mathrm{eff}}=\sum_{i,k}g(B_{ik})+\sum_jG_j.
\tag{17}
$$

Every endpoint center and every irreducible internal defect curve is nef on $A$. The internal valuation bound counts $c_j+p_j$ by the corresponding defect multiplicities, and counts $G_j$ by their normalization genera. For any integral irreducible curve $C\subset A$,

$$
g(\widetilde C)\le1+\frac{C^2}{2},\qquad H_*\cdot C\ge1.
\tag{18}
$$

Adding these estimates over the effective divisor (7), including multiplicities, and using nonnegative pairwise intersections gives

$$
\boxed{N_{\mathrm{eff}}\le46655,\qquad
G_{\mathrm{eff}}\le46655+\frac{646}{2}=46978.}
\tag{19}
$$

The [terminal cap theorem](del-pezzo-abelian-cap-terminal-bound.md) applies because $n_i<36$. Its explicit constant is

$$
b_2(W_i)=2,\qquad
b_3(W_i)\le B:=45{,}934{,}856{,}354.
\tag{20}
$$

That theorem proves actual ampleness of $-K_{W_i}+36F_i$ and uses a universal Demailly embedding and a Chern calculation. No boundedness of individual del Pezzo caps without the normal-height bound is being assumed here.

## Cancellation of the path length

Let $k$ be the number of internal links and work with rational cohomology. In the semistable weight spectral sequence, the absence of triple strata leaves only

$$
E_1^{-1,q}=\bigoplus_eH^{q-2}(A_e)(-1),\quad
E_1^{0,q}=\bigoplus_vH^q(V_v),\quad
E_1^{1,q}=\bigoplus_eH^q(A_e).
\tag{21}
$$

The differentials are the alternating Gysin and restriction maps, and the spectral sequence degenerates at $E_2$. A precise geometric formulation is recorded in [Lee, *Semistable degenerations of Calabi–Yau manifolds and mirror P=W conjectures*, Theorems 2.6–2.7](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/semistable-degenerations-of-calabiyau-manifolds-and-mirror-pw-conjectures/9A7E93052B2CB9C09A02C48DACF2620D).

For degree two, the restriction map on $H^1$ is surjective. The internal summands identify the two boundary $H^1$ spaces, while the complementary endpoint Albanese images span the final four-dimensional $H^1(A)$.

The degree-two restriction map has rank at least $6k$. Indeed each internal ruling $g_j:V_j\to A$ is an actual morphism with two sections. Pullback of $H^2(A)$ restricts identically to both boundaries, and the incidence map on the $k$ internal vertices has rank $k$.

The Gysin map from $\bigoplus_eH^0(A_e)$ has rank $k+1$. Its first coefficient must vanish if the image on the left endpoint is zero, because the effective boundary has nonzero cohomology class; proceeding down the path forces every coefficient to vanish.

Finally, the kernel of the Gysin map

$$
\bigoplus_eH^1(A_e)(-1)\longrightarrow\bigoplus_vH^3(V_v)
\tag{22}
$$

has dimension at most four. Push its restriction on each internal component forward by $g_j$. The composition of a boundary Gysin map with $g_{j,*}$ is the identity, since each boundary is a section. Thus a kernel vector is determined by its value on one edge, a four-dimensional space. This argument also gives the trivial upper bound four when $k=0$.

The component formulas are

$$
\begin{aligned}
b_2(V_-)+b_2(V_+)&=4+r_-+r_+,\\
\sum_{j=1}^k b_2(V_j)&=7k+\sum_j(c_j+p_j).
\end{aligned}
\tag{23}
$$

Combining (21)–(23) cancels the unbounded path length and gives

$$
\boxed{b_2(X_t)\le N_{\mathrm{eff}}+7.}
\tag{24}
$$

Every double abelian surface has Euler number zero, so the semistable Euler formula gives $e(X_t)=\sum_ve(V_v)$. The endpoint blowup formulas and the internal fixed-locus formula therefore give the exact identity

$$
e(X_t)=4-b_3(W_-)-b_3(W_+)
+2N_{\mathrm{eff}}-2G_{\mathrm{eff}}.
\tag{25}
$$

For a strict smooth Calabi–Yau threefold, $e(X_t)=2+2b_2(X_t)-b_3(X_t)$. Equations (20), (24), and (25) imply

$$
b_3(X_t)\le2B+2G_{\mathrm{eff}}+12.
\tag{26}
$$

Equivalently,

$$
h^{1,1}(X_t)+h^{2,1}(X_t)
\le B+N_{\mathrm{eff}}+G_{\mathrm{eff}}+12
\le45{,}934{,}949{,}999,
\tag{27}
$$

which proves (2).

## Scope

The proof retains arbitrary smooth internal links, including their positive-dimensional and isolated fixed loci. It uses actual polarization transport and the actual polarized endpoint programs. Neither the number of links nor the degree of the endpoint product isogeny is bounded or required to be bounded.

The unresolved rational-endpoint branch is terminal conic output, including a mixed del Pezzo/conic pair. The conic normal identity includes an anti-invariant component that the isotropic decomposition (4) does not absorb when its anticanonical fiber degree is nonpositive. The [common ramification case](abelian-cap-common-ramification-bound.md) supplies a separate partial bound, while distinct conic ramification rays require further work. No conclusion about unrestricted projective Calabi–Yau threefolds follows from (2).
