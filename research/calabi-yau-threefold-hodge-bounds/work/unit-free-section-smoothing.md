# A unit free section smooths a hypersurface curve

Date: 2026-10-25. Status: local analytic deduction, pending separate mathematical review. A nonzero value in the free deformation quotient at a dissident point makes the total deformation space smooth there, which forces every sufficiently small nonzero fibre to be smooth near that point. The argument does not require a smooth exceptional conic surface or a classification of its special fibres.

## Result

Let $Z$ be a complex hypersurface near a smooth compact curve $C$. Assume that its reduced singular locus near $C$ is $C$, and that it is analytically a product of a smooth curve and a transverse $A_1$ surface singularity away from a finite subset $B\subset C$.

Let $\mathscr T_0\subset\mathcal T_Z^1$ be the maximal subsheaf with zero-dimensional support near $C$. Then the quotient

$$
\mathscr L=\mathcal T_Z^1/\mathscr T_0
\tag{1}
$$

is locally an invertible sheaf on $C$. In a hypersurface chart it records the restriction to $C$ of the first-order perturbing equation.

Suppose an actual analytic deformation arc has free first-order image $s\in H^0(C,\mathscr L)$ such that

$$
s(p)\ne0\quad(p\in B),\qquad
\text{every zero of }s\text{ on }C\setminus B\text{ is simple}.
\tag{2}
$$

Then all sufficiently small nonzero fibres are smooth on a neighbourhood of the whole original curve $C$. This holds for every integration of that first-order class, with arbitrary higher-order terms and arbitrary accompanying torsion directions.

Consequently, if the reduced singular locus of a proper target is exactly $C$, the deformation base is smooth, and the global tangent map onto $H^0(C,\mathscr L)$ is surjective, a section satisfying (2) produces an actual full smoothing of that target. For a projective rational-singularity Calabi–Yau target with $H^2(\mathcal O_Z)=0$, extension of an ample Cartier line bundle makes the smoothing projective.

## The free quotient is the coefficient on the curve

Work at a point $p\in C$. Embed $Z$ as $F=0$ in a smooth four-dimensional analytic chart and write

$$
R=\mathcal O_{Z,p},\qquad
I=I_{C,p},\qquad
J=\left(\frac{\partial F}{\partial x_1},\ldots,
\frac{\partial F}{\partial x_4}\right)R.
$$

The local deformation sheaf is the Jacobian quotient $R/J$, up to the invertible frame supplied by the equation. Since $C$ lies in the singular locus, $J\subset I$, giving an exact sequence

$$
0\longrightarrow I/J\longrightarrow R/J\longrightarrow R/I\longrightarrow0.
\tag{3}
$$

At every transverse $A_1$ product point, coordinates give $F=xy-z^2$ with curve coordinate $t$. There $J=I=(x,y,z)$. Thus $I/J$ is supported only at the finitely many dissident points and has finite length.

Conversely $R/I=\mathcal O_{C,p}$ has no nonzero finite-length submodule, because $C$ is smooth and reduced. Every finite-length submodule of $R/J$ must therefore lie in $I/J$. Hence $I/J$ is precisely the maximal zero-dimensional submodule, and (3) identifies the quotient (1) with $\mathcal O_C$ in this local equation frame.

In particular, if $h$ represents a first-order deformation class, then

$$
s(p)\ne0\quad\Longleftrightarrow\quad h(p)\ne0.
\tag{4}
$$

Adding a Jacobian term or a torsion class does not alter this implication. Any other surjective quotient of $\mathcal T_Z^1$ onto a line bundle on $C$ with finite-length kernel is canonically the same pure quotient: its kernel must be this maximal zero-dimensional submodule.

