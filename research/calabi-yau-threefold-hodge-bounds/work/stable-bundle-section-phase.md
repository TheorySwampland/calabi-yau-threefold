# Stable-bundle section phase

Research date: 2026-10-14. These new deductions are pending independent mathematical review. This note continues the actual $(3,46)$ source in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md). It determines the five-curve host wall of its opposite determinant phase and the exact nef cone of the resulting section phase. It does not classify the entire rank-three flop graph.

## Source and five-curve wall

Let $A=B=\mathbf P^2$. On $A$ fix the general globally generated rank-two bundle

\[
0\longrightarrow\mathcal O_A(-1)
\longrightarrow\mathcal O_A\oplus\mathcal O_A(1)^{\oplus2}
\longrightarrow E\longrightarrow0,
\qquad c_1(E)=3A,\quad c_2(E)=4A^2.
\tag{1}
\]

Put

\[
N=\mathbf P_B(\mathcal O_B(1)\oplus\mathcal O_B(2))
\simeq\operatorname{Bl}_p\mathbf P^3,
\qquad \xi=\mathcal O_N(1),\qquad H=\xi-B.
\]

The exceptional plane of $N\to\mathbf P^3$ has class $H-B$, and $\xi=2H-(H-B)=H+B$. The actually reached opposite incidence phase is

\[
C=Z(\mathcal O_N(\xi)\boxtimes E)\subset N\times A,
\qquad (h^{1,1},h^{2,1})(C)=(3,46).
\tag{2}
\]

Use quotient fiber coordinates $u,v$ on $N$ so that the section in (2) is

\[
uL(b,a)+vQ(b,a),
\]

where $L$ is linear and $Q$ quadratic in $b\in B$, with values in $E_a$. The blowdown coordinates are

\[
[z_0:z_1:z_2:z_3]=[u:vb_0:vb_1:vb_2].
\]

Multiplication by $v$ gives the image equations

\[
z_0L(z_1,z_2,z_3;a)+Q(z_1,z_2,z_3;a)=0.
\tag{3}
\]

Thus the target $W\subset\mathbf P^3\times A$ is the zero scheme of a section of $E(2H)$ vanishing on $\{p\}\times A$.

The intersection with the exceptional plane is the smooth surface

\[
D=(H-B)|_C
=Z(\mathcal O_B(1)\boxtimes E)\subset B\times A.
\tag{4}
\]

The three coefficients of $L$ define a general map $\mathcal O_A^3\to E$. Its rank-one locus has class

\[
c_1(E)^2-c_2(E)=5A^2.
\tag{5}
\]

Global generation makes the coefficient family transverse to the determinantal strata. Consequently the locus in (5) consists of five reduced points and the rank-zero locus is empty. Away from these points the kernel is a line and $D\to A$ is an isomorphism; above them the kernel is a plane and the fiber is $\mathbf P^1$. The usual local matrix model identifies

\[
D\simeq\operatorname{Bl}_{5\text{ points}}A.
\tag{6}
\]

Adjunction gives $K_D=-B|_D$. Each exceptional curve $\Gamma_i$ has degree $(H,B,A)=(0,1,0)$. Its normal sequence in $C$ has both successive line bundles equal to $\mathcal O_{\mathbf P^1}(-1)$, so

\[
N_{\Gamma_i/C}\simeq\mathcal O(-1)^{\oplus2}.
\]

The map $C\to W$ is an isomorphism away from these five curves. Locally at a rank-one point of $L$, one equation eliminates a linear coordinate transverse to $p$; the other has quadratic part

\[
\alpha z_1+\beta z_2+q(z_1,z_2),
\]

where $\alpha,\beta$ are independent local coordinates on $A$. This quadratic form is nondegenerate. Hence $W$ has precisely five ordinary double points and $C\to W$ is their projective small resolution, supported by $\langle H,A\rangle$.

