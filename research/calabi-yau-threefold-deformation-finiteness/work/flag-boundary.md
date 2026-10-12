# Boundary reduction for the flag tube

Date: 2026-10-12. Scope: attachment of the repeated tube to the fixed complement in [low-chern-flag.md](low-chern-flag.md). This is a conditional calculation for a hypothetical smoothing whose marked interior tube is one of the explicit toric models in [flag-affine.md](flag-affine.md) or [flag-collar-height.md](flag-collar-height.md). It does not identify an arbitrary zero-charge tube with these models, construct a complete smoothing, or determine the final Picard rank.

## Result

The growing local class spaces along the six boundary ring lines do not automatically survive as a global Cartier obstruction. For the marked toric interior considered here, their common coefficient space of dimension at least \(L-14\) cancels against actual global vertical divisors. The remaining tube adjustment space has dimension at most sixteen, independent of the path length \(L\). If the six full ring germs are marked toric extensions of that interior, these dimensions improve to \(L-3\) and five, respectively. The positive collar in [flag-collar-height.md](flag-collar-height.md) supplies such marked ring extensions locally for every \(L\).

The exact remaining obstruction is the quotient in (17) below. Its numerator includes the actual complement, its charged locus, and all boundary compatibility conditions. This note does not prove that quotient vanishes or is nonzero. The reduction therefore excludes a direct argument from increasing boundary stalk dimensions for these marked cores, while retaining the finite attachment question.

## Geometric setting

Let \(\mathcal X\to\operatorname{Spec}\mathbf C[[t]]\) be a normal projective flat smoothing of the full flag Stanley–Reisner sphere. Write its central components as the disjoint label sets

\[
\{D_{j,i}:0\le j<L,\ i\in\mathbf Z/6\mathbf Z\}
\quad\sqcup\quad
\{D_\alpha:\alpha\in I_C\}.
\]

The first set corresponds to the tetrahedra

\[
\{p_j,p_{j+1},r_i,r_{i+1}\}
\]

of the tube \(P_L^{\mathrm{path}}*C_6\). The complementary set has \(|I_C|=186\) for the prepared flag family. Put

\[
U=\mathcal X\setminus\bigcup_{\alpha\in I_C}D_\alpha.
\tag{1}
\]

Its central part is the interior tube: in particular it retains the generic interior spokes but removes the six ring lines, their vertices, and the two endpoint vertices. The sheaf of vertical local classes vanishes on the generic fiber, so the extra generic-fiber portion of \(U\) causes no change in the calculation.

Use the rational sheaves

\[
0\longrightarrow\mathscr P_{\mathrm{vert}}
\longrightarrow\mathscr W_{\mathrm{vert}}
\xrightarrow{\operatorname{loc}}\mathscr C_{\mathrm{vert}}
\longrightarrow0
\tag{2}
\]

from [smoothing-zero-class.md](smoothing-zero-class.md). Their stalks are, respectively, local Cartier coefficient vectors, arbitrary central-component coefficient vectors, and their quotient. Write \(\mathscr C=\mathscr C_{\mathrm{vert}}\). Since \(\mathscr W_{\mathrm{vert}}\) is flasque,

\[
H^1(\mathcal X,\mathscr P_{\mathrm{vert}})
=\Gamma(\mathcal X,\mathscr C)\big/
\operatorname{loc}\mathbf Q^{6L+186}.
\tag{3}
\]

The [Cartier vanishing theorem](smoothing-cartier.md) injects this group into \(\operatorname{Pic}(X_\eta)_{\mathbf Q}/\mathbf QH\). Thus its nonvanishing would force extra generic Picard rank.

The additional assumption in this note is that the marked vertical relation sheaf on \(U\), including its generization maps, is that of the explicit toric core. A combinatorial identification of the central fiber or the assertion that individual transverse germs have zero charge does not establish this assumption. The comparison concerns marked local Cartier relations and their generization maps; compatible formal completions suffice. It does not identify the whole algebraic open family \(U\) with the standalone toric family. The distinction, and an actual quintic example, are proved in [flag-algebraization.md](flag-algebraization.md).

## Interior coefficient kernel

Both cores use a smooth complete six-ray fan \((v_i)\), with

\[
v_{i-1}+v_{i+1}=a_i v_i,
\qquad
p_j=(0,0,j),\qquad r_i=(v_i,0).
\]

Let \(H_i\) be the ring heights, and let \(h(p_j)=\lambda j^2+\mu j\), with \(\lambda>0\) and integral vertex heights. The original two cores use \(\lambda=1,\mu=0\). The positive collar uses \(\lambda=(L+1)/2,\mu=-(L+1)/2\). Define integral covectors \(w_i,\ell_i\) by

\[
\begin{aligned}
w_i(v_i)&=H_i,&w_i(v_{i+1})&=H_{i+1},\\
\ell_i(v_i)&=1,&\ell_i(v_{i+1})&=1.
\end{aligned}
\]

Set

\[
q_j=j(j+1),\qquad
g_{j,i}=w_i+\lambda q_j\ell_i.
\tag{4}
\]

