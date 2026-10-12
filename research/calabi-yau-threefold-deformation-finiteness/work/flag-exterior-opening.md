# Opening the exterior ac relation

## Result

The generic \(Tp\) fiber from [flag-nonbinomial-direction.md](flag-nonbinomial-direction.md) has an actual flat continuation that changes its persistent relation \(ac=0\). Its full first-order image at this relation, modulo coordinate changes, is
\[
\operatorname{im}\left(T^1_B(0)\longrightarrow(B/(a,c))_2\right)
=\operatorname{span}_{\mathbf C}\{u b_3,\ldots,u b_{20}\}.
\tag{1}
\]
Every direction on the right integrates simultaneously, with arbitrary coefficients, through the single replacement
\[
ac=u\sum_{j=3}^{20}\lambda_j b_j.
\tag{2}
\]
All companion equations are allowed in the calculation proving (1); keeping them fixed in (2) is an explicit compatible solution, not a restriction imposed on the tangent problem.

For example, \(ac=u(b_3+b_4)\) is a three-term equation that replaces six exterior coordinate planes by three irreducible quadric threefolds. This is a geometric change of the starting fiber, certified by the decrease in its number of components. It does not produce an integral fiber: the locus \(p\ne0\) is unchanged, and the equation \(pc=0\) persists.

## Starting ring

Normalize the nonzero parameter of the preceding \(Tp\) family to one. Write
\[
u=a_0,\quad a=a_1,\quad y=a_2,\quad c=a_7,
\quad v=b_0,\quad b=b_1,\quad x=b_2,\quad d=b_{22}.
\]
In particular, \(c\) in this note denotes \(a_7\), rather than the remote \(b\)-vertex used in the preceding obstruction proof. The preparation vertices are \(p,q\), and the final stellar vertex is \(T\).

The homogeneous ring \(B\) has the nine equations
\[
\begin{aligned}
ab&=up,&dp&=va,&Tx&=up,&Ty&=va,\\
uv&=Tp,&bd&=Tp,&uy&=ap,&vx&=p^2,&dx&=ap,
\end{aligned}
\tag{3}
\]
together with every other quadratic nonface of \(\Delta_{30}\). It is reduced and Cohen–Macaulay of dimension four, with degree \(198\), because these equations have the original squarefree Stanley–Reisner initial ideal. In particular, \(ac,pc\), and \(pb_j\) for \(3\le j\le20\) are still equations.

## Full first-order image

For a homogeneous first-order deformation, let \(\theta(ac)\in B_2\) be the correction to \(ac\). An ambient derivation changes this correction by an element of \((a,c)_2\). Evaluation therefore induces the map in (1). A nonzero value of this map is not an infinitesimal linear coordinate change.

The bounded exact calculation in [flag-exterior-opening-calculation.py](flag-exterior-opening-calculation.py) determines its entire image. The computation uses the residual grading of (3), with independent degree coordinates obtained by eliminating \(b,d,x,y,T\):
\[
\begin{aligned}
\deg b&=\deg u+\deg p-\deg a,\\
\deg d&=\deg v+\deg a-\deg p,\\
\deg T&=\deg u+\deg v-\deg p,\\
\deg x&=2\deg p-\deg v,\\
\deg y&=\deg a+\deg p-\deg u.
\end{aligned}
\tag{4}
\]
There are \(211\) standard quadratic monomials in \(B/(a,c)\), distributed over \(210\) possible characters for a correction to \(ac\). For each character the calculation includes every quadratic correction to every defining equation having that character. None of the systems has more than five unknown coefficients.

The linear conditions are obtained from all shared-factor syzygies of the monic Gröbner basis (3), together with the unchanged monomial generators. Relatively prime leading pairs contribute Koszul relations, whose images already vanish in \(B\). Exact row reduction over \(\mathbf Q\) leaves precisely the eighteen images in (1). Each surviving image has a lift changing only \(ac\).

This character decomposition does not require a deformation to preserve the grading: any degree-zero tangent vector is a sum of these characters, and the list exhausts every possible nonzero image in \((B/(a,c))_2\). The calculation consequently treats all homogeneous first-order companions, rather than one selected coefficient format. It computes the image of one relation, not the full deformation hull.

## Exact integration

Put
\[
\ell=\sum_{j=3}^{20}\lambda_j b_j.
\]
Keep (3) and every other original equation, replacing only \(ac\) by \(ac-u\ell\). The resulting family is flat over \(\mathbf C[\lambda_3,\ldots,\lambda_{20}]\).

For a leading order, assign weights
\[
\begin{array}{c|cccccccccc}
\text{variable}&a&c&u&v&b&d&x&y&p&T\\\hline
\text{weight}&4&4&2&2&3&6&3&6&1&1
\end{array}
\]
and weight one to every remaining vertex. All ten changed equations have their original quadratic nonfaces as leading monomials.