Allowing the omitted $z_0^2$ coefficient in (3) varies through the full section space of $E(2H)$. Global generation gives a smooth general zero scheme. This is a five-node contraction of exceptional rank one, so its smoothing has Hodge pair

\[
(2,50).
\tag{7}
\]

The further geometry of that rank-two smoothing, and the degree-four contraction of $C$, are treated in [stable-quartic-cover-closure.md](stable-quartic-cover-closure.md).

## Regular section after the flop

Flop all five curves and write $R$ for the resulting smooth projective threefold. Their numerical classes are proportional, and the projective flop exists over $W$. The strict transform $S_0$ of $D$ blows down its five exceptional curves, hence

\[
S_0\simeq A,\qquad S_0=H-B,
\qquad S_0|_{S_0}=-3A,\qquad H|_{S_0}=0.
\tag{8}
\]

The projection $R\to A$ is a genus-one fibration with regular section $S_0$. Its generic fiber is an intersection of two quadrics in $\mathbf P^3$ through $p$ and has $H$-degree four. Put

\[
J=S_0+3A=H-B+3A.
\tag{9}
\]

The classes $H,A$ remain nef because they descend to the common five-node target. The class $J$ is nef: it restricts to zero on $S_0$, and on any irreducible curve outside $S_0$ both the effective Cartier divisor $S_0$ and the nef class $A$ have nonnegative degree. In particular this argument does not assume that $|J|$ itself is base-point-free. Intersection calculation gives $J^3=9$, so nef-and-big base-point-freeness applies to a sufficiently divisible multiple.

Three actual curve types give the reverse inclusion for the nef cone:

| Curve on $R$ | $H$ | $A$ | $J$ |
| --- | --- | --- | --- |
| A curve of the reverse five-curve flop | 0 | 0 | 1 |
| A line in $S_0\simeq\mathbf P^2$ | 0 | 1 | 0 |
| Residual component at a bicubic-incidence node | 3 | 0 | 0 |

For the last row, use any of the 38 determinant fibers already established for (2). The fiber over $A$ is an elliptic quartic containing a line through $p$, with residual twisted cubic for general coefficients. The ruling line has $(H,S_0,A)=(1,1,0)$, while the full fiber has $(4,1,0)$; the residual curve therefore has $(3,0,0)$. These fibers avoid the five flopped fibers by generality. Alternatively any irreducible component of this residual effective cycle with positive $H$-degree provides the required dual ray. Thus

\[
\boxed{\operatorname{Nef}(R)=\langle H,A,J\rangle_{\mathbf R_{\geq0}}.}
\tag{10}
\]

The following elementary intersection data also distinguish this phase from $C$. In the transported basis $(H,B,A)$,

\[
c_2(C)=(40,36,36),\qquad c_2(R)=(40,46,36).
\tag{11}
\]

Indeed $c_2(C)=c_2(N)-\xi^2+3\xi A-A^2$, and the five flops add $2\cdot5$ to the pairing with $B$. The classes $H,B,A$ are an integral basis: in the 38-node bicubic transition, integral Mayer–Vietoris identifies the kernel of exceptional degrees with $\mathbf ZB\oplus\mathbf ZA$, and an exceptional curve of $H$-degree one splits the remaining rank-one quotient. Thus the contents in (11) are four and two, respectively. Hence $C$ and $R$ have different smooth deformation-class labels; no identification is made from their equal Hodge pairs.

## Weierstrass wall

For general coefficients the fibration $R\to A$ has no reducible fiber in codimension one. At any fixed $a\in A$, evaluation of the coefficients surjects onto the space of ordered pairs of quadrics through $p$, which has dimension 18. A reducible quartic complete-intersection curve contains a line or conic. The corresponding incidence dimensions for a line through $p$, a line away from $p$, a conic through $p$, and a conic away from $p$ are respectively

