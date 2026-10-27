# The reflexive symmetric cotangent tower of an isolated complete intersection

Date: 2026-10-27. Status: an exact codimension-two hull correction, its dual and maximal Cohen–Macaulay replacement, and a canonical example where the reflexive hull has infinite projective dimension. The correction has a proved quartic socle bound. A cubic presentation of the reflexive tower by a fixed finite collection of nonfree modules remains open; no quartic lower bound for the number of generators of that tower is claimed. New deductions await independent mathematical review.

The [finite complete intersection cover construction](general-cotangent-hull-compensation.md#result) bypasses this algebraic presentation question: it builds a determinant-normalized tower on an equivariant smooth model of the cover and pushes it down. The limitations below concern the ordinary-power and reflexive-hull shortcut; they are not unresolved obstacles to that new compensation theorem for isolated quotient points.

## Scope

For the intended canonical threefold application, higher embedding codimension reduces to codimension two. [Chen–Xie–Yau–Yau–Zuo, *4D N=2 SCFT and singularity theory, Part II: complete intersection*, Theorem 4.4](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11166-Shing-Tung_Yau_345.pdf#page=9) proves that a three-dimensional rational isolated complete intersection has embedding dimension at most five. The theorem is not restricted to weighted homogeneous germs. A canonical germ is rational, and a finite cover that is étale in codimension one preserves canonical singularities. Thus a singular isolated complete intersection cover that is not a hypersurface has embedding dimension five.

The hypersurface case has a two-term actual free presentation of every reflexive symmetric cotangent power. Here the additional Koszul term cannot simply be removed: taking the reflexive hull introduces a finite-length module with quartically many socle elements. Duality identifies that module exactly, while a maximal Cohen–Macaulay approximation transfers it to a varying nonfree module.

Throughout, let

\[
R=\mathbb C[[x_1,\ldots,x_5]]/(f_1,f_2),
\qquad U=\operatorname{Spec}R\setminus\{\mathfrak m\},
\tag{RT1}
\]

be a normal isolated complete intersection with a minimal embedding. Consequently \(f_1,f_2\in(x_1,\ldots,x_5)^2\). The same calculations apply to an algebraic or convergent germ and its completion. Differentials in the formal presentation mean continuous differentials. Write

\[
S_m=\operatorname{Sym}^m_R\Omega_R^1,
\qquad B_m=S_m^{**},
\qquad C_m=B_m/S_m.
\tag{RT2}
\]

The notation \(B_m\) always denotes the actual reflexive hull, not the ordinary symmetric power or its virtual Koszul class.

## The ordinary Koszul presentation

Put \(F=R^5\), \(G=R^2\), and let \(\phi:G\to F\) be the Jacobian map. Its degree-one equations in \(\operatorname{Sym}F\) are

\[
\ell_j=\sum_{i=1}^5\frac{\partial f_j}{\partial x_i}t_i,
\qquad j=1,2.
\tag{RT3}
\]

The degree-\(m\) Koszul resolution is

\[
0\longrightarrow F_{2,m}
\xrightarrow{d_{2,m}}F_{1,m}
\xrightarrow{d_{1,m}}F_{0,m}
\longrightarrow S_m\longrightarrow0,
\tag{RT4}
\]

where

\[
\begin{aligned}
F_{0,m}&=\operatorname{Sym}^m F,
&b_{0,m}&=\binom{m+4}{4},\\
F_{1,m}&=G\otimes\operatorname{Sym}^{m-1}F,
&b_{1,m}&=2\binom{m+3}{4},\\
F_{2,m}&=\bigwedge^2G\otimes\operatorname{Sym}^{m-2}F,
&b_{2,m}&=\binom{m+2}{4}.
\end{aligned}
\tag{RT5}
\]

Here a negative symmetric exponent means zero. In particular

\[
b_{0,m}-b_{1,m}+b_{2,m}=\binom{m+2}{2}=r_m.
\tag{RT6}
\]

For clarity, exactness and torsionfreeness hold for the whole ordinary tower in this codimension. On \(U\), the two Jacobian rows have rank two, so the linear equations are a regular sequence there. A prime of \(R[t_1,\ldots,t_5]\) lying over \(\mathfrak m\) has height at least three. Hence the two linear equations have height two everywhere and form a regular sequence in this Cohen–Macaulay ring. Their quotient is Cohen–Macaulay of dimension six. Its closed fiber has dimension five, so it has no component contained in that fiber. The complement is an integral vector bundle over \(U\); unmixedness then shows that the entire quotient is a domain. Thus each \(S_m\) is torsionfree.

This agrees with the \((F_1)\) criterion in [Simis–Ulrich–Vasconcelos, *Tangent algebras*, Section 3](https://arxiv.org/pdf/math/0606453#page=13). Their Theorem 3.7 and Corollary 3.8 distinguish this conclusion from reflexive closure: the stronger complete-intersection inequality is \(\operatorname{edim}R\le2\dim R-2\), which fails here because \(5>4\). No assertion that all ordinary powers are reflexive follows from their being torsionfree.

Since every entry of both differentials in (RT4) belongs to \(\mathfrak m\), (RT4) is minimal. For \(m\ge2\), its length is two. There is no contractible free summand to cancel in this local complex. The numerical cancellation in (RT6) is an alternating rank identity, not a splitting of modules.

## The quartic hull correction

The ordinary module is locally free on \(U\), so \(C_m\) has finite length. The punctured-spectrum exact sequence and reflexivity give

\[
C_m=H^1_{\mathfrak m}(S_m).
\tag{RT7}
\]

Let \(\mathbb D\) denote Matlis duality on finite-length modules. As \(R\) is a three-dimensional Gorenstein local ring, local duality identifies

\[
\mathbb D(C_m)
\simeq V_m:=\operatorname{Ext}^2_R(S_m,R)
=\operatorname{coker}
\bigl(d_{2,m}^*:F_{1,m}^*\to F_{2,m}^*\bigr).
\tag{RT8}
\]

The displayed cokernel is an actual finite-length module. Minimality of (RT4) implies

\[
\begin{aligned}
\mu_R(V_m)&=b_{2,m}=\binom{m+2}{4},\\
\dim_{\mathbb C}\operatorname{Soc}_R(C_m)
&=\binom{m+2}{4},\\
\operatorname{length}_R(C_m)&\ge\binom{m+2}{4}.
\end{aligned}
\tag{RT9}
\]

The second equality is finite-length Matlis duality: the socle of \(\mathbb D(V_m)\) is dual to \(V_m/\mathfrak mV_m\). In particular, the hull correction is already of quartic size in this precise sense. The assertion applies to every minimally embedded isolated complete intersection (RT1), not only to the quadratic cone below.

This does **not** prove a quartic lower bound for \(\mu_R(B_m)\), or even for \(\mu_R(C_m)\). The relevant exact sequence includes

\[
\operatorname{Tor}_1^R(C_m,\mathbb C)
\longrightarrow S_m/\mathfrak m S_m
\longrightarrow B_m/\mathfrak m B_m
\longrightarrow C_m/\mathfrak m C_m
\longrightarrow0.
\tag{RT10}
\]

The first arrow can cancel generators of the ordinary power. Also, the socle and the number of generators of a finite-length module are different invariants. Consequently (RT9) must not be substituted for a missing estimate on the generators of the reflexive tower.

Nor does a finite-length quotient downstairs determine its divisorial pullback upstairs. If \(f:X\to\operatorname{Spec}R\) is a resolution, the natural map

\[
(f^*S_m)^{**}\longrightarrow(f^*B_m)^{**}
\tag{RT11}
\]

is an injection of equal-rank reflexive sheaves and is an isomorphism away from the exceptional fiber. Its cokernel can have divisorial support. It can also vanish even when \(C_m\ne0\). The actual map (RT11), rather than the length in (RT9), selects the additional divisorial lattice.

## What duality retains

Set

\[
T_m=\operatorname{Ext}^1_R(S_m,R).
\tag{RT12}
\]

The cohomology of the dual of (RT4) is

\[
H^0=B_m^*,\qquad H^1=T_m,\qquad H^2=V_m.
\tag{RT13}
\]

Thus dualizing does not turn the three-term Koszul complex into a short exact presentation: its two positive-degree cohomology modules must remain. Both have finite length because the original module is free on \(U\).

Apply \(\operatorname{Hom}_R(-,R)\) to \(0\to S_m\to B_m\to C_m\to0\). A finite-length module over this Gorenstein ring has no \(\operatorname{Ext}\) in degrees below three, while reflexivity of \(B_m\) gives depth at least two. Hence

\[
\begin{aligned}
B_m^*&\simeq S_m^*,\\
\operatorname{Ext}^1_R(B_m,R)&\simeq T_m,\\
\operatorname{Ext}^2_R(B_m,R)&=0,\\
V_m&\simeq\operatorname{Ext}^3_R(C_m,R).
\end{aligned}
\tag{RT14}
\]

The finite-length hull width and the depth defect of the hull are therefore different modules: \(C_m\) is dual to the second Ext of the ordinary power, whereas the first Ext survives unchanged after taking the hull.

There is also a precise transpose formulation. Define the Auslander transpose from the displayed presentation by

\[
\operatorname{Tr}S_m=
\operatorname{coker}(F_{0,m}^*\to F_{1,m}^*).
\tag{RT15}
\]

Dualizing the two short exact sequences cut out by \(\operatorname{im}(F_{0,m}^*\to F_{1,m}^*)\) gives

\[
0\to\operatorname{Ext}^1_R(\operatorname{Tr}S_m,R)
\to S_m\to B_m
\to\operatorname{Ext}^2_R(\operatorname{Tr}S_m,R)\to0.
\tag{RT16}
\]

The first term is zero because \(S_m\) is torsionfree and embeds into its double dual. Consequently

\[
C_m\simeq\operatorname{Ext}^2_R(\operatorname{Tr}S_m,R)
\simeq\mathbb D(V_m).
\tag{RT17}
\]

The transpose construction relocates the correction; it does not remove it.

## An actual maximal Cohen–Macaulay replacement

There is a short actual sequence, but its middle module varies with \(m\). Put

\[
a_m=\mu_R(T_m).
\tag{RT18}
\]

Choose generators of \(T_m=\operatorname{Ext}^1_R(B_m,R)\) and use their extension classes to form

\[
0\longrightarrow R^{a_m}
\longrightarrow X_m
\longrightarrow B_m\longrightarrow0.
\tag{RT19}
\]

The connecting map \(R^{a_m}\to\operatorname{Ext}^1_R(B_m,R)\) is surjective. Therefore \(\operatorname{Ext}^1_R(X_m,R)=0\). The higher positive Ext groups vanish by (RT14) and the long exact sequence, so local duality shows that \(X_m\) is maximal Cohen–Macaulay. This is the depth-two form of the approximation in [Auslander–Buchweitz, *The homological theory of maximal Cohen–Macaulay approximations*, Theorem A](https://www.numdam.org/article/MSMF_1989_2_38__5_0.pdf#page=3).

The construction has

\[
\operatorname{rank}X_m=r_m+a_m,
\qquad
0\to B_m^*\to X_m^*\to R^{a_m}\to T_m\to0.
\tag{RT20}
\]

Conversely, any maximal Cohen–Macaulay approximation of \(B_m\) with finite-projective-dimension kernel has a free kernel: the depth lemma makes that kernel maximal Cohen–Macaulay, and Auslander–Buchsbaum then makes it free. Its rank is at least \(a_m\), by the surjectivity of the corresponding connecting map. Thus (RT19) identifies the minimal number of free extension directions, without claiming any bound on the isomorphism classes of \(X_m\).

There is a second exact description of what this nonfree term retains. In the singularity category \(D_{\mathrm{sg}}(R)=D^b(\operatorname{mod}R)/\operatorname{Perf}(R)\), the sequence defining \(C_m\) gives

\[
B_m\simeq C_m\simeq\mathbb D(V_m),
\qquad X_m\simeq B_m.
\tag{RT21}
\]

Indeed \(S_m\) is perfect by (RT4), and the kernel in (RT19) is free. Therefore an MCM replacement is not a way to discard the quartic family \(V_m\); it is an actual module representing the same remaining singularity-category object.

The [bounded-presentation estimate](general-cotangent-syzygy-defect.md#a-bounded-presentation-consequence) requires source and target assembled from finitely many fixed modules with subquartic multiplicity. Sequence (RT19) by itself does not establish that hypothesis: \(X_m\) is a varying MCM module. Neither a rank estimate for \(X_m\) nor an estimate for \(a_m\) proves the required decomposition. Conversely, (RT9) alone does not rule out a different presentation of \(B_m|_U\) by fixed nonfree modules with cubic multiplicity.

## The two-quadric cone

Take

\[
R=\mathbb C[x_1,\ldots,x_5]_{(x_1,\ldots,x_5)}
\Big/
\left(\sum_{i=1}^5x_i^2,\sum_{i=1}^5\lambda_i x_i^2\right),
\tag{RT22}
\]

where the \(\lambda_i\) are pairwise distinct. The projective intersection \(S\subset\mathbb P^4\) is smooth: proportional gradients at a nonzero point would force all its nonzero coordinates to have the same \(\lambda_i\), and the first quadric then forces that point to be zero. Adjunction gives \(K_S=\mathcal O_S(-1)\). Its vertex blowup is \(\operatorname{Tot}\mathcal O_S(-1)\), with trivial canonical bundle, so this is an isolated canonical germ with a smooth crepant resolution.

For \(m=2\), (RT8) gives

\[
V_2=R/(x_1,\ldots,x_5)=\mathbb C,
\qquad C_2\simeq\mathbb C.
\tag{RT23}
\]

Consequently \(B_2\) has infinite projective dimension. If it had finite projective dimension, the exact sequence \(0\to S_2\to B_2\to\mathbb C\to0\), together with (RT4), would make the residue field perfect. The regular-local-ring criterion would then make \(R\) regular, a contradiction. In particular, a finite free resolution of the ordinary power does not survive taking the reflexive hull even in this canonical example.

For \(m=3\), identify \(F_{2,3}^*\) with the span of \(t_1,\ldots,t_5\). Up to nonzero scalar factors, the relations are the images of

\[
D_1=\sum_i x_i\partial_{t_i},
\qquad D_2=\sum_i\lambda_i x_i\partial_{t_i}
\tag{RT24}
\]

on degree-two polynomials in the \(t_i\). Applying both operators to \(t_it_j\), with \(i\ne j\), and using \(\lambda_i\ne\lambda_j\), shows that \(x_it_j=x_jt_i=0\). Their values on \(t_i^2\) give \(x_it_i=0\). Thus

\[
V_3\simeq\mathbb C^5,
\qquad C_3\simeq\mathbb C^5.
\tag{RT25}
\]

The natural grading also gives exact low-degree generator counts. Give \(x_i\) and \(dx_i\) degree one. Then \(F_{j,m}\) is generated in degree \(m+j\), and the canonical module of the graded two-quadric ring is \(R(-1)\). Graded local duality places \(C_2\) in degree three and \(C_3\) in degree four. In each case \(C_m\) is annihilated by \(\mathfrak m\), and its degree is one above the generating degree of \(S_m\). Hence the ordinary generators survive and all those hull generators are additional:

| \(m\) | \(\mu(S_m)\) | \(\mu(B_m)\) | Degree and multiplicity of a minimal generator of \(B_m\) |
| --- | ---: | ---: | --- |
| 1 | 5 | 5 | degree 1: 5 |
| 2 | 15 | 16 | degree 2: 15; degree 3: 1 |
| 3 | 35 | 40 | degree 3: 35; degree 4: 5 |

These are finite-degree calculations, not an asymptotic fit. A direct Macaulay2 calculation over \(\mathbb Q\), with \(\lambda_i=i\), independently produces the same modules and first Betti numbers:

\[
\begin{array}{c|ccc}
m&\beta_0(B_m)&\beta_1(B_m)&\beta_2(B_m)\\\hline
1&5&2&0\\
2&16&15&13\\
3&40&55&65
\end{array}
\tag{RT26}
\]

For reproduction, the essential commands are:

```macaulay2
S = QQ[x_1..x_5];
I = ideal(sum(1..5, i -> x_i^2), sum(1..5, i -> i*x_i^2));
R = S/I;
O = coker substitute(jacobian gens I,R);
M = symmetricPower(2,O);
B = trim dual dual M;
betti res(B,LengthLimit=>2)
```

The example concerns a local canonical germ and its relative crepant resolution. It is not asserted to be a counterexample to the compact Calabi–Yau finiteness problem or to the desired Chern inequality.

## Descent and the algebraic limitation

For a finite group acting on the cover, an equivariant minimal embedding and an equivariant regular sequence give the same Koszul terms as representations:

\[
R\otimes\operatorname{Sym}^m V,
\qquad
R\otimes W\otimes\operatorname{Sym}^{m-1}V,
\qquad
R\otimes\bigwedge^2W\otimes\operatorname{Sym}^{m-2}V,
\tag{RT27}
\]

with \(\dim V=5\), \(\dim W=2\). In characteristic zero, invariants preserve both the ordinary resolution and

\[
0\longrightarrow S_m^G
\longrightarrow B_m^G
\longrightarrow C_m^G\longrightarrow0.
\tag{RT28}
\]

The invariant reflexive module is determined by its restriction where the cover is étale. In a quotient-cotangent application, it is therefore the reflexive cotangent tower downstairs. The finite-length invariant quotient still must be retained. Equivariant duality uses the equivariant canonical module; an underlying trivialization of the Gorenstein canonical module must not silently discard its character.

Each positive Koszul term in (RT27) has quartic dimension. Cancellation of their virtual characters does not create an actual cubic short presentation, just as (RT6) does not split the local free resolution. The two actual routes isolated here are to control the map from the ordinary pullback to the reflexive pullback in (RT11), or to replace the varying MCM module \(X_m\) in (RT19) by a fixed finite collection with the needed multiplicity bound. Neither follows from the present duality calculation.

The exact unresolved algebraic family in this shortcut is thus \(V_m=\operatorname{coker}d_{2,m}^*\), equivalently its Matlis dual hull correction and its MCM representative. A proof of cubic cancellation must explain what happens to this family in an actual sequence. A disproof would require a genuine lower bound for \(\mu(B_m)\), for suitable Betti numbers, or for an invariant of all allowed fixed-module presentations; the quartic socle statement alone is insufficient. The cover-resolution construction cited at the start needs neither assertion.