The height function on the tetrahedron \((j,i)\) is

\[
h_{j,i}(x,z)=g_{j,i}(x)+(\lambda(2j+1)+\mu)z-\lambda q_j,
\]

so its vertical ray in the total toric lattice is

\[
n_{j,i}=(-g_{j,i},-(\lambda(2j+1)+\mu),1).
\tag{5}
\]

For the standard hexagon, \(H_i=1\), \(w_i=\ell_i=u_i\), and \(g_{j,i}=(1+q_j)u_i\). For the original alternative core, the ring heights are \((4,4,7,4,4,7)\), as in [flag-affine.md](flag-affine.md#compatible-collar). The actual positive collar instead uses ring heights \((L+1)(0,0,1,4,2,1)\); its extra perturbation at the exterior vertex \(A_2\) does not alter the core heights.

The actual interior lifting in [flag-cartier.md](flag-cartier.md#interior-cancellation) gives

\[
\mathbf Q^{6L}\twoheadrightarrow\Gamma(U,\mathscr C),
\qquad
K_T:=\ker\operatorname{loc}|_U
=\left\{a_{j,i}=\langle A,g_{j,i}\rangle+c_j:\
A\in\mathbf Q^2,\ c\in\mathbf Q^L\right\}.
\tag{6}
\]

In particular \(\dim K_T=L+2\). Formula (6) holds for the alternative core by the same local linear-functional criterion: the Cartier pair at an interior core vertex has one common \(A\) and two independent row constants, so the previously given row-by-row lifting applies without change.

For later use, let \(\eta_i\) be the primitive covector with \(\eta_i(v_i)=0\), \(\eta_i(v_{i+1})=1\). Then

\[
g_{j,i}-g_{j,i-1}=B_{j,i}\eta_i,
\qquad
B_{j,i}=H_{i-1}+H_{i+1}-a_iH_i+(2-a_i)\lambda q_j>0.
\tag{7}
\]

The four-ray relation at the interior spoke \(p_jr_i\) therefore evaluates on coefficients as

\[
\beta_{j,i}
=B_{j,i}(a_{j-1,i}-a_{j-1,i-1})
-B_{j-1,i}(a_{j,i}-a_{j,i-1}),
\qquad 1\le j<L.
\tag{8}
\]

Consequently, if all these spoke classes vanish, the difference of the two incident columns is a multiple of

\[
B_i=(B_{j,i})_{j=0}^{L-1}
\in\operatorname{span}_{\mathbf Q}(\mathbf1,q),
\qquad q=(q_j)_j.
\tag{9}
\]

This uses the nonzero bends in (7), rather than an unproved independence of local constraints.

## Exact attachment quotient

Define the group of global local-class sections supported outside the interior tube by

\[
\mathcal B_L
=\ker\bigl[\Gamma(\mathcal X,\mathscr C)
\longrightarrow\Gamma(U,\mathscr C)\bigr].
\tag{10}
\]

Then there is a canonical quotient description

\[
H^1(\mathcal X,\mathscr P_{\mathrm{vert}})
\cong
\frac{\mathcal B_L}
{\operatorname{loc}\mathbf Q^{I_C}+\operatorname{loc}K_T}.
\tag{11}
\]

Indeed, (6) lets one subtract a global tube coefficient array from any global section so that its restriction to \(U\) vanishes. A global vertical array preserves that vanishing precisely when its tube part lies in \(K_T\); its complement part is arbitrary. Applying this observation to (3) proves (11). No acyclicity or toricity of the complement is assumed.

The boundary scheme has a fixed number of strata, but its ambient local class groups do grow: the full link of the ring line \(e_i=\{r_i,r_{i+1}\}\) has the \(L\) core intervals and the three exterior intervals

\[
p_L-A_i-B_i-p_0.
\]

Thus \(L+3\) central components meet its generic point. The actual incidence table for \(A_i,B_i\) is recorded in [flag-affine.md](flag-affine.md#boundary-link).

Let \(P_i\subset\mathbf Q^L\oplus\mathbf Q^3\) be the actual Cartier-relation subspace at that generic point, and let

\[
E_i=\operatorname{pr}_{\mathbf Q^L}(P_i).
\]

The local complexity bound proved in [smoothing-chern.md](smoothing-chern.md#local-nonnegativity) gives

\[
\dim P_i\le3,\qquad
\mathbf1\in E_i,\qquad \dim E_i\le3.
\tag{12}
\]

One can apply that bound on a general transverse surface smoothing: every Cartier relation at the generic ring line restricts to the corresponding relation on the transverse three-dimensional total germ. The all-one relation comes from the parameter \(t\).

Put

\[
S_L=E_0+\cdots+E_5+\mathbf Qq
\subset\mathbf Q^L.
\tag{13}
\]

Because the six spaces \(E_i\) contain the same nonzero constant vector,

\[
\dim S_L\le1+6(3-1)+1=14.
\tag{14}
\]

There is a well-defined projection of each generic ring class to \(\mathbf Q^L/S_L\): take its tube coefficient column and discard its three complement coefficients. Changing the representative adds an element of \(E_i\), which disappears in this quotient.

For a section \(\gamma\in\mathcal B_L\), the resulting six projections agree. To see this, choose a coefficient representative of its stalk at \(r_i\). Its two tube columns restrict to the two neighboring generic ring classes. Since \(\gamma\) vanishes on every interior spoke, (8)–(9) show that these columns differ by a multiple of \(B_i\). That difference belongs to \(S_L\). Cycling through the six vertices proves the agreement. The argument uses actual generization maps; it does not require a toric chart at \(r_i\).

We have therefore obtained a canonical map

\[
\theta:\mathcal B_L\longrightarrow\mathbf Q^L/S_L.
\tag{15}
\]

It is surjective for a geometric reason. Given \(c\in\mathbf Q^L\), take the global vertical divisor with tube coefficients \(a_{j,i}=c_j\) and complement coefficients zero. Its array belongs to \(K_T\), so its local class is in \(\mathcal B_L\), and its image under \(\theta\) is \([c]\). Thus the whole quotient in (15) is already supplied by global vertical divisors and vanishes in (11).

## Reduced boundary map

Let \(\mathcal B_L^{\mathrm{red}}=\ker\theta\). Since each coordinate of \(g_{j,i}\), as a sequence in \(j\), lies in \(\operatorname{span}(\mathbf1,q)\subset S_L\), the preimage of this kernel in \(K_T\) is

\[
K_T^{\mathrm{red}}
=\{a_{j,i}=\langle A,g_{j,i}\rangle+c_j:
A\in\mathbf Q^2,\ c\in S_L\},
\qquad \dim K_T^{\mathrm{red}}\le16.
\tag{16}
\]

Complement divisors also map to \(\ker\theta\). Equation (11) now becomes the exact reduced attachment quotient

\[
\boxed{
H^1(\mathcal X,\mathscr P_{\mathrm{vert}})
\cong
\frac{\mathcal B_L^{\mathrm{red}}}
{\operatorname{loc}\mathbf Q^{I_C}
+\operatorname{loc}K_T^{\mathrm{red}}}.
}
\tag{17}
\]

The reduction also bounds the coefficient space remaining at each fixed boundary stratum.

* At a generic ring line, a reduced class has its tube column in \(S_L\). Its coefficient quotient is

    \[
    (S_L\oplus\mathbf Q^3)/P_i,
    \]

    of dimension at most \(\dim S_L+2\le16\), since \(P_i\) contains the all-one relation.

* At \(r_i\), its two tube columns belong to \(S_L\) and differ by a multiple of \(B_i\). Their coefficient space therefore has dimension at most \(\dim S_L+1\le15\), before adding the fixed number of complement coefficients and taking the actual Cartier quotient.

* At an additional noncoordinate point on a ring line, the same \(L+3\) components occur. The local relation subspace is contained in the generic one by generization, so a class supported only at that point has dimension at most \(\dim P_i\le3\). Such a point does not restore an \(L\)-dimensional coefficient space.

These statements do not bound the number of additional special points or determine their restrictions. The complete complement sheaf remains in \(\mathcal B_L^{\mathrm{red}}\). In particular, a bounded coefficient dimension at each fixed boundary stratum is not a claim that every term of an arbitrary global presentation is uniformly bounded.

## Toric ring improvement

Suppose additionally that every full ring germ is a marked toric extension of the core and \(L\ge3\). For fixed \(i\), the rays (5) span a three-dimensional subspace: their evaluations are the three independent sequences \(1,j,j^2\). The three additional boundary rays in that local cone lie in the same span. Therefore restriction of local linear functions to the \(L\) tube rays is injective and has image

\[
E_i=E:=\operatorname{span}_{\mathbf Q}(\mathbf1,(j)_j,(j^2)_j).
\tag{18}
\]

In particular \(\dim P_i=\dim E_i=3\) and \(S_L=E\). The reduced tube adjustment space in (16) then has dimension five, and each reduced generic ring class space has dimension

\[
\dim(E\oplus\mathbf Q^3)-\dim P_i=3.
\tag{19}
\]

This improvement requires actual marked toric extension data, including the smoothing orders. The strictly positive collar height and normal toric family constructed in [flag-collar-height.md](flag-collar-height.md) supply exactly such data around all six generic ring lines, for every \(L\). Thus the sharper local coefficient spaces (18)–(19) occur in an actual compatible collar model. Extending that model to the farther complement remains open, and the result does not assert that every hypothetical full smoothing uses its marked charts.

## Remaining question

For either displayed marked toric core, growing tube length contributes a common high-dimensional ring coefficient space, and global row-constant divisors cancel it exactly. The unknown quotient (17) depends on the actual relation spaces and their restrictions through the fixed exterior, charged loci, and boundary vertices. It can in principle vanish, or be nonzero even after the cancellation proved here.

Thus this calculation supplies neither a universal Picard-rank obstruction for the flag family nor a compatible global cancellation model. To obtain either, one must determine the remaining map in (17) for an actual extension, or show that every hypothetical low-charge smoothing has marked core data to which a further obstruction applies. Local zero charge alone currently provides neither conclusion.
