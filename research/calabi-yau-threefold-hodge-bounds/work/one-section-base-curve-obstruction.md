# One-section base curve and ideal-power obstruction

Date: 2026-10-27. Status: new obstruction to a clean reduced base curve, an exact normal-jet cokernel, and exclusion of the degree-two genus-two fixed component, pending separate mathematical review. The arguments use the actual second and third powers of the curve ideal. They do not require a primitive ribbon to extend to a higher primitive neighborhood. Singular integral lci curves are included.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef and big, and assume

$$
r=h^0(X,H)\ge16,\qquad
h^0(X,H-A)\le1\quad(A>0\text{ effective}).
\tag{1}
$$

Let $B$ be the complete base scheme of $|H|$, and let $C\subset B$ be an integral lci curve such that

$$
e=HC>0,\qquad L=H|_C,\qquad h^0(C,L)=1.
\tag{2}
$$

Then $B$ cannot equal the reduced curve $C$ on any open neighborhood containing all of $C$:

$$
\boxed{I_B|_U\ne I_C|_U
\quad\text{for every open }U\supset C.}
\tag{3}
$$

More precisely, put

$$
E=N^*_{C/X}\otimes L,
\qquad
T_C=\operatorname{coker}
\bigl[H^0(X,H)\otimes\mathcal O_C\longrightarrow E\bigr],
\tag{4}
$$

where the map is the actual first normal jet. If the generic scheme multiplicity of $B$ along $C$ is one, then $T_C$ is supported at finitely many points and

$$
\boxed{
e=p_a(C)=1,\qquad
\dim\operatorname{im}\bigl[H^0(X,H)\to H^0(C,E)\bigr]=2,
\qquad \operatorname{length}(T_C)=2.}
\tag{5}
$$

Thus a generically reduced integral one-section lci base component has degree and arithmetic genus one, a two-dimensional actual first-jet space, and cokernel length exactly two. A one-section component of degree at least two must have higher generic base multiplicity. This is not a bound for the entire embedded base length or for higher normal jets.

The hypotheses hold for the actual nonfibred minimum selector in the established large-volume source range whenever the chosen base component satisfies (2) and is lci. The proof uses atomicity, not a Chern-ratio assumption. For arithmetic genus at least two, the weaker section requirement $r\ge6$ already suffices.

There is a stronger obstruction in degree two: if an integral base curve has $HC=p_a(C)=2$ and some member of $|H|$ is smooth along its entire support, then it cannot exist, even with higher generic base multiplicity. This only requires $r\ge10$. On the actual canonical resolution, Hodge index supplies the smooth-neighborhood condition for every degree-two fixed component of arithmetic genus two. Consequently, in the established minimum-source range $V\ge730$, every positive fixed component of canonical degree at least two satisfies $p_a(C)\le KC-1$. These arithmetic genera concern the actual curves on that resolution.

## Genus and a rank-two bundle of degree two

Every ambient first section vanishes on $C$. The [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) therefore gives

$$
H^1(C,L)=0,\qquad p_a(C)=e.
\tag{6}
$$

Write $g=p_a(C)=e\ge1$. The lci curve is Gorenstein, and adjunction on $X$ gives

$$
\det N_{C/X}=\omega_C,\qquad
\det E=L^2\otimes\omega_C^{-1},\qquad
\deg E=2e-(2g-2)=2.
\tag{7}
$$

Suppose, towards a contradiction, that $I_B=I_C$ near the entire curve. The actual first sections generate $I_C$ there. Modulo $I_C^2$ and after twisting, they globally generate $E$.

We use an elementary degree-two bundle observation, valid for an integral projective curve of positive arithmetic genus. If a rank-two bundle $E$ of degree two is globally generated, then

$$
\boxed{E\simeq\mathcal O_C\oplus\det E.}
\tag{8}
$$

To prove this, first note that the globally generated degree-two line bundle $\det E$ has exactly two sections. At least two are needed for generation of a positive-degree line bundle. If it had at least three, its complete morphism would have nondegenerate image of degree at least the projective dimension, and

$$
2=\deg(\det E)
=\deg(C\longrightarrow\operatorname{im})\deg(\operatorname{im}).
$$

The image would be a plane conic and the map would have degree one. A nonconstant morphism of integral projective curves is finite. A finite birational map to a smooth conic is an isomorphism, since the target is normal. This would give arithmetic genus zero, a contradiction.

Three general sections of the globally generated rank-two $E$ generate it everywhere: failure of generation at a fixed point has codimension two in the parameter space of triples, while $C$ has dimension one. They define a morphism to $\operatorname{Gr}(2,3)\simeq\mathbf P^2$. Its Plücker coordinates belong to the two-dimensional space $H^0(C,\det E)$, so its image is a line. The universal quotient bundle restricted to this line is $\mathcal O\oplus\mathcal O(1)$. Pullback proves (8), also when $C$ is singular.

