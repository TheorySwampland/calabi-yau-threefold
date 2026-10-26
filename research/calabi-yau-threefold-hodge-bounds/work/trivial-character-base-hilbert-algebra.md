# A trivial-character quartic block and its actual base Hilbert algebra

Date: 2026-10-27. Status: new identification of the finite controlling algebra, pending separate mathematical review. For a smooth selected elliptic block with trivial normal character, its intrinsic quartic contribution equals the length of the actual local Hilbert scheme of curves inside the complete degree-one base scheme. This Hilbert algebra is curvilinear and depends on the ambient base scheme, rather than on a choice of general canonical surface. Its length is not uniformly bounded here.

## Result

Use the actual minimum-selector source with $V\ge730$. Let

\[
B=\operatorname{Bs}|H|\subset X
\tag{1}
\]

be the complete scheme-theoretic base locus. Choose a general normal Du Val member $S\in|H|$ and its minimal resolution $\Sigma$. Suppose the selected fixed block is

\[
D=mE+\sum_{i=1}^{n}a_iR_i,\qquad
KE=1,\quad E^2=-1,\quad p_a(E)=1,
\quad n\ge1,
\tag{2}
\]

with $DR_i\le0$. Assume that $E$ and its isomorphic image in $X$ are smooth, and identify them. Put $N=n+1$ and let $p=E\cap R_1$. Suppose the actual normal character is trivial:

\[
T=K|_E\otimes\mathcal O_E(-p)\simeq\mathcal O_E.
\tag{3}
\]

Define the actual local Hilbert algebra

\[
\mathscr A_E=
\widehat{\mathcal O}_{\operatorname{Hilb}(B),[E]}.
\tag{4}
\]

The Hilbert functor here parameterizes embedded deformations of the reduced curve $E$ inside the fixed scheme $B$. Then $\mathscr A_E$ is Artin and

\[
\boxed{
\mathscr A_E\simeq\mathbf C[t]/(t^{b_E}),\qquad
\dim\mathcal Q(D)=b_E,
\qquad
\mathcal Q(D)\text{ is free of rank one over }\mathscr A_E.
}
\tag{5}
\]

The algebra in (4) is canonical; the coordinate $t$ and a generator of the free module in (5) are not. For $m=1$, one has $b_E=1$. For $m\ge2$,

\[
2\le b_E\le\min(m,N).
\tag{6}
\]

The result identifies a single block's intrinsic contribution. It becomes its direct contribution to $Q_4(R)$ when the full fixed scheme decomposes into the relevant disjoint blocks, by the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md). An attachment inside the full fixed scheme to another positive component is retained; no direct-sum decomposition across that attachment is asserted.

## The primitive controlling curve

For $1\le j\le N$, let $F_j\subset S\subset X$ be the symbolic multiplicity-$j$ structure on the image of $E$. At the unique end $A_{N-1}$ point, use

\[
S=(xy=z^N),\qquad E=(y,z).
\tag{7}
\]

The primitive structure is

\[
F_j=(y,z^j)\subset X\qquad(1\le j\le N).
\tag{8}
\]

Away from that point it is the usual multiple of the Cartier curve $E$ in the smooth surface. Its conormal filtration has successive quotients $T^i$; see [the primitive block calculation](primitive-fixed-block-mixed-product.md). Thus (3) makes $F_2$ a ribbon with trivial conormal line bundle.

Let $e_N$ be the largest $2\le j\le N$ for which $F_j$ has a global function $\epsilon$ generating its nilpotent ideal at every point. Equivalently, $\epsilon$ is a global transverse parameter with nonzero conormal class. The [trivial-character parameter theorem](trivial-character-quartic-algebra.md) gives

\[
\mathcal Q(D)\simeq\mathcal Q(F_b),\qquad
b=\min(m,e_N),
\tag{9}
\]

and the last space is free of rank one over

\[
H^0(F_b,\mathcal O_{F_b})\simeq\mathbf C[\epsilon]/(\epsilon^b).
\tag{10}
\]

