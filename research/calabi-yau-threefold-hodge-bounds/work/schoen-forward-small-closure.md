# Forward small-transition closure of the Schoen class

Research date: 2026-10-14. This note identifies all deformation classes obtainable from the original smooth Schoen deformation class by finitely many forward projective small transitions, allowing an arbitrary smooth projective deformation before each step. The new ingredients are a del Pezzo-product presentation of the first successor, local completeness of that presentation, and a classification of its arbitrary small contraction faces. The deductions are pending independent review; no priority claim is made.

## Result

Let $\mathcal D_{\mathrm{Sch}}$ be the smooth projective deformation class of a general original Schoen threefold. A forward small transition means a nontrivial projective small contraction from a smooth strict Calabi–Yau threefold to a normal variety, followed by a smoothing to a smooth projective threefold. Relative Picard rank is unrestricted.

The closure of $\mathcal D_{\mathrm{Sch}}$ under these transitions and smooth projective deformation consists precisely of the classes with a representative of one of the following forms:

* An original smooth Schoen threefold.
* A smooth anticanonical hypersurface $Y\subset S\times T$, where $S,T$ are smooth del Pezzo surfaces of degrees $2\leq a,b\leq9$.
* A smooth double cover of $\mathbf P^1\times T$ branched in $|-2K_{\mathbf P^1\times T}|$, where $T$ is a smooth del Pezzo surface of degree $2\leq b\leq9$.

Every class in the second list is reached in one step from $\mathcal D_{\mathrm{Sch}}$, and every class in the third list is reached in at most two steps. The third list has no further forward small-transition successor, even after deformation.

The Hodge pair is respectively

\[
(19,19),\qquad
(20-a-b,\ 20+ab-a-b),\qquad
(11-b,\ 11+13b).
\tag{1}
\]

Consequently this entire closure satisfies the sharp bound

\[
h^{1,1}+h^{2,1}\leq130.
\tag{2}
\]

For example, the bound is attained by the two-step route

\[
(19,19)\longrightarrow(3,75)\longrightarrow(2,128),
\tag{3}
\]

whose middle member is anticanonical in $(\mathbf P^1\times\mathbf P^1)\times\mathbf P^2$ and whose last member is a double cover of $\mathbf P^1\times\mathbf P^2$ with branch of bidegree $(4,6)$.

There are exactly $43$ descendant Hodge pairs, or $44$ including $(19,19)$. There are at most $55$ smooth deformation classes including the source. The latter is an upper bound, not a claim that all listed construction families give distinct deformation classes. A sequence contains at most $15$ nontrivial forward small steps, and this length occurs.

These assertions use the whole-class transport theorem already established in [small-deformation-closure.md](small-deformation-closure.md), the original Schoen one-step classification in [schoen-small-transition.md](schoen-small-transition.md), and its full-deformation-class application in [schoen-deformation-successor.md](schoen-deformation-successor.md). They require no cone conjecture. The closure here does not allow an extra flop, an inverse transition, or a divisorial transition between steps.

## First successor as an anticanonical hypersurface

Consider a general original Schoen fiber product

\[
X=R_1\times_{\mathbf P^1}R_2.
\]

The rational elliptic surfaces have only irreducible nodal singular fibers, and their discriminant sets are disjoint. By the preceding Schoen classification, a smoothable small contraction contracts a grid formed from $a$ mutually disjoint sections of $R_1$ and $b$ mutually disjoint sections of $R_2$, where $2\leq a,b\leq9$.

Blow down the selected sections on $R_1$, obtaining $S$. If $F$ is its elliptic fiber class and $E_1,\ldots,E_a$ are the selected sections, then

\[
q^*(-K_S)=F+\sum_{i=1}^a E_i,
\qquad K_S^2=a.
\tag{4}
\]

The right side has positive intersection with every curve other than the contracted sections: a horizontal curve has positive $F$-degree, and an irreducible vertical fiber has intersection $a$ with the section sum. Nakai–Moishezon therefore shows that $S$ is a smooth del Pezzo surface of degree $a$. The same construction gives a degree-$b$ del Pezzo surface $T$.

The elliptic pencils descend to anticanonical pencils $\langle s_0,s_1\rangle$ on $S$ and $\langle t_0,t_1\rangle$ on $T$. Their base loci have $a$ and $b$ transverse points. The image of $X$ is

\[
Z=\{s_0(x)t_1(y)-s_1(x)t_0(y)=0\}\subset S\times T.
\tag{5}
\]

It is an anticanonical hypersurface with $ab$ nodes at the pairs of pencil base points. The incidence variety retaining the common pencil parameter is precisely the Schoen small resolution. Thus (5) is the target of the grid contraction.