Dualizing (8) and twisting yields an actual splitting

$$
N_{C/X}\simeq L\oplus(\omega_C\otimes L^{-1}).
\tag{9}
$$

## Genus at least two gives an actual obstructed double

Projection of the conormal bundle onto the summand $L^{-1}$ in (9) constructs an actual embedded double $D$:

$$
I_D=\ker\bigl[I_C\longrightarrow I_C/I_C^2
\longrightarrow L^{-1}\bigr],
\qquad
0\longrightarrow L^{-1}\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_C\longrightarrow0.
\tag{10}
$$

The kernel is an ideal containing $I_C^2$. Locally a conormal basis makes its defining ideal $(y,x^2)$ for a regular sequence $(x,y)$ defining the lci curve. In particular the construction is algebraic and retains every singular point of $C$.

Twisting gives

$$
0\longrightarrow\mathcal O_C\longrightarrow\mathcal O_D(H)
\longrightarrow L\longrightarrow0.
\tag{11}
$$

Since $h^0(\mathcal O_C)=h^0(L)=1$ and $\chi(L)=1$ by (6),

$$
1\le h^0(D,H|_D)\le2,\qquad
\chi(D,H|_D)=\chi(\mathcal O_C)+\chi(L)=2-g.
\tag{12}
$$

For $g\ge2$, this forces $H^1(D,H|_D)\ne0$. Its actual ambient restriction rank is at most two. The atomic scheme theorem gives the opposite conclusion when $r\ge6$, because $2\cdot2<r-1$. This excludes a clean reduced base curve of genus at least two.

No isomorphism $\omega_D\simeq H|_D$ is assumed. The cohomological contradiction works even if the corresponding nilpotent Picard class is nontrivial.

## Genus one and the actual ideal-power neighborhood

It remains to treat $g=e=1$. Since $C$ is integral Gorenstein of arithmetic genus one, its degree-zero dualizing bundle has a nonzero section and is trivial. Thus (7)–(9) become

$$
E\simeq\mathcal O_C\oplus L^2,\qquad
N_{C/X}\simeq L\oplus L^{-1},\qquad h^0(C,E)=3.
\tag{13}
$$

The actual first-jet image globally generates $E$. Its dimension cannot be two: two everywhere-generating sections would trivialize $\det E$, which has degree two. Therefore the actual image is all of $H^0(C,E)$.

Let $C^{(j)}$ denote the closed subscheme defined by $I_C^j$. These are the actual full ideal-power neighborhoods in $X$, not proposed extensions of a primitive ribbon. The regular immersion of $C$ gives $I_C^j/I_C^{j+1}\simeq\operatorname{Sym}^jN^*_{C/X}$.

For $C^{(2)}$, there is an exact sequence

$$
0\longrightarrow E\longrightarrow\mathcal O_{C^{(2)}}(H)
\longrightarrow L\longrightarrow0.
\tag{14}
$$

All ambient sections restrict into the left term, and their image is its entire three-dimensional section space. Their restriction rank on $C^{(2)}$ is therefore three. For $r\ge8$, the atomic theorem gives $H^1(C^{(2)},H)=0$. Equation (14) has Euler characteristic $2+1=3$, so

$$
h^0(C^{(2)},H)=3,
\qquad H^0(X,H)\twoheadrightarrow H^0(C^{(2)},H).
\tag{15}
$$

The next actual neighborhood has

$$
0\longrightarrow F\longrightarrow\mathcal O_{C^{(3)}}(H)
\longrightarrow\mathcal O_{C^{(2)}}(H)\longrightarrow0,
\qquad
F=\operatorname{Sym}^2N^*_{C/X}\otimes L
=L^{-1}\oplus L\oplus L^3.
\tag{16}
$$

On the integral Gorenstein genus-one curve, duality and Riemann–Roch give

$$
h^0(C,F)=4,\qquad h^1(C,F)=1.
\tag{17}
$$

Every section in (15) comes from $X$, hence lifts to $C^{(3)}$. The connecting map from that section space to $H^1(C,F)$ is therefore zero. Equations (15)–(17) give the exact dimensions

$$
\boxed{h^0(C^{(3)},H)=7,\qquad h^1(C^{(3)},H)=1.}
\tag{18}
$$

But the actual restriction rank on $C^{(3)}$ is at most seven. When $r\ge16$, one has $2\cdot7<r-1$, and the atomic theorem again forces vanishing. This contradiction excludes the genus-one case and completes the proof of (3).