The new shared-factor reductions are elementary. A relation involving \(ab-up\) leaves terms divisible by \(pc\) or by \(b\ell\), both zero. A relation involving \(dp-va\) can introduce \(uv\ell=Tp\ell\), which vanishes through \(T\ell=0\). The corrections \(uy=ap\) and \(dx=ap\) can introduce \(up\ell\), which vanishes through \(p\ell=0\). Every coefficient of \(\ell\) is far enough from \(b_1,b_{22}\) and the preparation vertices that these annihilating monomial equations remain unchanged.

The script checks the complete finite criterion over the polynomial parameter ring, retaining the parameter monomials exactly: all \(309\) shared-factor pairs involving one of the ten changed equations have zero remainder. The unchanged pairs are monomial, and relatively prime leading pairs satisfy the product criterion. Hence the equations form a monic Gröbner basis with initial ideal \(I_{\Delta_{30}}\).

The original standard monomials therefore give a free basis over the parameter ring. This proves simultaneous integration to all orders. Every fiber is reduced, Cohen–Macaulay, pure of projective dimension three, and of degree \(198\).

## Component merger

Let
\[
S=\{j\in\{3,\ldots,20\}:\lambda_j\ne0\},
\]
and let \(E(S)\) be the set of edges \(\{b_k,b_{k+1}\}\) of the \(b\)-cycle incident to a vertex in \(S\). Thus \(2\le k\le20\) for these edges. Set all coefficients outside \(S\) to zero.

For each edge in \(E(S)\), two coordinate components of the starting fiber are
\[
\mathbf P^3_{u,a,b_k,b_{k+1}},\qquad
\mathbf P^3_{u,c,b_k,b_{k+1}}.
\tag{5}
\]
Their replacement is
\[
Q_k\subset\mathbf P^4_{u,a,c,b_k,b_{k+1}},
\qquad
ac=u(\lambda_k b_k+\lambda_{k+1}b_{k+1}).
\tag{6}
\]
Restricting the full ideal to this coordinate space leaves precisely the displayed equation. Its right-hand linear form is nonzero, so \(Q_k\) is a rank-four quadric: an irreducible threefold of degree two with one ordinary double point.

These are exactly the changed components. To see this without assuming a decomposition of the remaining large core, invert an active vertex \(b_j\), with \(3\le j\le20\), in the starting ring. The unchanged nonfaces force \(p,T,v,b,d,q\) to vanish. Equations (3) then reduce to the original Stanley–Reisner equations in this localization. Thus every starting component on which both \(u\) and an active \(b_j\) are nonzero is one of the untouched coordinate facets in (5). The preparation subdivisions and the final stellar subdivision do not alter these facets.

Every other starting component has \(u\ell=0\) identically, so it remains a component of the new fiber. The \(2|E(S)|\) planes in (5) have total degree \(2|E(S)|\), equal to the total degree of the \(|E(S)|\) quadrics in (6). All listed components are three-dimensional and distinct. Reducedness, purity, and conservation of degree therefore exclude any additional component. The number of irreducible components drops by exactly
\[
|E(S)|.
\tag{7}
\]

For \(\ell=b_3+b_4\), the active edges are \((b_2,b_3),(b_3,b_4),(b_4,b_5)\). Six planes become three quadrics. For all eighteen coefficients nonzero, the active edges run from \((b_2,b_3)\) through \((b_{20},b_{21})\); thirty-eight planes become nineteen quadrics.

Combining this with the starting decomposition in [flag-tp-component.md](flag-tp-component.md), the first example has \(180\) planes, three rank-four quadrics, the unchanged rank-three quadric, and the unchanged degree-ten component: \(185\) irreducible components in total. Full support leaves \(148\) planes, nineteen rank-four quadrics, and those same two unchanged components: \(169\) components in total.

## Boundary

The equations \(pc=0\) and \(pb_j=0\) remain unchanged. Consequently every new term vanishes after inverting \(p\), and the whole family has the same localization on \(p\ne0\). In particular it does not change the dense \(ap\ne0\) locus of the degree-ten component identified in [flag-tp-component.md](flag-tp-component.md). The component merger in (6) occurs among exterior attachments on \(p=0\).

Both \(p\) and \(c\) remain nonzero degree-one classes, while \(pc=0\). Since the fibers are reduced and their homogeneous ideals are saturated, they remain reducible projective schemes. The new family therefore escapes the former restriction \(ac=0\), but supplies neither an integral fiber nor a smoothing. No obstruction to further deformations of these new fibers is asserted.