For degrees at least two, the anticanonical systems on both surfaces are basepoint free. Hence a general member of $|-K_{S\times T}|$ is smooth, and a linear perturbation of (5) provides a smoothing to such a member. The uniqueness of the smooth deformation class of a smoothing of a terminal Gorenstein Calabi–Yau target, as used in [small-smoothing-class.md](small-smoothing-class.md), shows that every smoothing of this grid target has that class.

Conversely, start with any of the indicated del Pezzo surface types, choose general anticanonical pencils, and blow up their base points. The resulting rational elliptic surfaces have general irreducible nodal singular fibers. For degree two this is also seen directly from the anticanonical double-plane model: a general pencil of lines avoids the finitely many bitangent and flex lines, so its singular inverse images are irreducible nodal curves. Choose the identification of the two pencil bases so that their discriminants are disjoint. The resulting fiber product is an original smooth Schoen threefold, and (5) gives the required transition. This includes both degree-eight types, $\mathbf P^1\times\mathbf P^1$ and $\mathbb F_1$.

## Local completeness of the product presentation

Let $A=S\times T$ and let $Y\in|-K_A|$ be smooth. The actual family obtained by varying the del Pezzo factors and the anticanonical section is locally complete at $Y$.

Write $T_A(-\log Y)$ for the sheaf of vector fields preserving the ideal of $Y$. The sequence

\[
0\longrightarrow T_A\otimes K_A
\longrightarrow T_A(-\log Y)
\longrightarrow T_Y\longrightarrow0
\tag{6}
\]

gives a surjection on first cohomology, since Serre duality in dimension four gives

\[
H^2(A,T_A\otimes K_A)
\cong H^2(A,\Omega_A^1)^*
=0.
\tag{7}
\]

The last vanishing follows from the diagonal Hodge diamonds of the rational surfaces $S,T$ and Künneth. The normal sequence for the pair is

\[
0\longrightarrow T_A(-\log Y)
\longrightarrow T_A
\longrightarrow N_{Y/A}\longrightarrow0.
\tag{8}
\]

Here $N_{Y/A}=\mathcal O_Y(-K_A)$ is ample, so $H^1(Y,N_{Y/A})=0$ by Kodaira vanishing on the Calabi–Yau threefold. Hence the pair-deformation space in (8) is generated by the section-deformation image and lifts of all ambient deformation directions.

All ambient first-order deformations come from the two factors:

\[
H^1(A,T_A)=H^1(S,T_S)\oplus H^1(T,T_T).
\tag{9}
\]

The surface deformation bases are smooth. Indeed, on a del Pezzo surface $S$, the identity $T_S\cong\Omega_S^1\otimes(-K_S)$ and Kodaira–Akizuki–Nakano vanishing give $H^2(S,T_S)=0$. Del Pezzo ampleness persists locally. The anticanonical sections form a relative vector bundle because the higher cohomology of $-K_A$ vanishes.

Consequently a smooth local parameter space varying both factors and the anticanonical section has Kodaira–Spencer image equal to $H^1(T_A(-\log Y))$, and (6)–(7) make its image equal to all of $H^1(T_Y)$. Its classifying map to the smooth Calabi–Yau Kuranishi space is a submersion. This proves local completeness, rather than merely a dimension count.

Thus a sufficiently general member of a full local deformation neighborhood still has the stated product presentation. The whole-class transport theorem can be applied to this neighborhood. It is unnecessary to claim that every remote member of the deformation class has such a presentation.

## Cone and arbitrary contraction face

Lefschetz identifies $\operatorname{Pic}(A)$ with $\operatorname{Pic}(Y)$. Kollár's nef-cone theorem for smooth anticanonical hypersurfaces in Fano varieties of dimension at least four further gives

\[
\operatorname{Nef}(Y)=\operatorname{Nef}(A)|_Y
=\bigl(p_S^*\operatorname{Nef}(S)+p_T^*\operatorname{Nef}(T)\bigr)|_Y.
\tag{10}
\]