The proof includes nodal and cuspidal integral genus-one lci curves. Only their Gorenstein duality and regular-immersion ideal filtration are used. It also gives a direct replacement, in this section-count range, for the [primitive-triple proof of the full-jet exclusion](elliptic-base-thickening-vanishing.md#the-polarized-split-full-base-case).

## Exact normal-jet cokernel

Suppose the generic scheme multiplicity along $C$ is one. At the generic point of $C$, the full base ideal equals $I_C$, so the image in (4) has rank two. Choose two actual jets that are independent there. They give

$$
0\longrightarrow\mathcal O_C^2\longrightarrow E\longrightarrow Q\longrightarrow0,
\qquad \dim\operatorname{Supp}Q=0.
\tag{19}
$$

Injectivity follows from integrality of $C$, since the kernel has generic rank zero. Riemann–Roch for a vector bundle on the integral curve, together with (7), gives

$$
\operatorname{length}(Q)=\chi(E)-2\chi(\mathcal O_C)=\deg E=2.
\tag{20}
$$

The full first-jet image contains the chosen two sections, so $Q$ surjects onto $T_C$. Hence initially $0\le\operatorname{length}(T_C)\le2$.

If $T_C=0$, then $I_C=I_B+I_C^2$ at every point of $C$. Nakayama applied to $I_C/I_B$ gives $I_C=I_B$ there. Coherence then supplies an open neighborhood of all of $C$ on which the ideals agree, contradicting (3). Thus its length is positive.

In fact the actual first-jet space has dimension exactly two. We first record the low-degree curve fact needed here: two independent sections of a degree-two line bundle on an integral projective curve of positive arithmetic genus have no common basepoint. At a singular point, every section vanishing in the maximal ideal pulls back to a divisor on the normalization of degree at least the sum of the branch multiplicities, hence at least two. Two such sections of degree two would then lie in a degree-zero line bundle on the normalization, impossible. A common basepoint must therefore be smooth. Subtracting that point gives a degree-one line bundle with two sections. Its pulled-back pencil cannot have a basepoint, so it generates the original line bundle as well and defines a finite degree-one map to $\mathbf P^1$. This again forces the original curve to be $\mathbf P^1$, a contradiction.

Let $V_C$ be the actual first-jet subspace of $H^0(C,E)$. If the determinant minors of $V_C$ span a space of dimension at least two, choose two independent minors. They are sections of the degree-two line bundle $\det E$. The preceding fact makes them generate this line bundle everywhere. At every point at least one actual minor is nonzero, so the actual jets generate $E$ everywhere. This would give $T_C=0$, already excluded. Thus all determinant minors are multiples of a single nonzero section $\delta$.

Choose $u,v\in V_C$ with $u\wedge v=\delta$. For any $w\in V_C$, both $u\wedge w$ and $v\wedge w$ are constant scalar multiples of $\delta$. Writing $w$ in the basis $u,v$ over $\mathbf C(C)$ shows that its two coefficients are constants. Equality over the function field is equality of global sections of the torsion-free bundle. Consequently

$$
\boxed{V_C=\mathbf C u\oplus\mathbf C v.}
\tag{21}
$$

The full image sheaf is exactly the image of these two sections in (19), so $T_C=Q$ and (20) proves the jet-space and length assertions in (5).

The degree assertion is another consequence of the actual first ideal-power neighborhood. Its restriction rank is two by (21), so the atomic theorem gives $H^1(C^{(2)},H)=0$. For $g=e$ and $h^0(C,L)=1$, the sequence (14) has

$$
\chi(C^{(2)},H)=\chi(L)+\chi(E)
=1+2+2(1-g)=5-2e.
\tag{22}
$$

Its section space contains the two actual jets. Therefore $5-2e=h^0(C^{(2)},H)\ge2$, forcing $e=1$. Equation (6) gives $g=1$ as well. This completes (5).

The cokernel is precisely

$$
T_C\simeq
\bigl(I_C/(I_B+I_C^2)\bigr)\otimes L.
\tag{23}
$$

It measures the missing first normal jets along the entire curve. Its support may mark an intersection with another base component, an embedded base contribution or other higher local structure.

## Genus two with a smooth containing member

Suppose now $C\subset B$ is integral with $HC=p_a(C)=2$, and some $S\in|H|$ is smooth in a neighborhood of all of $C$. The curve is Cartier on this smooth neighborhood and hence lci in $X$. Assume $r\ge10$. The atomic vanishing on $C$ and Riemann–Roch give $h^0(C,L)=1$ and $H^1(C,L)=0$.

Set $T=\mathcal O_C(C)$ on the containing surface. Adjunction gives $T=\omega_C\otimes L^{-1}$ and $\deg T=0$. Smoothness of $S$ makes its first normal jet a subbundle, giving the actual sequence

$$
0\longrightarrow L^{-1}\longrightarrow N^*_{C/X}
\longrightarrow T^{-1}\longrightarrow0.
\tag{24}
$$

No splitting or torsion order of $T$ is assumed. Twisting gives $0\to\mathcal O_C\to E\to L\otimes T^{-1}\to0$. A degree-two line bundle on an integral curve of arithmetic genus two has at most two sections. Indeed, three sections would pull back to the complete degree-two system on a rational normalization and give a finite birational morphism of the original curve to a smooth conic. Thus

$$
h^0(C,E)\le3.
\tag{25}
$$

All ambient sections vanish on $C$, so their restriction rank on $C^{(2)}$ is at most three. For $r\ge8$, atomicity gives $H^1(C^{(2)},H)=0$. Equation (22) with $e=2$ gives $h^0(C^{(2)},H)=1$. The actual section defining $S$ restricts nontrivially, by the subbundle injection in (24). Therefore it spans the entire section space:

$$
H^0(X,H)\twoheadrightarrow H^0(C^{(2)},H),
\qquad h^0(C^{(2)},H)=1.
\tag{26}
$$

For $C^{(3)}$, the kernel $F=\operatorname{Sym}^2N^*_{C/X}\otimes L$ in (16) has a filtration with line-bundle quotients

$$
L^{-1},\qquad T^{-1},\qquad L\otimes T^{-2}.
\tag{27}
$$

Their degrees are $-2,0,2$. Their section dimensions are respectively at most $0,1,2$, so $h^0(C,F)\le3$. The degree of $F$ is zero and its rank is three, giving

$$
\chi(C,F)=-3,\qquad h^1(C,F)=h^0(C,F)+3>0.
\tag{28}
$$

Every section in (26) lifts from $X$ to $C^{(3)}$. Thus the connecting map to $H^1(C,F)$ is zero. The neighborhood sequence gives

$$
h^0(C^{(3)},H)=h^0(C,F)+1\le4,
\qquad H^1(C^{(3)},H)\simeq H^1(C,F)\ne0.
\tag{29}
$$

For $r\ge10$, its ambient restriction rank is at most four and $2\cdot4<r-1$. Atomicity forces the opposite vanishing. This contradiction proves the stronger genus-two obstruction.

Both neighborhoods are powers of the actual ambient curve ideal. In particular the proof does not infer a higher primitive thickening from a conormal quotient, require a split normal sequence, or assume unobstructed curve deformations.

## The degree-two fixed component

Return to the actual minimum-source setting with $V=H^3\ge730$, and let $\pi:\widetilde S\to S$ be the minimal Du Val resolution of a general first member. Put $K=K_{\widetilde S}$. Suppose an integral fixed component $C\subset\widetilde S$ has $KC=p_a(C)=2$. Adjunction gives $C^2=0$.

It is disjoint from every $K$-null integral curve. To prove this, such a curve $R$ has $R^2=-2$ by Hodge index and adjunction. If $CR\ge1$, then

$$
K(2C+R)=4,\qquad
(2C+R)^2=4CR-2\ge2.
\tag{30}
$$

Hodge index would give $16\ge V(4CR-2)\ge2V$, impossible for $V>8$. In particular $C$ avoids the whole exceptional locus of $\pi$.

Consequently $\pi$ identifies a neighborhood of $C$ with a smooth neighborhood of its image in $S$. That image is an integral lci curve in $X$, with the same degree and arithmetic genus. Since $C$ is fixed, the actual image is contained in the complete base of $|H|$. The preceding obstruction applies and excludes it.

The [canonical-resolution theorem](atomic-canonical-resolution-transfer.md#result) already gives $p_a(C)\le KC$ for every positive fixed component, and the strict inequality for degrees at least three. The excluded degree-two equality therefore completes the stronger statement

$$
\boxed{
C\text{ an integral canonical fixed component},\quad KC\ge2
\quad\Longrightarrow\quad p_a(C)\le KC-1.
}
\tag{31}
$$

Thus all positive components of the selected one-section forest have degree and arithmetic genus one. The connected degree-two alternative is reducible at this stage; the [nef-cycle theorem](atomic-nef-genus-two-cycle-exclusion.md) excludes that alternative altogether in the actual large-volume source. The [degree-two chain theorem](degree-two-fixed-chain-residual-vanishing.md) records its null-chain geometry and the residual section consequences that remain useful in broader conditional settings.

The exact normal-jet length in (5) does not bound higher local structure, the number of one-section components, their multiplicities when greater than one, or the full canonical moving defect. The genus-two obstruction removes that fixed-component alternative; it does not prove an absolute Hodge bound.