\[
2+2\cdot7=16,\qquad4+2\cdot6=16,
\qquad6+2\cdot5=16,\qquad8+2\cdot4=16.
\tag{12}
\]

The locus is therefore of codimension at least two. Loci with a surface component have higher codimension. General coefficients meet the reducible locus only over finitely many points of $A$, and the five flops affect only five further fiber presentations. This is the same geometric argument used for the earlier split and tangent section phases, now applied to (2).

The relative morphism defined by $|3S_0|$, with an ample base twist for an absolute linear system, is the Weierstrass morphism. Its existence and its description as contracting the fiber components disjoint from the section are the input of [Cattaneo, Proposition 2.4 and Remark 2.5](https://arxiv.org/pdf/1307.7997), already applied in [del-pezzo-section-flop.md](del-pezzo-section-flop.md) and [mixed-tangent-split-closure.md](mixed-tangent-split-closure.md). By (12) it contracts curves only. Its supporting face is exactly $\langle A,J\rangle$.

The target is a normal Gorenstein terminal Weierstrass threefold over $A$ with equation

\[
y^2z=x^3+f_{12}xz^2+g_{18}z^3.
\tag{13}
\]

Varying the full coefficient spaces $H^0(\mathcal O_A(12))$ and $H^0(\mathcal O_A(18))$ gives a projective smoothing to the previously established plane-Weierstrass deformation class

\[
\boxed{(h^{1,1},h^{2,1})=(2,272).}
\tag{14}
\]

No ordinary-node assertion or count for this Weierstrass target is needed or made here. The Hodge difference by itself does not establish the number or type of its singularities.

The third facet $\langle H,J\rangle$ contracts $S_0$ and is divisorial. The other small facet $\langle H,A\rangle$ is the five-node return contraction to $W$. The nef edges $H,J$ also contract $S_0$, and $A$ is fiber-type. Consequently the two displayed facets exhaust the small faces of $R$.

## Inversion and scope

Fiber inversion with origin $S_0$ induces a birational involution $\iota$ of $R$ over the inversion automorphism of its Weierstrass model. It fixes $A,S_0$, hence $J$. Since $H$ has degree four on the generic elliptic fiber,

\[
\iota^*H+H\equiv8S_0\pmod{\mathbf ZA}.
\]

There are no additional vertical divisor classes because there are no reducible codimension-one fibers. Restriction to $S_0$, using (8), determines the vertical term and gives

\[
\boxed{\iota^*H=8S_0+24A-H=8J-H.}
\tag{15}
\]

This class has negative degree on the entire exceptional ray of the Weierstrass morphism, while $H$ has positive degree there. The induced birational map is therefore its projective flop followed by an isomorphism back to the same abstract $R$. The two neighboring marked chambers are $\langle H,A,J\rangle$ and $\langle8J-H,A,J\rangle$.

Thus the complete small-wall list for this phase is

| Small wall of $R$ | Flop | Smooth successor |
| --- | --- | --- |
| $\langle H,A\rangle$ | Return to $C$ | $Z(E(2H))$, with Hodge pair $(2,50)$ |
| $\langle A,J\rangle$ | $R$ itself, by inversion | Plane Weierstrass, with Hodge pair $(2,272)$ |

The original complete-intersection family is locally complete by the accepted source calculation in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md). Full-germ deformation of the determinant flop and then of the five-curve flop carries this completeness to the constructed family of $R$. The standard small-successor transport therefore extends its direct first-successor list to the whole smooth deformation class of $R$. Allowing additional flops first can return to $C$, whose other exits must be included separately.

The plane-Weierstrass endpoint retains its already established whole-class terminality under small contractions and projective flops; see [weierstrass-plane-terminal.md](weierstrass-plane-terminal.md). **The full rank-three graph containing $C$ is not closed by this note.** Its opposite quartic-incidence phase and any further models belong to the separate continuing calculation. The present batch is frozen at the exact section-phase cone, its two small walls, and the actual smoothing identifications above.
