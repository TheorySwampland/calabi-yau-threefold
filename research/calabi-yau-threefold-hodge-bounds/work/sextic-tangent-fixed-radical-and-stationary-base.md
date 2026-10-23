# A fixed radical for sextic tangents and a stationary base quotient

Date: 2026-10-23. Status: a new refinement of the varying-parameter argument and a module calculation in the existing length-five cDV pattern, pending independent mathematical review. The refinement gives a precise sufficient condition for a common linear factor. The local calculation shows that the required motion is not automatic. No Artin tangent is assumed to lift to the full section ring.

## The fixed radical

Retain the full normal section-ring, exact cubic quotient, and residual-position hypotheses of [sextic tangent generation](square-zero-base-sextic-tangent-generation.md). Put

$$
V_1=R_1,\qquad r=\dim V_1\ge7,
\qquad C=R_3/(R_1R_2)\simeq H^0(B,3A).
\tag{1}
$$

Assume that a general mixed parameter reduction

$$
Q_{S,\eta}=R/(S,\eta),
\qquad S\in\operatorname{Gr}(3,V_1),\quad \deg\eta=2,
\tag{2}
$$

satisfies $h\le2$, in the notation

$$
U_{S,\eta}=(\operatorname{ann}_{Q_{S,\eta}}Q_{S,\eta,1})_2,
\qquad
h=\dim(U_{S,\eta}\cap Q_{S,\eta,1}^2).
$$

The primitive cubic quotient of every such reduction is canonically $C$: quotienting by $S$ and $\eta$ changes degree three only by elements of $R_1R_2$. Let

$$
C_0(S,\eta)\subset C
\tag{3}
$$

be the image of $(\operatorname{ann}_{Q_{S,\eta}}Q_{S,\eta,1})_3$. Then $\dim C/C_0=h$.

A sextic-supported class $\varphi\in K_{-5}$ determines a symmetric linear-value map

$$
T_\varphi:\operatorname{Sym}^2C\longrightarrow V_1.
\tag{4}
$$

Here the identification of the minimal sextic relation space with $\operatorname{Sym}^2C$ is by its leading products of primitive cubic generators, as in the [sextic relation calculation](sextic-relation-count-and-single-base-tangent.md). The map is independent of changes by lower relations because $\varphi$ vanishes on all relations of degree at most five.

To make the parameter independence explicit, choose a minimal weighted polynomial presentation, with cubic variables representing a basis of $C$, and project degree-six polynomials onto their pure products of two cubic variables. Every polynomial multiple of a relation of degree at most five contains a variable of weight one or two: a relation linear in a cubic variable is excluded by minimality. Thus this projection descends to the minimal sextic relation space. It is an isomorphism on a mixed Artin reduction by the dual Koszul pairing with the cycles $z_i[z_j]$. Eliminating linear and quadratic parameters does not change the pure cubic-product part. This gives one identification with $\operatorname{Sym}^2C$ valid across all parameter triples.

Define the radical by