For a normal conic reduced-centre blowup, the composition of the two exact sequences in [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.4(c), equations (1.4.1)–(1.4.2), pp. 7–11](https://arxiv.org/pdf/alg-geom/9512002#page=7), is such a quotient, with

$$
\mathscr L\simeq\mathcal O_C(4-E^3).
\tag{5}
$$

Both kernels in that composition have finite length. Therefore its free value at a special fibre is exactly the unit-perturbation condition (4), even when the exceptional conic surface has Du Val singularities. No extra vanishing factor can be inserted at a dissident point when comparing these quotients.

## A unit perturbation has only the central critical value

Consider an arbitrary analytic deformation of the germ $(Z,p)$ with equation

$$
\mathcal F(x,\epsilon)
=F(x)+\epsilon h(x)+\epsilon^2 A(x,\epsilon)=0.
\tag{6}
$$

Assume $h(p)\ne0$. Then

$$
\frac{\partial\mathcal F}{\partial\epsilon}(p,0)=h(p)\ne0.
\tag{7}
$$

The implicit function theorem identifies the total hypersurface germ with a smooth four-dimensional germ, and its map to the parameter disk with a holomorphic function germ

$$
\psi:(\mathbf C^4,p)\longrightarrow(\mathbf C,0).
\tag{8}
$$

Its critical locus is an analytic germ with finitely many irreducible components. On the smooth part of each component, $d\psi=0$ makes $\psi$ constant. Every component of the germ contains $p$, so that constant is zero; continuity gives the same value on the entire component. After shrinking the representative,

$$
\operatorname{Crit}(\psi)\subset\psi^{-1}(0).
\tag{9}
$$

Thus every sufficiently small nonzero fibre is smooth near $p$. The proof uses neither a normal form for $F$ nor estimates on $A$. In particular it covers reducible conic fibres with an $A_n$ point, doubled fibres with two $A_1$ points on the exceptional surface, and any other dissident hypersurface germ satisfying the stated generic-$A_1$ hypothesis.

The conclusion concerns a neighbourhood of the fixed central point. Compactness, used below, supplies one common parameter disk along the whole curve.

## A simple zero on the generic locus also smooths

At a point of $C\setminus B$, apply the parameterized analytic Morse lemma in the three transverse variables. The deformation becomes

$$
xy-z^2+a(t,\epsilon)=0,
\qquad
a(t,\epsilon)=\epsilon s_0(t)+O(\epsilon^2),
\tag{10}
$$

where $s_0$ represents $s$ in the local free frame. A singular point has $x=y=z=0$ and satisfies $a=a_t=0$. If such points on nonzero fibres approached the central curve, dividing those two equations by $\epsilon$ would give

$$
s_0(t_0)=s_0'(t_0)=0
\tag{11}
$$

at the limiting point. This is impossible when $s$ is nonzero there or has a simple zero.

Condition (2), the unit argument at the finite set $B$, and compactness of $C$ therefore exclude every sequence of singular points on nonzero fibres approaching $C$. This proves the result. If the rest of a proper central target is smooth, openness of smoothness and properness handle its complement and give a full smoothing.

## Application and remaining global input

For the normal conic quotient (5) with $E^3\le4$, a section satisfying (2) exists: $\mathcal O_{\mathbf P^1}(4-E^3)$ is generated by its sections, and a general section has simple zeros away from any prescribed finite set. In degree zero any nonzero section works.

The only remaining deformation inputs are global lifting of that section and integration of its tangent vector. Once those are established for the actual normal conic contraction, singularities of the exceptional surface create no further local smoothing obstacle. With extra isolated target singularities away from $C$, the present argument still smooths the conic neighbourhood, but those isolated points require their own global treatment.

This local result does not itself assert null-prime decrease or control the square class of the generic transverse coefficient. In a singular conic bundle the discriminant can have even multiplicities, so the latter property must be checked separately when it is used for divisor specialization.

## Global relative-differential vanishing

Let $p:E\to C\simeq\mathbf P^1$ be a flat conic bundle with $E$ a projective normal rational surface having only Du Val singularities. Then

$$
\boxed{H^0(E,\Omega^1_{E/C})=0.}
\tag{12}
$$

This statement does not depend on the classification of the singularities occurring on a doubled fibre.

First, $\Omega_E^1$ is torsion-free. At an isolated Du Val point, its local hypersurface presentation is $0\to R\to R^{\oplus3}\to\Omega_R^1\to0$, with $R$ Cohen–Macaulay of dimension two. The depth lemma gives $\operatorname{depth}\Omega_R^1\ge1$. Any torsion is supported at the isolated singular point, since the surface is smooth in codimension one; a nonzero such submodule would have finite length and force depth zero. Thus there is no torsion. Pullback to the smooth rational resolution $\nu:\widetilde E\to E$ consequently injects $\Omega_E^1$ into $\nu_*\Omega_{\widetilde E}^1$, and

$$
H^0(E,\Omega_E^1)=0.
\tag{13}
$$

The conic fibres, including a doubled line, have $H^0(\mathcal O)=\mathbf C$ and $H^1(\mathcal O)=0$. Cohomology and base change therefore give $p_*\mathcal O_E=\mathcal O_C$ and $R^1p_*\mathcal O_E=0$. The relative cotangent sequence is left exact because $p$ is dominant in characteristic zero and $p^*\Omega_C^1$ is an invertible sheaf on the integral surface. Its cohomology, using (13), gives

$$
0\longrightarrow H^0(E,\Omega_{E/C}^1)
\longrightarrow H^1(E,p^*\Omega_C^1)
\longrightarrow H^1(E,\Omega_E^1),
\qquad H^1(E,p^*\Omega_C^1)\simeq\mathbf C.
\tag{14}
$$

The last map in (14) is nonzero. Its value on the generator is the first Chern class of $p^*\mathcal O_C(1)$; after pullback to $\widetilde E$ this is the fibre class. That class has positive intersection with an ample divisor on the smooth projective surface, so it is nonzero. The one-dimensional map in (14) is therefore injective, proving (12). This provides the relative-differential vanishing used in the global conic connecting-map argument without assuming any particular local torsion description for $\Omega_{E/C}^1$.
