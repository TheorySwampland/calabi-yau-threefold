# The degree-two boundary and its finite return algebra

Date: 2026-11-01. Eighth-batch continuation from `32a76b3`. In the single-base-point fibre-classification sector, the original nodal union is the only degree-two Hilbert member containing its rational tail. The proper evaluation therefore has a finite residual return scheme, whose length is exactly the conductor correction. Degree two bounds its number of generators over each parameter DVR by two, but does not bound the lengths of those generators. A separate ribbon calculation excludes doubled elliptic boundary in the split non-two-torsion sector. These are new deductions pending separate mathematical review; no unrestricted Hodge bound is claimed.

## Retained scope

Let $X$ be the smooth strict projective CY threefold, and let $H$ be the actual ample minimum selector. Impose the single-base-point hypotheses of [elliptic-second-threshold.md](elliptic-second-threshold.md#rational-fibres-are-actual-threshold-one-curves):

$$
\operatorname{Bs}|H|=\{p\}\text{ reduced},\qquad
r=h^0(X,H)\ge11,\qquad V=H^3>9.
\tag{1}
$$

Retain the supplied smooth elliptic witness $C$, with $HC=1$ and acyclic normal bundle, and an actual rational first-image fibre $D$ satisfying

$$
HD=1,\qquad N_{D/X}=\mathcal O_D(-1)^{\oplus2},\qquad
C\cap D=\{p\}\text{ transversely}.
\tag{2}
$$

The inherited ordinary graph $G=\operatorname{Bl}_pX\to Y$ is small, its exceptional plane embeds into $Y$ and maps linearly into the raw image $Y_0$, and each positive-dimensional normalized fibre has full positive cycle degree at most one. The unique elliptic fibre is $C$; every other reduced positive-dimensional fibre is a smooth rational degree-one curve $D_j$. Distinct such source curves meet only at $p$, with distinct tangent directions. These are substantive hypotheses inherited through (1), not assertions for arbitrary polarizations.

As in [elliptic-surface-recovery.md](elliptic-surface-recovery.md), assume a genuine fixed-$X$ embedded Hilbert smoothing of

$$
E=C\cup D.
$$

Normalize the projective closure $B$ of its Hilbert component and normalize its universal surface, obtaining $f:U\to B$ and proper evaluation $e:U\to X$. Write $b_0\in B$ for the central parameter and $C_0+D_0$ for its central fibre. The previous note proves that $U$ is smooth near that fibre, $D_0^2=-1$, and evaluation is immersive along $D_0$. Its prime surface image is denoted by $S$.

Assume also

$$
H^2S>4.
\tag{3}
$$

Then evaluation is generically birational. In Picard rank one this follows already from (1): $HD=1$ makes $H$ numerically primitive, and $S\equiv aH$ for an integer $a\ge1$.

Every Hilbert member $Z_b$ has $H$-degree two and $\chi(\mathcal O_{Z_b})=0$. The boundary is not assumed reduced or Cohen–Macaulay. The normalization $U$ is an integral normal surface, hence is flat over the smooth curve $B$. Each fibre $F_b$ is a Cohen–Macaulay Cartier curve, its evaluation is finite onto its image, and

$$
(e^*H)F_b=2.
\tag{4}
$$

The finiteness on a fibre follows because the original universal fibre is an actual subscheme of $X$ and normalization is finite. Thus every component of $F_b$ has positive $e^*H$-degree. None of these statements identifies a boundary Hilbert member with a naively varying union of its separate component lifts.

## A degree-one curve through or away from the base

**Lemma.** An integral curve $A$ with $HA=1$ has one of the following two forms.

* If $p\notin A$, it is a smooth rational curve and the actual degree-one map restricts to an isomorphism onto a line.
* If $p\in A$, it is one of the normalized first-image fibres classified above: $C$ or a rational $D_j$.

**Proof.** Away from $p$, the complete source section space generates $H|_A$. If $A$ avoids $p$, the resulting morphism is finite, and its degree times the degree of its image is $HA=1$. Its image is therefore a line and the map has degree one. A finite birational morphism to the normal curve $\mathbf P^1$ is an isomorphism.

Suppose $A$ contains $p$. Choose a nonzero actual section on $A$. Its zero scheme has length one and contains $p$, so it generates the maximal ideal of $A$ at $p$; in particular $A$ is smooth there. Every other restricted section vanishes at the same simple point, and division by this section gives a global regular function. Thus the actual restriction space has dimension one and its divisor is $p$. The strict transform of $A$ is contracted by the normalized first map. The inherited full-fibre classification gives the assertion. $\square$

If $A$ avoids $p$, there is an actual section of $H$ vanishing on $D$ but not on $A$: the first image of $D$ is a point, while that of $A$ is a line. Its restriction to $A$ cuts length one and vanishes on $A\cap D$. Hence

$$
\operatorname{length}(A\cap D)\le1.
\tag{5}
$$

This scheme-theoretic estimate includes tangency and does not rely only on counting distinct points.

## No other boundary member contains the rational tail

**Theorem.** The only member of the proper Hilbert family whose support contains $D$ is the original reduced union $E=C\cup D$.

**Proof.** Let $Z$ be such a member and let $T\subset\mathcal O_Z$ be its maximal zero-dimensional subsheaf. This is an ideal, and the quotient is the structure sheaf of a pure Cohen–Macaulay curve $Z^{\rm pure}$. One has

$$
0=\chi(\mathcal O_Z)
=\chi(\mathcal O_{Z^{\rm pure}})+\operatorname{length}T.
\tag{6}
$$

Ampleness and integral degrees leave only the cycles $D+A$, where $A\ne D$ has degree one, and $2D$.

For cycle $D+A$, the pure curve is generically reduced. Its nilradical would be zero-dimensional, contrary to purity, so it is exactly the reduced union. If $A$ avoids $p$, (5) gives

$$
\chi(\mathcal O_{D\cup A})
=2-\operatorname{length}(D\cap A)\ge1.
$$

If $A$ contains $p$, the lemma makes it $C$ or another rational fibre. The latter meets $D$ only once and transversely, giving Euler characteristic one. The sole remaining possibility is $A=C$, for which the Euler characteristic is zero. Equation (6) then forces $T=0$ and $Z=E$.

For cycle $2D$, the pure curve is a ribbon on the smooth rational curve $D$. Its nilpotent ideal $J$ is a line bundle and is an actual quotient of the ambient conormal:

$$
N_{D/X}^*=\mathcal O_D(1)^{\oplus2}\twoheadrightarrow J.
$$

Indeed, the square of the nilpotent ideal is generically zero and therefore zero by purity; its rank-one torsion-free module on the smooth support is a line bundle. This is the usual Ferrand double-structure description, also recalled in [Amerik, *Some Remarks on Morphisms between Fano Threefolds*, proof of Lemma 2.1](https://ems.press/content/serial-article-files/25953?nt=1#page=7). The quotient forces $\deg J\ge1$. Consequently

$$
\chi(\mathcal O_{Z^{\rm pure}})
=\chi(\mathcal O_D)+\chi(J)=\deg J+2\ge3,
$$

again contradicting (6). This exhausts the possibilities. $\square$

Thus embedded or isolated points cannot repair the excluded rational boundary: they increase Euler characteristic. The proof uses the actual flat Hilbert family only through its constant degree and Euler characteristic; it never replaces it by a nonflat union construction.

## The remaining return is a finite scheme

**Proposition.** Scheme-theoretically near its support,

$$
\boxed{e^{-1}(D)=D_0\sqcup Z_{\rm ret},}
\tag{7}
$$

where $Z_{\rm ret}$ is a finite scheme, disjoint from the central fibre. Evaluation is finite over a neighborhood of $D$, and $D_0$ is not a component of the normalization conductor.

**Proof.** A positive-dimensional component of $e^{-1}(D)$ dominating $B$ would meet the central fibre by properness. Its intersection there must lie on $D_0$. But evaluation is immersive along $D_0$, and the inverse ideal of $D$ is locally the reduced principal ideal of $D_0$. A second, horizontal component is impossible.

Any other curve in $e^{-1}(D)$ must therefore be vertical. Its finite fibre evaluation maps it onto $D$, so its Hilbert member contains $D$, contrary to the theorem. Locally along $D_0$ the inverse scheme is already reduced; all residual support is consequently finite and disjoint. The central fibre itself embeds as $C\cup D$, so that residual support lies over parameters different from $b_0$.

A positive-dimensional evaluation fibre over a point of $D$ could not be vertical, because evaluation on each universal fibre is finite. It would then dominate $B$ and meet $D_0$, contradicting the same local immersion. Properness makes evaluation finite over a neighborhood of $D$.

There it is the finite normalization of $S$. At a general point of $D$, it has only the immersive central preimage. Hence $S$ is smooth at the general point of $D$ and its conductor has no component $D_0$. $\square$

Only finitely many parameters return to $D$. This does not assert that those parameters are boundary points: a different smooth degree-two elliptic member can still meet $D$ at an isolated point.

## The exact Artin length of the conductor correction

Put

$$
M=\operatorname{length}Z_{\rm ret}.
$$

**Theorem.** The correction in normalization adjunction is exactly this length:

$$
\boxed{SD=-1+M.}
\tag{8}
$$

In particular, if $\rho(X)=1$ and $S\equiv aH$, then

$$
\boxed{M=a+1\ge2.}
\tag{9}
$$

**Proof.** The smooth central surface branch along $D$ has normal line of degree $-1$: its normal sequence contains $N_{D/U}=\mathcal O_D(-1)$ inside $N_{D/X}=\mathcal O_D(-1)^{\oplus2}$. Locally in the completed regular threefold ring, factor the Cartier equation of $S$ into this smooth branch and the product of its other branches. No other factor contains $D$ by (7). The restriction to the central branch of the normalization conductor is precisely the residual factor. Its intersection with $D$ is the sum of the local intersection multiplicities of those residual surfaces with $D$.

Those multiplicities equal the lengths of the isolated inverse schemes in $U$. To see this even when a residual surface is singular, its local hypersurface ring is Cohen–Macaulay, and its finite normalization is a normal Cohen–Macaulay surface. The two local equations of $D$ form a parameter sequence on both rings. The finite normalization has generic rank one on every component, so multiplicity additivity equates their parameter multiplicities; Cohen–Macaulayness identifies those multiplicities with the corresponding quotient lengths. Summing over the residual preimages gives $M$.

Equivalently, in the previous normalization formula

$$
SD=-1+B_{\rm cond}D_0,
$$

the new boundary theorem proves $D_0\not\subset\operatorname{Supp}B_{\rm cond}$ and the preceding local calculation identifies $B_{\rm cond}D_0=M$. This proves (8), and $HD=1$ gives (9). $\square$

This removes the possible whole-copy conductor coefficient $b$ from the preceding batch. In this sector, every positive correction is an actual isolated return length.

## Degree two bounds generators, not contact exponents

For a return parameter $b\ne b_0$, choose a uniformizer $t$ of $B$ and let $A_b$ be the direct sum of all Artin local rings of $Z_{\rm ret}$ over $b$. Regard it as a finite torsion module over $\mathbf C[[t]]$.

**Theorem.** There is an invariant-factor decomposition

$$
\boxed{
A_b\simeq\bigoplus_{j=1}^{r_b}\mathbf C[[t]]/(t^{m_{bj}}),
\qquad r_b\le2,\quad m_{bj}\ge1.
}
\tag{10}
$$

Consequently

$$
\boxed{SD+1=M=\sum_{b,j}m_{bj}.}
\tag{11}
$$

**Proof.** Put $U_D=H^0(X,HI_D)$. Its curve base locus has support exactly $D$. Outside $p$, its base is the inverse image of the raw first-image point of $D$. Normalization has finite fibres; all positive-dimensional normalized first fibres meet the exceptional plane, and its raw map is an embedding. Thus no other contracted curve can have the same raw point. There are no additional base curves supported only at $p$.

For $b\ne b_0$, no component of $F_b$ evaluates onto $D$. Choose an actual section of $U_D$ avoiding the finitely many component images of $F_b$. Its pullback cuts a zero-dimensional divisor of length two on that Cohen–Macaulay fibre by (4). Since the section vanishes on $D$, this divisor contains the fibre of the return scheme. Hence

$$
\dim_{\mathbf C}(A_b/tA_b)\le2.
$$

The structure theorem for finite torsion modules over the parameter DVR gives (10), with that dimension equal to the number of invariant factors. Its total length gives (11). The bound two is aggregated over all return points at the same parameter, not repeated independently at each point. $\square$

The exponents in (10) measure contact in the family parameter, rather than just intersection length on the individual curve. A local calculation shows the distinction. In smooth threefold coordinates $(x,y,z)$ take the central branch $S_0=(z=0)$ and its curve $D=(y=z=0)$. For any $m\ge1$, a second smooth surface branch and a family on it are

$$
S_1=(z=x^m),\qquad
(s,t)\longmapsto(x,y,z)=(t,s,t^m),\qquad f(s,t)=t.
\tag{12}
$$

Its inverse ideal of $D$ is $(s,t^m)$, so its return algebra is $\mathbf C[[t]]/(t^m)$. The central curve of this second family nevertheless meets $D$ in one reduced point. Both surface parametrizations are immersive. Thus fibre intersection one and local immersion do not bound the exponent $m$.

This is a local mechanism, not a construction of a global polarized CY example with arbitrary $m$. It identifies exactly the missing input in an argument based only on the degree-two count.

Actual transversality of the returning surface branch to $D$ makes the corresponding return ring reduced: if $U$ is smooth at the return point and

$$
de(T_U)+T_D=T_X,
$$

the two equations of $D$ have independent linear parts upstairs. If every return is transverse, $M$ counts the actual return points, with at most two per parameter. No such transversality follows merely from the acyclicity of $N_{D/X}$.

## The conductor branch cannot remain globally separated

There is a further global restriction in Picard rank one. Let $\nu:\overline S\to S$ be the full finite normalization, and put $\mathcal Q=\nu_*\mathcal O_{\overline S}/\mathcal O_S$. Since $S$ is an ample Cartier divisor, the divisor exact sequence, CY Serre duality and Kodaira vanishing give

$$
H^1(S,\mathcal O_S)=0.
$$

Both $S$ and its normalization are integral projective surfaces, so their global functions are $\mathbf C$. The normalization sequence therefore implies

$$
\boxed{H^0(S,\mathcal Q)=0.}
\tag{12a}
$$

Write $Z_{\rm cond}\subset S$ and $D_{\rm cond}\subset\overline S$ for the conductor subschemes. The conductor square identifies $\mathcal Q$ with the quotient in

$$
0\to\mathcal O_{Z_{\rm cond}}
\to\nu_*\mathcal O_{D_{\rm cond}}\to\mathcal Q\to0.
$$

Thus (12a) gives an isomorphism of global function algebras

$$
\boxed{H^0(\mathcal O_{Z_{\rm cond}})
\simeq H^0(\mathcal O_{D_{\rm cond}}).}
\tag{12b}
$$

In particular their connected-component idempotents agree. A whole connected conductor component which is an ordinary double curve with two disjoint normalization copies is impossible: its target contributes one constant and its inverse contributes two. Any such local split branches must acquire further global connection, monodromy, or singularity. This restriction is not a bound for the Artin lengths in (10), but it prevents a local return model from being promoted to a disconnected global gluing without further geometry.

## A doubled elliptic boundary is also excluded in the split sector

Suppose additionally

$$
N_{C/X}=P\oplus P^{-1},\qquad P\ne\mathcal O_C,\qquad P^2\ne\mathcal O_C.
\tag{13}
$$

**Proposition.** No member of this smoothing component has cycle $2C$.

**Proof.** Remove its zero-dimensional subsheaf as above. The pure part is a ribbon with conormal line $J$, a quotient of $N_{C/X}^*$. Semistability gives $\deg J\ge0$, while Euler characteristic zero gives

$$
0=\deg J+\operatorname{length}T.
$$

Thus $T=0$, $\deg J=0$, and the split quotient forces $J=P$ or $P^{-1}$.

Such a ribbon has no reduced smoothing, including after lower-order locally trivial motion. Here is the deformation calculation. Its ribbon extension class lies in $H^1(C,T_C\otimes J)=H^1(C,J)=0$, so it is the split ribbon $\mathcal O_C\oplus J$. Locally its equation is $x^2=0$, giving

$$
\mathcal T_Z^1=J^{-2},\qquad
\mathcal T_Z^q=0\quad(q\ge2).
$$

Both $H^0(J^{-2})$ and $H^1(J^{-2})$ vanish by (13). Its tangent sheaf fits

$$
0\to T_C\otimes J\to T_Z\to\operatorname{At}(J)\to0,
$$

where $\operatorname{At}(J)$ is the sheaf of first-order operators on $J$ with scalar symbol. Its extension of $T_C$ by $\mathcal O_C$ splits because $\deg J=0$. The cotangent-complex local-to-global sequence therefore gives

$$
\operatorname{Ext}^1(L_Z,\mathcal O_Z)\simeq\mathbf C^2,
\qquad \operatorname{Ext}^2(L_Z,\mathcal O_Z)=0.
$$

The smooth two-dimensional local family of pairs consisting of an elliptic curve and a degree-zero line bundle produces split ribbons. Its Kodaira–Spencer map is the isomorphism from $H^1(\operatorname{At}(J))$ to the displayed tangent space. Its map to a smooth miniversal formal base is therefore an isomorphism of formal two-discs. Every formal deformation of this ribbon remains a ribbon. An actual flat smoothing would give a contrary formal deformation, so none exists. $\square$

This rules out double support on the selected elliptic curve; it does not classify all integral or nonreduced degree-two boundary members supported elsewhere.

## What remains after the boundary restriction

The new result is stronger than the preceding no-return criterion: whole additional copies of $D$ are now excluded from the actual proper family, including nonreduced and embedded-point boundary. The remaining correction is the finite return algebra (10), with the exact budget (11). In Picard rank one its length is $a+1$, so eliminating every return would contradict existence of the smoothing surface.

Neither the number of return parameters nor their invariant-factor exponents is bounded here. The local model (12) explains why a count of at most two points on an individual degree-two member cannot be substituted for that missing control. An argument that bounds the parameter contact, controls the actual incidence correspondence of the Hilbert component, or produces a useful source operation from its conductor is still needed. Persistent ambient incidence alone still does not supply the initial fixed-source smoothing, and the rational anticanonical surface conclusion remains unproved.