$$
\operatorname{Rad}(T_\varphi)
=\{c\in C:T_\varphi(c,c')=0\text{ for every }c'\in C\}.
$$

For every general parameter pair,

$$
\boxed{C_0(S,\eta)\subseteq\operatorname{Rad}(T_\varphi).}
\tag{5}
$$

This holds in the original $V_1$, not merely after projection to $V_1/S$.

To prove it, let $W=\operatorname{im}T_\varphi$. The established $h\le2$ image-rank argument gives $\dim W\le3$. The Artin factorization gives

$$
T_\varphi(C_0(S,\eta),C)\subseteq S.
\tag{6}
$$

Since $r\ge7$, a general three-plane $S$ is disjoint from the fixed space $W$. The left side of (6) also lies in $W$, so it is zero. On an open parameter set where $h$ is constant, the subspaces $C_0(S,\eta)$ form the image of an algebraic vector-bundle map, hence define an algebraic Grassmannian map. Containment in the fixed radical is closed. Its validity on the dense open set with $S\cap W=0$ therefore extends across that general parameter set, proving (5).

Let

$$
K_{\mathrm{par}}=
\operatorname{span}\{C_0(S,\eta):(S,\eta)\text{ in this general parameter set}\}.
\tag{7}
$$

Thus every actual sextic-supported tangent factors through the same quotient:

$$
\boxed{
T_\varphi:\operatorname{Sym}^2(C/K_{\mathrm{par}})
\longrightarrow V_1.
}
\tag{8}
$$

In particular,

$$
\boxed{
\dim C/K_{\mathrm{par}}\le1
\quad\Longrightarrow\quad K_{-5}=R_1T_R^1(-6).
}
\tag{9}
$$

Indeed (8) makes the values of each $\varphi$ proportional to a single linear form. The domain cancellation argument then divides that form out of every full-ring syzygy. If $T_R^1(-6)=0$, condition (9) gives $K_{-5}=0$.

When the general $h$ equals two, two distinct codimension-two subspaces $C_0$ already span a subspace of codimension at most one. Consequently it suffices to prove that $C_0(S,\eta)$ is not constant. The next calculation shows why this last assertion needs an additional global input.

## The stationary local quotient

Use the existing [length-five cDV pattern](cdv-length-five-annihilator-intersection.md):

$$
\mathcal A=\mathbf C[[x,y,z,w]]/(w^2+y^2z+x^6+z^6),
\qquad
I=(w,xy,xz,y^2,yz,z^2,x^3).
\tag{10}
$$

Its fixed base algebra is

$$
\mathcal B=\mathcal A/I
\simeq\mathbf C[x,y,z]/(xy,xz,y^2,yz,z^2,x^3).
\tag{11}
$$

For a general three-parameter ideal $\mathfrak q\subset I$, write $D=\mathcal A/\mathfrak q$ and $J=I/\mathfrak q$. The previous note proves $\dim J^2=2$ and $J^3=0$. The additional module statement is

$$
\boxed{
\operatorname{Ann}_{\mathcal B}(J^2)
=(y,z,x^2)=:\mathfrak k,
\qquad
\mathcal B/\mathfrak k\simeq\mathbf C[x]/(x^2).
}
\tag{12}
$$

The ideal $\mathfrak k$ is independent of the general parameter triple. In particular, the local two-dimensional contribution has a fixed dual quotient of the base algebra.

## Proof from the conductor

After eliminating $w$, the previous argument writes

$$
\mathcal C=\mathbf C[[x,y,z]]/(g_1,g_2),
\qquad D=\mathcal C/(F),
$$

where the general parameter curve has four smooth branches. The distinguished branch is tangent to the $x$-axis. Its normalization and conductor are

$$
\overline{\mathcal C}=\bigoplus_{i=0}^3\mathbf C[[t_i]],
\qquad
\mathfrak c=\bigoplus_{i=0}^3t_i^2\mathbf C[[t_i]].
\tag{13}
$$

Constants in $\mathcal C$ agree on all branches. Its vectors of first-order coefficients form a three-dimensional hyperplane

$$
E\subset\mathbf C^4
\tag{14}
$$

containing no coordinate vector. These are precisely the linear evaluations on the four tangent directions in linear general position. There are no further restrictions in order at least two, by (13).

The image $L$ of $I$ in $\mathcal C$ and the orders of $F$ are

$$
L=t_0^3\mathbf C[[t_0]]\oplus\bigoplus_{i=1}^3t_i^2\mathbf C[[t_i]],
\qquad \operatorname{ord}(F)=(6,3,3,3).
\tag{15}
$$

Therefore, as a fractional $\mathcal C$-module inside its normalization,

$$
N:=F^{-1}L^2
=\mathbf C[[t_0]]\oplus\bigoplus_{i=1}^3t_i\mathbf C[[t_i]].
\tag{16}
$$

Division by $F$ identifies

$$
J^2=\frac{L^2+(F)}{(F)}
\simeq\frac{N+\mathcal C}{\mathcal C}.
\tag{17}
$$

Modulo $\mathcal C$, the module on the right has one constant class, represented by the coordinate idempotent $e_0$ on the distinguished branch, and one linear class, represented by $t_0e_0$. The latter is nonzero because $e_0\notin E$. Every term of order at least two lies in the conductor. Choose $t_0=x$ on the distinguished branch. Multiplication gives

$$
x[e_0]=[t_0e_0]\ne0,\qquad x[t_0e_0]=0.
\tag{18}
$$

Both $y$ and $z$ have order at least two on the distinguished branch, so they kill both classes. Thus $J^2$ is the regular length-two module for $\mathcal B/(y,z,x^2)$. This proves (12) for every parameter triple in the same general open set. It is a module argument, not a claim based on the dimensions for one selected reduction.

## Residue duality fixes the annihilator plane

Let $\tau:D\to\mathbf C$ be any nondegenerate Gorenstein trace. Since $J^3=0$, the ideal $J^2$ is a submodule of $\operatorname{Ann}_D J$. It therefore pairs with $\mathcal B=D/J$. Its orthogonal is exactly

$$
\boxed{
(J^2)^\perp=\operatorname{Ann}_{\mathcal B}(J^2)=\mathfrak k.
}
\tag{19}
$$

Indeed, if $\tau(bh)=0$ for every $h\in J^2$, then $\tau(dbh)=0$ for every $d\in D$ as well, because $J^2$ is an ideal. Nondegeneracy forces $bh=0$. The converse is immediate. This argument also shows that changing the trace by a unit does not change the orthogonal.

In the mixed graded reduction, the pairing with primitive cubics uses the finite-scheme residue pairing and division by the invertible quadratic parameter $\eta$. Multiplication of $J^2$ by such a unit preserves the ideal. Thus (19) identifies the same fixed ideal in the canonical cubic space $H^0(B,3A)$, after the harmless local trivialization of $3A$.

If this local base occurs in the global problem and the global intersection reaches the maximal permitted dimension $h=2$, then its image in $\operatorname{Ann}_D J\cap J^2=J^2$ is all of $J^2$. The previously established dual description of $C_0$ gives

$$
\boxed{C_0(S,\eta)=\mathfrak k\otimes\mathcal O_B(3A)}
\tag{20}
$$

for general parameters. It is stationary. The fixed-radical argument then leaves the binary quotient $\mathcal B/\mathfrak k$, and only the existing three-dimensional bound on the span of linear sextic values follows.

## Exact limitation

Equations (5)–(9) give a stronger usable form of the varying-parameter argument: any genuine motion of the codimension-two annihilator subspace forces a common linear factor and permits full-ring domain cancellation.

Equations (12)–(20) show that the retained local cDV pattern allows that subspace to remain fixed. They do not assert that its global intersection has dimension two, that the local pattern occurs on an actual minimum selector, or that any nonzero global tangent exists. They establish that parameter variation alone, using this local module and the previously obtained image-rank bound, does not force the missing motion.

The additional compatibility to investigate is the full-ring syzygy relation between the primitive cubic module, multiplication by quadratic sections, and the sextic values. Normality and domain cancellation are already used correctly once a common factor is known; the stationary binary quotient does not itself supply that factor.