The remaining task is to identify this algebra and $b$ with (4). This is an ambient statement about the actual base, rather than a formal neighborhood chosen independently of $X$.

## The Hilbert germ is isolated

The reduced support of $B$ has finitely many curve components, since $|H|$ has no fixed divisor. A reduced positive-dimensional Hilbert germ through $[E]$ would, after shrinking, parameterize smooth curves: smoothness is open in the universal flat family and holds at $E$. Every such curve inside $B$ must be one of those finitely many reduced components. Thus a family through $[E]$ is constant, a contradiction. Consequently

\[
\dim\mathscr A_E=0.
\tag{11}
\]

The local Hilbert scheme is of finite type, so its zero-dimensional completed local ring is an Artin algebra. This argument does not replace the Hilbert scheme by its reduction.

If $m=1$, the base is reduced at the generic point of $E$. A first-order embedded deformation contained in $B$ must therefore have zero normal section at that generic point. A normal section on the smooth integral curve then vanishes everywhere. Thus the Hilbert tangent space is zero and $\mathscr A_E=\mathbf C$, proving the $m=1$ case of (5).

Assume $m\ge2$ below.

## Exactly one base-preserving tangent

Every section of $H$ vanishes to order at least $m$ along $E$ as a divisor on $S$. Hence

\[
F_j\subset B\qquad(1\le j\le\min(m,N)).
\tag{12}
\]

The trivial-conormal ribbon $F_2$ has a global square-zero function generating its nilpotent ideal. Indeed that ideal is $\mathcal O_E$, and its constant section gives such a function. It makes $F_2$ a flat first-order embedded deformation of $E$ inside $B$ and supplies a nonzero tangent

\[
\eta\in T_{[E]}\operatorname{Hilb}(B)
\subseteq H^0(E,N_{E/X}).
\tag{13}
\]

The corresponding quotient $N_{E/X}^*\twoheadrightarrow\mathcal O_E$ is surjective at every point. Adjunction on the smooth Calabi–Yau threefold gives $\det N_{E/X}\simeq\mathcal O_E$, and therefore

\[
0\longrightarrow\mathcal O_E
\longrightarrow N_{E/X}^*
\longrightarrow\mathcal O_E
\longrightarrow0.
\tag{14}
\]

In particular, $\eta$ is nowhere zero. If (14) is nonsplit, its dual has exactly one global section, since the connecting map $H^0(\mathcal O_E)\to H^1(\mathcal O_E)$ is nonzero between one-dimensional spaces. Thus the Hilbert tangent space in (13) has dimension one.

If (14) splits, then $N_{E/X}\simeq\mathcal O_E^2$. Write $L_E=H|_E$, of degree one. The actual first derivative of any section of $H$ is a section of $N_{E/X}^*\otimes L_E$. A general containing member $S$ is smooth at the generic point of $E$, so at least one of these first derivatives is nonzero. Since $h^0(E,L_E)=1$, its contraction gives a nonzero linear map

\[
H^0(E,N_{E/X})\longrightarrow H^0(E,L_E).
\tag{15}
\]

Every base-preserving tangent lies in its kernel. That kernel is one-dimensional and contains $\eta$. Therefore in both cases

\[
\dim T_{[E]}\operatorname{Hilb}(B)=1.
\tag{16}
\]

An Artin local $\mathbf C$-algebra with one-dimensional tangent space is a quotient of $\mathbf C[[t]]$ by a nonzero ideal. Hence (11) and (16) give

\[
\mathscr A_E\simeq\mathbf C[t]/(t^{b_E}),\qquad b_E\ge2.
\tag{17}
\]

## The universal family is the symbolic thickening

Take the universal curve over $\operatorname{Spec}\mathscr A_E$. It is smooth over this Artin base, since it is flat and its only geometric fiber is the smooth curve $E$. Its tangent as a deformation in $X$ is the nowhere-zero section $\eta$.

