# A Jacobian model with a projective section flop

Author: Lacia. Date: 2026-10-28. Status: a concrete geometric existence argument with primary deformation and compactified-Jacobian interfaces, awaiting independent mathematical review. The full Hecke ideal-kernel equivalence is a separate input identified below; the fibration alone is not declared an eligible ideal kernel.

## Result

There is a smooth projective family of genus-two curves

\[
\rho:\mathscr C\longrightarrow B=\mathbf P^1
\tag{M1}
\]

whose only singular fibers are twenty integral curves with one ordinary node, and which has a section in its relative smooth locus. Its fine relative compactified Jacobians

\[
J^d=\overline{\operatorname{Pic}}^{,d}(\mathscr C/B)
\tag{M2}
\]

are smooth projective strict Calabi–Yau threefolds. Their general fibers carry their principal theta polarizations. The zero section \(s_0:B\to J^0\) has

\[
N_{s_0/J^0}\simeq\mathcal O_B(-1)^{\oplus2},
\tag{M3}
\]

and its standard flop exists between smooth projective threefolds. In particular, projectivity of the flop is established through a second global morphism from the common blowup; it is not inferred merely from the local normal bundle.

The starting double-cover construction is [Donagi–Gao–Schulz, *Abelian fibrations, string junctions, and flux/geometry duality*, §4.1 and Appendix I](https://arxiv.org/pdf/0810.5195#page=38). The compactification and section-flop arguments below use precise additional inputs. In particular, rationality or \(\chi(\mathcal O_{\mathscr C})=1\) alone would not establish (M2)–(M3).

## The actual genus-two family

Let \(Q=\mathbf P^1_a\times\mathbf P^1_b\), and choose a general smooth divisor

\[
R\in|\mathcal O_Q(6,2)|.
\]

Take the finite double cover \(h:\mathscr C\to Q\) defined by the square root of its equation, using the line bundle \(\mathcal O_Q(3,1)\), and put \(\rho=\operatorname{pr}_b h\). The total surface \(\mathscr C\) is smooth and projective. Generality can be chosen so both projections of \(R\) have only simple ramification, with distinct branch values.

The curve \(R\) has genus five. The degree-six projection \(R\to\mathbf P^1_b\) consequently has

\[
2g(R)-2+2\cdot6=20
\tag{M4}
\]

simple ramification points. At such a value, the double cover of \(\mathbf P^1_a\) has one double branch point and four distinct simple branch points. Locally its equation is \(uv=t\); the special fiber is integral, with one ordinary node and elliptic normalization. Every other fiber is smooth of genus two. No reducible or multiple curve fiber is inserted.

A section exists for this same family. The degree-two projection \(R\to\mathbf P^1_a\) has twelve simple branch points. At one of them, say \(a_0\), the branch divisor on \(\{a_0\}\times\mathbf P^1_b\) is twice one point. The inverse image of that ruling in \(\mathscr C\) splits into two rational components, each mapping isomorphically to \(B\). Choose one as \(\sigma\). Since \(\rho\sigma=\operatorname{id}_B\) and \(\mathscr C\) is smooth, the differential of \(\rho\) is surjective along \(\sigma\); thus it is a section of the relative smooth locus. No assertion about the complete list of sections is needed.

Finite-cover pushforward gives the exact bundle calculation

\[
h_*\mathcal O_{\mathscr C}
=\mathcal O_Q\oplus\mathcal O_Q(-3,-1),
\qquad
R^1\rho_*\mathcal O_{\mathscr C}
=H^1(\mathbf P^1_a,\mathcal O(-3))\otimes\mathcal O_B(-1)
=\mathcal O_B(-1)^{\oplus2}.
\tag{M5}
\]

Equivalently, the Hodge bundle is

\[
\rho_*\omega_{\mathscr C/B}=\mathcal O_B(1)^{\oplus2}.
\tag{M6}
\]

These identities use the actual branch line bundle, not an Euler-characteristic substitute.

## Projectivity, smoothness and the strict Calabi–Yau property

The compactified Jacobian parametrizes rank-one torsion-free sheaves on the integral fibers of (M1). The section \(\sigma\) permits rigidification of the universal sheaf along the relative smooth locus, and tensoring by \(\mathcal O_{\mathscr C}(d\sigma)\) identifies the degree components. Thus they are fine and mutually isomorphic over \(B\).

Projectivity and the locally complete intersection property are supplied by [Arinkin, *Cohomology of line bundles on compactified Jacobians*, §4, Theorem 8](https://arxiv.org/pdf/0705.0190v2#page=6), recording the Altman–Iarrobino–Kleiman construction. For smoothness in this particular one-parameter family, use [Perutz, *Lagrangian matching invariants for fibred four-manifolds I*, §3.3](https://arxiv.org/pdf/math/0606061v2): the compactified Picard total space of a transverse one-node degeneration is smooth. Its local form along the boundary is a nodal smoothing times the elliptic normalization parameter. This applies at each of the twenty singular fibers; the relative Picard scheme is smooth elsewhere.

The compactified-Jacobian cohomology and dualizing formulas, including their family form, are [Arinkin, Theorem B(ii), the following family remark, and Corollary 9](https://arxiv.org/pdf/0705.0190v2). If \(f:J^0\to B\), they give

\[
R^if_*\mathcal O_{J^0}
\simeq\bigwedge^i R^1\rho_*\mathcal O_{\mathscr C},
\qquad
\omega_{J^0/B}
\simeq f^*\det(R^1\rho_*\mathcal O_{\mathscr C})^{-1}.
\tag{M7}
\]

Consequently

\[
\begin{gathered}
R^0f_*\mathcal O=\mathcal O_B,\quad
R^1f_*\mathcal O=\mathcal O_B(-1)^{\oplus2},\quad
R^2f_*\mathcal O=\mathcal O_B(-2),\\
\omega_{J^0}=f^*(\omega_B\otimes\mathcal O_B(2))
\simeq\mathcal O_{J^0},\qquad
H^1(J^0,\mathcal O)=H^2(J^0,\mathcal O)=0.
\end{gathered}
\tag{M8}
\]

The last vanishings follow directly from Leray over \(\mathbf P^1\). This proves the strict Calabi–Yau statement, including the singular compactified fibers.

The Abel curve in \(J^1\), given by \(p\mapsto I_p^\vee\), supplies the relative theta divisor; translating by \(\sigma\) gives one on \(J^0\). Perutz's §3.3 records its relative ampleness. On a smooth genus-two fiber it is the usual principal polarization. The chosen zero section always lies in the relative line-bundle locus, which is smooth over \(B\). Its normal bundle is the relative Lie algebra

\[
s_0^*T_{J^0/B}=R^1\rho_*\mathcal O_{\mathscr C}.
\tag{M9}
\]

Equation (M5) proves (M3). In particular, the zero section avoids the singular locus of every compactified Jacobian fiber.

## The common blowup is an actual relative Hilbert scheme

Set

\[
W=\operatorname{Hilb}^2(\mathscr C/B).
\tag{M10}
\]

This is projective. It is smooth by [Perutz, Proposition 3.7](https://arxiv.org/pdf/math/0606061v2), which proves smoothness of the relative Hilbert scheme at an elementary nodal smoothing. Its Abel map goes to \(J^2\). The precise genus-two identification is [Perutz, §3.4.2](https://arxiv.org/pdf/math/0606061v2): the relative Abel map is the blowup of the compactified Picard family along the canonical section, also at a nonseparating-node fiber. That section is in the smooth locus.

The special-fiber description is consistent with the full Brill–Noether calculation. A rank-one torsion-free sheaf \(A\) of degree two on an integral Gorenstein genus-two curve has \(\chi(A)=1\). By duality, \(h^1(A)\ne0\) precisely when there is a nonzero map \(A\to\omega_C\). Equal degree makes such a map an isomorphism, so only \(A=\omega_C\) has \(h^0=2\). All other Abel fibers are single points; the canonical sheaf gives \(\mathbf P H^0(\omega_C)\).

Tensoring \(J^2\) by \(\omega_{\mathscr C/B}^{-1}\) identifies that canonical section with the zero section of \(J^0\). Thus the global algebraic Abel morphism is

\[
a:W\simeq\operatorname{Bl}_{s_0(B)}J^0\longrightarrow J^0.
\tag{M11}
\]

The local blowup identifications agree with the global Abel morphism, so they glue. Its exceptional divisor and normal bundle are

\[
E=\mathbf P_B(\mathcal O_B(-1)^{\oplus2})
\simeq\mathbf P^1_a\times B,
\qquad
\mathcal O_E(E)=\mathcal O_E(-1,-1),
\qquad K_W=E.
\tag{M12}
\]

The \(\mathbf P^1_a\)-coordinate is the canonical pencil, or equivalently the hyperelliptic parameter on each curve fiber.

## A projective contraction of the other ruling

The hyperelliptic morphism \(\mathscr C\to\mathbf P^1_a\), together with Hilbert–Chow, induces a global algebraic morphism

\[
r:W\longrightarrow\operatorname{Sym}^2\mathbf P^1_a\simeq\mathbf P^2.
\tag{M13}
\]

One can form this using the ordinary Hilbert–Chow map of the smooth surface \(\mathscr C\), restricted to its relative Hilbert scheme, so length-two subschemes at nodes are included.

On the exceptional divisor, the canonical divisor over \((a,b)\) is the hyperelliptic fiber over \(a\). Its image cycle is \(2[a]\). Therefore

\[
r|_E:\mathbf P^1_a\times B\longrightarrow\mathbf P^2,
\qquad (a,b)\longmapsto2[a].
\tag{M14}
\]

It contracts exactly the \(B\)-ruling on \(E\), while \(a\) contracts the other ruling.

Apply the relative cone and contraction theorem to \(W/\mathbf P^2\). A curve with negative \(K_W=E\)-degree must lie in \(E\). Among curves in \(E\) contracted by \(r\), all are members of the single \(B\)-ruling and are numerically proportional. Thus the only negative extremal ray over \(\mathbf P^2\) is generated by this ruling. Its contraction

\[
a^-:W\longrightarrow J^-
\tag{M15}
\]

is projective over \(\mathbf P^2\) and contracts exactly \(E\) along that ruling. It is the blowup of a smooth curve in a smooth threefold: the relevant primary criterion is [Ando, *On extremal rays of the higher dimensional varieties*, Theorem 2.3](https://www.math.s.chiba-u.ac.jp/~ando/2EXT.pdf), for an equidimensional divisorial contraction onto a codimension-two center. Its hypotheses hold because \(E\to\mathbf P^1_a\) is a \(\mathbf P^1\)-bundle and there are no other contracted curves.

The variety \(J^-\) is therefore smooth and projective. Equations (M11)–(M15) exchange the two rulings of \(E\), giving the standard flop of \(s_0\). The canonical blowup formula makes \(K_{J^-}\) trivial, and invariance of \(H^i(\mathcal O)\) under these smooth blowups makes it strict Calabi–Yau as well.

For completeness, a common projective small-contraction target can also be constructed. Take ample divisors \(A_+\) on \(J^0\) and \(A_-\) on \(J^-\), and let \(d_+,d_->0\) be their degrees on the two flopping curves. Then

\[
D_W=d_-a^*A_++d_+(a^-)^*A_-+d_+d_-E
\tag{M16}
\]

has degree zero on both rulings of \(E\). It descends to nef big divisors on both smooth threefolds, and it is strictly positive on every curve outside the respective flopping curve: its expression in (M16) has positive ample-pullback contributions there and a nonnegative intersection with the effective \(E\). The Calabi–Yau basepoint-free theorem gives a common projective target, contracting precisely those curves. This also verifies projectivity in the contraction formulation of the flop.

## The exact interface with the ideal-kernel construction

The geometry above supplies the abelian fibration and the projective horizontal section flop. To obtain the actual eligible incidence, use

\[
X=J^0,\qquad Y=J^1,
\qquad
\mathcal Z=\{F\subset G:\operatorname{length}(G/F)=1\},
\tag{M17}
\]

where \(F,G\) are rank-one torsion-free sheaves of degrees zero and one on the same curve fiber. This is the relative length-one Quot scheme of the universal \(G\). Its closed immersion into \(X\times_B Y\), its full nodal flatness, and the identification of its ideal kernel with an equivalence must be established; they do not follow merely from the existence of (M2).

The needed uniqueness of the Hecke arrow has an explicit check at the one-node fibers. Write \(\nu:A\to C\) for the elliptic normalization, with preimages \(p,q\) of the node. A nonlocally free degree-zero sheaf is \(F=\nu_*U\), \(\deg U=-1\); a nonlocally free degree-one sheaf is \(G=\nu_*V\), \(\deg V=0\). The four cases are:

| Type of \(F,G\) | Bundle on \(A\) computing, or containing, \(\operatorname{Hom}(F,G)\) | Degree |
| --- | --- | --- |
| Both locally free | \(\nu^*(G\otimes F^{-1})\), with the gluing condition imposed | \(1\) |
| \(F\) locally free, \(G=\nu_*V\) | \(V\otimes\nu^*F^{-1}\) | \(0\) |
| \(F=\nu_*U\), \(G\) locally free | \(U^{-1}\otimes\nu^*G(-p-q)\) | \(0\) |
| Both nonlocally free | \(V\otimes U^{-1}\) | \(1\) |

The third row uses finite duality and the conductor \(\mathcal O_A(-p-q)\). Every row has at most one global section. Hence an existing Hecke arrow is unique up to scalar, including when both sheaves are nonlocally free.

For a nonlocally free \(G\), its length-one quotient curve is an elliptic component together with a ruling \(\mathbf P^1\), attached at two distinct points. The ends correspond to \(\nu_*V(-p)\) and \(\nu_*V(-q)\); they are distinct because \(p\ne q\) on the elliptic curve. For locally free \(G\), the quotient curve is \(C\) itself. In both cases the nodes map to the nonlocally free locus of the compactified Jacobian. Thus, once the actual family (M17) is established, its node locus misses the zero section, which lies in the relative line-bundle locus by (M9).

The categorical primary input available for the remaining identification is [Arinkin, *Autoduality of compactified Jacobians for curves with plane singularities*, Theorems A and C, and the family remark following Theorem C](https://arxiv.org/pdf/1001.3868v2#page=3). It constructs a flat Cohen–Macaulay Poincaré family and its Fourier–Mukai equivalence over integral planar curve families. It does not state that an arbitrary theta incidence ideal on the full product is that equivalence kernel; the actual Hecke ideal, its twists, and its extension off the fiber product must be compared explicitly.

Accordingly, this note establishes the concrete smooth projective strict Calabi–Yau model, principal theta geometry, normal bundle, and projective section flop, and isolates exact verified inputs for the full kernel construction. Eligibility after the flop additionally requires the full convolution and nodal-tail argument; it is not inferred from the geometric model alone.