An exact modern primary statement is [Wang, *Remarks on nef and movable cones of hypersurfaces in Mori dream spaces*, Theorem 2.10 and Proposition 2.11, p. 6](https://arxiv.org/pdf/2012.00272). The original source is Kollár's appendix to Borcea, *Homogeneous vector bundles and families of Calabi–Yau threefolds II*, Proc. Sympos. Pure Math. 52, Part 2 (1991), 83–91; see also [Höring–Secci, Theorem 2.10](https://math.univ-cotedazur.fr/~hoering/articles/a47-base-loci-fano.pdf).

Let $f:Y\to Z$ be any nontrivial projective small contraction. Pull back an ample divisor on $Z$, obtaining a big nef supporting divisor $L_Y$. Under (10), it extends to

\[
L_A=p_S^*D+p_T^*E
\tag{11}
\]

with $D,E$ nef on the respective surfaces. These divisors are semiample. Their morphism on $A$ is the product of connected-fiber surface contractions

\[
\phi=\phi_S\times\phi_T:A\longrightarrow W_S\times W_T.
\tag{12}
\]

The Stein factorization of $\phi|_Y$ has first map $f$: both contractions are determined by the same semiample supporting divisor on $Y$. Bigness of $L_Y$ implies

\[
\dim W_S+\dim W_T\geq3.
\tag{13}
\]

There are only two cases. This argument classifies a full contraction face directly; no factorization into smoothable primitive contractions is assumed.

### Birational ambient case

Suppose the sum in (13) is four. Both surface contractions are birational. A birational contraction from a smooth del Pezzo surface contracts a set of disjoint $(-1)$-curves, so the targets $S',T'$ are again smooth del Pezzo surfaces, with degrees $a'\geq a$ and $b'\geq b$.

The image $D'=\phi(Y)$ is an integral anticanonical hypersurface in $S'\times T'$. To check both its divisor class and normality, each surface blowdown corresponds in the product to blowing up a smooth codimension-two center. The canonical divisor formula and $Y\sim-K_A$ show that $D'$ has multiplicity exactly one along each such center. It is therefore smooth at the generic point of each center: in local normal coordinates its equation has a nonzero linear term. Away from the centers, the ambient map is an isomorphism and $Y$ is smooth. Different centers from opposite factors meet only in dimension zero. Consequently $D'$ is regular in codimension one; as a Cartier hypersurface in a smooth fourfold it satisfies $S_2$, hence is normal.

Normality identifies the Stein target $Z$ with $D'$. The assumed small contraction makes this target terminal Gorenstein Calabi–Yau. A general anticanonical hypersurface in $S'\times T'$ is smooth, providing a linear smoothing of $D'$. Uniqueness of the smoothing class therefore puts every forward successor in the product family for $S',T'$.

### Conic-bundle ambient case

Suppose the sum in (13) is three. After exchanging factors, $\phi_S:S\to\mathbf P^1$ is a conic bundle and $\phi_T:T\to T'$ is birational. A general conic-bundle fiber has anticanonical degree two. Thus $\phi|_Y$ has degree two over

\[
B=\mathbf P^1\times T'.
\]

Its Stein factorization gives

\[
Y\overset{f}{\longrightarrow}Z
\overset{\pi}{\longrightarrow}B,
\qquad \deg\pi=2.
\tag{14}
\]

The target $Z$ is terminal, hence Cohen–Macaulay, while $B$ is smooth of the same dimension. Miracle flatness makes the finite map $\pi$ flat. Over $\mathbf C$, the trace splitting has the form

\[
\pi_*\mathcal O_Z=\mathcal O_B\oplus M^{-1}
\tag{15}
\]

for a line bundle $M$, with multiplication specified by a section of $M^2$. The double-cover canonical formula gives

\[
\omega_Z=\pi^*(\omega_B\otimes M).
\tag{16}
\]

Since $\omega_Z$ is trivial, taking the norm in (16) shows that $(\omega_B\otimes M)^2$ is trivial. The Picard group of $B$ is torsion free, so

\[
M=-K_B.
\tag{17}
\]

Hence $Z$ is a double cover of $\mathbf P^1\times T'$ with branch in $|-2K_B|$. Perturbing its branch section to a general smooth branch produces a smoothing. Uniqueness of the terminal smoothing class identifies every successor with the double-cover family of degree $b'=K_{T'}^2$.

If the sum in (13) were at most two, the support would have zero cube on $Y$, contrary to bigness. In particular, two simultaneous conic-bundle morphisms give a fibration, not an additional birational case.

## Reachability and the last step

All double-cover families in the result are reached explicitly from the degree-$(8,b)$ product family. Set

\[
S=\mathbf P^1_u\times\mathbf P^1_v,
\qquad B=\mathbf P^1_v\times T,
\qquad M=-K_B.
\]

A general anticanonical hypersurface in $S\times T$ has equation

\[
A(v,z)u_0^2+B(v,z)u_0u_1+C(v,z)u_1^2=0,
\tag{18}
\]

where the three coefficients are general sections of $M$. Their common zero set consists of

\[
c_1(M)^3=6b
\tag{19}
\]

transverse points. Projection to the last three coordinates is finite except for one full $\mathbf P^1_u$ over each such point. Its Stein target is the nodal double cover

\[
w^2=B^2-4AC.
\tag{20}
\]

The contracted curves are disjoint $(-1,-1)$-curves: at a coefficient zero, the normal sequence is the kernel of $\mathcal O_{\mathbf P^1}^{\oplus3}\to\mathcal O_{\mathbf P^1}(2)$ given by the three quadratic monomials, which is $\mathcal O(-1)^{\oplus2}$. Their numerical span has rank one by Lefschetz and the common ruling class. A general deformation of the branch in $|2M|$ smooths (20), giving the desired double-cover family. The resulting conifold change is

\[
(12-b,12+7b)\longrightarrow(11-b,11+13b).
\tag{21}
\]

The companion note [double-cover-small-terminal.md](double-cover-small-terminal.md) proves that these smooth covers have nef cone pulled back from $B$, and that every nontrivial birational contraction contracts a divisor. It also proves local completeness of the family varying $T$ and the smooth branch. Thus its entire smooth projective deformation class has no forward small-transition successor, by whole-class transport.

The key deformation input there is the double-cover tangent decomposition and vanishing

\[
H^1(B,T_B\otimes K_B)
\cong H^2(B,\Omega_B^1)^*=0,
\tag{22}
\]

using [Cynk–van Straten, Propositions 2.1–2.2](https://arxiv.org/pdf/math/0303329). Equality of the Picard ranks of the cover and base follows from [Cynk, *Cyclic coverings of Fano threefolds*, Theorem 1](https://doi.org/10.4064/ap80-0-9). The companion note supplies the complete deductions.

## Induction over the entire deformation class

For a product class, local completeness supplies a full open deformation neighborhood whose members have product presentations. Classification (13)–(17) shows that every small successor there belongs to one of the two displayed construction lists. Whole-class transport identifies this local generic successor set with the union of successor sets over the entire smooth projective deformation class.

The same transport theorem and the local completeness of the cover family make each cover class terminal for the allowed operation. The initial Schoen step was already extended to its entire deformation class in [schoen-deformation-successor.md](schoen-deformation-successor.md).

Induction on the number of forward steps now proves containment in the three lists. The determinant construction (5) and quadratic construction (18) prove the reverse containment. This argument does not need a single algebraic family containing every member of any class.

## Numerical consequence

For a product hypersurface, Lefschetz gives $h^{1,1}=\rho(S)+\rho(T)=20-a-b$. Adjunction gives $e(Y)=-2ab$: if $x=-K_S$ and $y=-K_T$, then

\[
c_2(S\times T)=c_2(S)+xy+c_2(T),
\qquad c_3(S\times T)=c_2(S)y+xc_2(T),
\]

and $e(Y)=\int_{S\times T}\bigl((x+y)c_3-(x+y)^2c_2\bigr)=-2ab$. Thus

\[
h^{1,1}+h^{2,1}=36+(a-2)(b-2)\leq85.
\tag{23}
\]

For the double cover, the companion note gives $e=-28b$, $h^{1,1}=11-b$, and hence

\[
h^{1,1}+h^{2,1}=22+12b\leq130.
\tag{24}
\]

The $36$ unordered degree pairs $2\leq a\leq b\leq9$ give $36$ distinct product Hodge pairs. The eight cover degrees give eight distinct pairs. Their only overlap is the degree-two cover pair $(9,37)$, which also arises from product degrees $(4,7)$. Indeed, equality with a cover of degree $c$ requires $a+b=9+c$ and $ab=14c$; for $3\leq c\leq9$ the discriminant $c^2-38c+81$ is negative, while $c=2$ gives $a,b=4,7$. The count is therefore $36+8-1=43$ descendant pairs.

For the class-count bound, there is one smooth del Pezzo deformation type for each degree $2,\ldots,7,9$ and two for degree eight, hence nine surface types. Each type has a connected parameter family: for degrees at most seven use the open configuration space of points in $\mathbf P^2$, and the degree-eight and degree-nine surfaces are the usual rigid types. The smooth anticanonical members over a product of these bases, and the smooth branch members over one such base, form connected open subsets of relative projective bundles. There are therefore at most

\[
\binom{9+1}{2}+9+1=55
\tag{25}
\]

classes including the source. Neither identical Hodge numbers nor this construction count establishes equivalence or inequivalence between two different entries.

Finally, the first nontrivial step loses at least three units of $h^{1,1}$, since a smoothable Schoen grid has $a,b\geq2$ and rank $a+b-1$. Every later nontrivial small transition strictly decreases $h^{1,1}$, and the closure has $h^{1,1}\geq2$. Thus there are at most $1+(16-2)=15$ steps. This is attained by the degree-$(2,2)$ first successor followed by seven successive surface blowdowns in each factor, ending at degree $(9,9)$. At each individual surface blowdown, a general product hypersurface contracts $b$ nodes, respectively $a$ nodes, in one numerical class; the opposite degree is at least two, and the next anticanonical linear system supplies the smoothing. Hence all fourteen subsequent steps exist.

The conclusion is a finite and explicitly bounded forward small-transition closure for one entire initial smooth deformation class. It does not resolve the uniform Hodge-number problem for all projective Calabi–Yau threefolds.