Projection of this universal curve to $X$ is a closed immersion. To check this, complete at a point of $E$. The family has local algebra $\mathbf C[[u,t]]/(t^{b_E})$. A coordinate on $E$ lifts from $X$, and a normal function on $X$ maps to $t$ times a unit, because $\eta$ is nowhere zero. Formal inversion makes the completed local map from $X$ surjective. The projection is proper and has finite fibers, so it is finite; surjectivity of the completed local maps gives the asserted closed immersion.

Denote its image by $F$. This is a primitive Cohen–Macaulay multiplicity-$b_E$ curve, contained in $B$ and hence in $S$. On the normal surface $S$, its ideal is rank-one reflexive: the quotient is Cohen–Macaulay of dimension one, so the depth lemma gives depth two for the ideal at every closed point. It follows that this ideal is the unique divisorial ideal with generic multiplicity $b_E$ along $E$ and no other support. Thus

\[
F=F_{b_E}.
\tag{18}
\]

Since $F\subset B$, the generic base multiplicity gives $b_E\le m$.

The primitive structure also gives $b_E\le N$. Indeed, if $b_E=qN+r>N$, with $0<r<N$, its symbolic ideal in (7) is

\[
(y^{q+1},y^qz^r)\subset\mathcal O_S;
\tag{19}
\]

if $r=0$, it is $(y^q)$. For $b_E>N$, all these generators and the surface equation $xy-z^N$ have order at least two in the ambient smooth threefold. The resulting curve has embedding dimension three at the end point. The primitive family above has local algebra $\mathbf C[[u,t]]/(t^{b_E})$, of embedding dimension two there. This contradiction proves $b_E\le N$.

Finally, the universal parameter $t$ is a global transverse parameter on $F_{b_E}$. The definition of $e_N$ therefore gives

\[
b_E\le\min(m,e_N).
\tag{20}
\]

## The converse family and the algebra identification

Let $j\le\min(m,e_N)$. Restriction of a transverse parameter on $F_{e_N}$ gives one on $F_j$. The map

\[
F_j\longrightarrow\operatorname{Spec}\mathbf C[\epsilon]/(\epsilon^j)
\tag{21}
\]

is smooth and flat: locally the parameter generates the primitive nilpotent direction, and the reduced fiber is the smooth curve $E$. Equation (12) places the entire embedded family inside $B$. It defines a map from the Artin base in (21) to $\operatorname{Hilb}(B)$ with nonzero tangent. The induced map

\[
\mathscr A_E\longrightarrow\mathbf C[\epsilon]/(\epsilon^j)
\tag{22}
\]

is surjective, since its image contains a generator of the target maximal ideal modulo its square. Hence $j\le b_E$. Taking $j=\min(m,e_N)$ and using (20) gives

\[
\boxed{b_E=\min(m,e_N).}
\tag{23}
\]

The universal smooth proper genus-one family has direct image of its structure sheaf equal to the Artin base. Together with (18), this identifies $\mathscr A_E$ with $H^0(F_{b_E},\mathcal O_{F_{b_E}})$. Equations (9)–(10) now prove the length and free-module assertions in (5).

## Invariance and the remaining obstruction

The algebra $\mathscr A_E$ is defined by $X$, $H$, its complete base scheme and the reduced curve $E$. In particular, varying the general containing canonical surface while retaining the same smooth selected trivial-character branch cannot change this block contribution. Its expression as $\min(m,e_N)$ may involve a different presentation or transverse surface singularity, but it computes the same actual Artin length.

The ambient [semistable thickening theorem](elliptic-base-thickening-vanishing.md#vanishing-at-every-multiplicity) applies to (14): every actual subscheme set-theoretically supported on $E$ has $H^1(H)=0$, including arbitrary embedded points and nonprimitive thickness. Thus the determinant-$H$ atomic cohomology test gives no length bound for (4). A one-dimensional tangent space alone also gives no bound on the colength of an Artin ideal $(t^{b_E})$.

No sequence of actual minimum-selector sources with unbounded $b_E$ is constructed here. The finite algebra in (4) is an actual ambient object, but a uniform estimate for its length would require an additional geometric constraint on the base-preserving Hilbert obstruction or a deformation of the polarized source that reduces it while retaining the required selector properties.
