# Smooth gluing in horizontal type III

Date: 2026-10-27. Status: a new proof using the classification of simple contraction algebras, pending independent mathematical review. The partial contraction, the Hilbert-functor comparison, and the conductor descent are included explicitly. No uniqueness theorem for the geometry of divisorial contractions is assumed.

## Result

Let $f:X\to Y$ be a primitive type-III contraction from a smooth projective Calabi–Yau threefold, with exceptional prime $E$, reduced integral centre $B$, and generic transverse type $A_2$. Use the notation of [the horizontal normalization theorem](horizontal-type-iii-conductor-normalization.md):

$$
\nu:S\longrightarrow E,
\qquad
S\xrightarrow{q}B'\xrightarrow{\pi}\widetilde B\xrightarrow{\beta}B,
\qquad
\nu^*K_E=K_S+H+q^*A.
\tag{1}
$$

Thus $S$ is a smooth $\mathbf P^1$-bundle, $H$ is a section, $\pi$ is a connected double cover, $A\ge0$, and every ruling fibre maps isomorphically onto an embedded smooth rational curve in $X$.

Then

$$
\boxed{A=0,\qquad B\text{ is smooth}.}
\tag{2}
$$

The actual conductor image $D=\nu(H)$ is isomorphic to $B$. The surface $E$ has ordinary double crossings along $D$ away from the branch points of $B'\to B$, and ordinary pinch points at those branch points. In particular, with $g=g(B)$ and $g'=g(B')$,

$$
\boxed{
H^2=4g-g'-3,
\qquad E^3=7-4g-3g',
\qquad c_2(X)E=6g'-4g-2\ge-2.
}
\tag{3}
$$

One also has $-E^3\le2c_2(X)E$.

The argument is specific to the horizontal case because it uses an actual family of embedded ruling curves through every special ruling component. Such a family of reduced curves is absent for the special line in the known generic-$A_1$ cubic example.

## The actual Hilbert family

Put $L=\mathcal O_X(-E)$. The morphism

$$
(\nu,q):S\longrightarrow X\times B'
\tag{4}
$$

is proper and its restriction to every fibre of $q$ is a closed immersion, by the embedded-ruling statement in the normalization theorem. It is a closed immersion: it is finite, since $\nu$ is finite onto $E\subset X$; the cokernel of the corresponding map of coherent algebras vanishes on every fibre over $B'$, and hence vanishes by Nakayama's lemma. Its image is flat over $B'$ because $S$ is a projective-line bundle.

Consequently (4) defines a morphism

$$
\alpha:B'\longrightarrow\operatorname{Hilb}(X),
\qquad s\longmapsto R_s:=\nu(q^{-1}(s)).
\tag{5}
$$

All fibres have one fixed Hilbert polynomial for any ample polarization on $X$. The morphism is nonconstant. Its reduced image $T$ is an integral projective curve, and $\alpha:B'\to T$ is finite and birational. Indeed, if a general embedded ruling curve came from two distinct points of $B'$, then a general point of $E$ would have two preimages under the finite birational normalization map $\nu$.

The family also gives deformations of $\mathcal O_{R_s}(-1)$: restrict $\nu^*L^{-1}$ to (4) and push it forward. This sheaf is flat over $B'$, and its restriction to $R_s$ is $\mathcal O_{R_s}(-1)$. Different supports give nonisomorphic sheaves, so this is a nonconstant reduced deformation family.

## Isolating one ruling component

Fix a ruling curve $R=R_s$ and put $b=f(R)$. Complete the target at $b$ and base change $X$ accordingly. Write $R_1,\ldots,R_n$ for the irreducible components of the reduced closed fibre, with $R_1=R$.

[Van den Bergh, Lemmas 3.4.3 and 3.4.5, pp. 12–13](https://arxiv.org/pdf/math/0207170#page=12), apply to this projective morphism over a complete local ring: $\mathbf Rf_*\mathcal O_X=\mathcal O_Y$ and all fibres have dimension at most one. They identify the Picard group with the multidegrees on the $R_i$ and show that every nonnegative multidegree is represented by a generated line bundle. Choose $N$ with

$$
NR_1=0,\qquad NR_i=1\quad(i>1).
\tag{6}
$$

The generated morphism of $N$, followed by Stein factorization, gives a projective factorization

$$
X\xrightarrow{g}Z\xrightarrow{h}\operatorname{Spec}\widehat{\mathcal O}_{Y,b},
\tag{7}
$$

with $Z$ normal. The reduced fibre of $g$ over $p=g(R)$ is exactly $R$. Its positive-dimensional components are precisely the curves in the original closed fibre of $N$-degree zero. There are no additional isolated points in this fibre, because the fibres of $g$ are connected. Every fibre of $g$ has dimension at most one, since it is contained in a fibre of $f$.

Both maps in (7) are crepant. Choose a local generator of the target canonical line and view it as a rational three-form on all three spaces. Its divisor on smooth $X$ is zero. Since a birational map between normal spaces is an isomorphism at the generic point of a target divisor, its divisor on $Z$ is also zero. Thus $K_Z=0$ is Cartier, and $g$ and $h$ are crepant. In particular $Z$ is canonical and has rational singularities.

The intermediate space $Z$ has cDV singularities. This is the crepant-partial-resolution consequence of [Reid, *Minimal Models of Canonical 3-Folds*, Theorem 1.14 and its proof, p. 142](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=12). In that source, the word “small” is used for the bound on fibre dimension; the theorem covers the present divisorial situation.

After completing $Z$ at $p$, (7) is therefore a smooth simple crepant contraction in the sense of Brown–Wemyss Definition 9.1: its target is complete local cDV and its reduced closed fibre is one smooth $\mathbf P^1$. The moving family through $R$ is still present in its formal neighbourhood. Since the pullback of $N$ has constant degree zero on that family, $g$ contracts the nearby members as well. Hence this simple contraction contracts a divisor to a curve.

## The reduced Hilbert germ of a moving curve

Let $\mathcal A$ be the contraction algebra of the simple contraction just constructed. [Donovan–Wemyss, *Contractions and Deformations*, Setup 3.1, Notation 3.8 and Theorem 3.9](https://arxiv.org/pdf/1511.00406#page=9), apply to projective birational maps of noetherian integral normal complex schemes with $\mathbf Rg_*\mathcal O_X=\mathcal O_Z$ and fibres of dimension at most one. These hypotheses hold here; the vanishing follows from rationality of $Z$. For the single object $\mathcal O_R(-1)$, the theorem prorepresents its deformation functor by $\mathcal A$. Its commutative restriction is the flat-sheaf deformation functor: the exactness condition and identification of the central fibre are specified in [their earlier Definition 2.4](https://arxiv.org/pdf/1309.0698#page=9). It is consequently prorepresented by $\mathcal A^{\mathrm{ab}}$.

These are the embedded Hilbert deformations of $R$. Here is the comparison in this setting. Tensoring by the ambient line bundle $L$ identifies deformations of $\mathcal O_R(-1)$ with deformations of $\mathcal O_R$. If $\mathcal M$ is an Artin-flat sheaf deforming $\mathcal O_R$, the equalities

$$
H^0(R,\mathcal O_R)=\mathbf C,
\qquad H^1(R,\mathcal O_R)=0
\tag{8}
$$

show, by induction on small extensions of the Artin base, that $H^0(\mathcal M)$ is free of rank one and its generator lifts $1$. The evaluation map from the ambient structure sheaf to $\mathcal M$ is surjective by Nakayama. Its kernel is the intrinsic annihilator ideal $\operatorname{Ann}(\mathcal M)$, and $\mathcal M$ is the structure sheaf of the resulting flat embedded subscheme. Changing the generator multiplies it by a unit and does not change this ideal. Conversely, a flat embedded deformation gives its structure sheaf. These constructions commute with base change.

Thus

$$
\widehat{\mathcal O}_{\operatorname{Hilb}(X),[R]}
\simeq\mathcal A^{\mathrm{ab}}.
\tag{9}
$$

The use of the partial contraction does not restrict the formal deformation problem. If an Artin-flat deformation $\mathcal M$ has base maximal ideal $\mathfrak n$, then $\mathfrak m_p\mathcal M\subseteq\mathfrak n\mathcal M$, because $\mathfrak m_p$ annihilates its central fibre. Thus $\mathfrak m_p^r\mathcal M=0$ once $\mathfrak n^r=0$. Every such deformation lies in the formal neighbourhood used above. The same observation for $b\in Y$ identifies it with the deformation problem in the original $X$.

[Brown–Wemyss, *The Classification of Smooth 3-Fold Flops*, Corollary 9.4(2)](https://arxiv.org/pdf/2610.31073#page=46), classify the contraction algebras of smooth simple crepant divisor-to-curve contractions. Their possible potentials are

$$
x^2,\qquad x^2y+\varepsilon y^{2m-1}\ (m\ge2, \varepsilon\in\{0,1\}),
\qquad x^3+xy^3.
\tag{10}
$$

This statement classifies the algebras; no identification of the geometric contraction from its algebra is used. Abelianizing the cyclic derivatives in (10) gives

$$
\begin{array}{c|c}
\text{potential}&\mathcal A^{\mathrm{ab}}\\ \hline
x^2&\mathbf C[[y]]\\
x^2y&\mathbf C[[x,y]]/(xy,x^2)\\
x^2y+y^{2m-1}&\mathbf C[[x,y]]/(xy,x^2+(2m-1)y^{2m-2})\\
x^3+xy^3&\mathbf C[[x,y]]/(3x^2+y^3,xy^2).
\end{array}
\tag{11}
$$

The last two rings are Artinian: the third has $y^{2m-1}=0$, and the fourth has $y^5=0$. They cannot admit a nonconstant morphism from a reduced formal curve. The actual family (5) excludes them. Each of the first two rings has reduced quotient $\mathbf C[[y]]$.

Therefore the reduced Hilbert germ at every ruling curve $R$ is a single smooth curve:

$$
\boxed{
\left(\widehat{\mathcal O}_{\operatorname{Hilb}(X),[R]}\right)_{\mathrm{red}}
\simeq\mathbf C[[y]].
}
\tag{12}
$$

Possible nilpotents in the second ring of (11) are retained. The conclusion concerns its reduction and does not assert smoothness of the whole Hilbert scheme.

## The vertical conductor vanishes

Since $T$ in (5) is a reduced curve contained in the Hilbert scheme, (12) makes $T$ smooth at every point $[R]$ in its image. The finite birational map $B'\to T$ is consequently an isomorphism. In particular:

* Exactly one ruling fibre has image equal to a given curve $R$.
* The first-order deformation of $R$ obtained by moving its parameter in $B'$ is nonzero.

The second assertion is a nonzero section of the normal bundle $N_{R/X}$. At the generic point of $R$ this section is nonzero. Since the restriction of $\nu$ to its ruling fibre is already an immersion, the differential of $\nu:S\to X$ has rank two at that generic point.

There is only one normalization branch above the generic point of $R$, by the first assertion, and its residue-field map is an isomorphism. A transverse local plane-curve equation for the Cartier surface $E\subset X$ is therefore unibranch with a normalized parameter having nonzero first derivative. Such a plane curve is smooth: one of its ambient coordinates is a uniformizer. Thus $E$ is normal at the generic point of $R$.

Every possible vertical conductor component has such a ruling curve as image. None can occur, proving $A=0$ in (2).

This is where the actual embedding in the smooth threefold matters. Numerical ruling classes alone would not produce (5), the nonzero Hilbert tangent, or the rank-two differential.

## Descent to the centre

We give the descent step in a form that also applies before $A$ is known to vanish. Let $C=\widetilde B$. Define the smallest effective divisor $A_C$ on $C$ satisfying

$$
\pi^*A_C\ge A.
\tag{13}
$$

Over an unramified point its coefficient is $\max(m_1,m_2)$, where $m_1,m_2$ are the two coefficients of $A$; over a ramified point it is $\lceil m/2\rceil$. Then

$$
\boxed{\mathcal O_C(-A_C)\subseteq\mathcal O_B.}
\tag{14}
$$

Indeed, pull a local section of $\mathcal O_C(-A_C)$ back to $S$ and regard it as a rational function on $E$. At the generic horizontal conductor point it descends because it comes from $\mathbf C(B)$ and is invariant under the double-cover involution. At every generic vertical conductor point it vanishes to at least the actual conductor order on each normalization branch, by (13), so it belongs to the conductor and descends there as well. It is regular at every other codimension-one point because normalization is an isomorphism there. The Cartier surface $E$ satisfies $S_2$, so codimension-one regularity implies regularity on $E$. Finally $p_*\mathcal O_E=\mathcal O_B$, for $p=f|_E$, proves (14).

The ideal in (14) is stable under multiplication by $\mathcal O_C$, so it is contained in the curve conductor. Thus, independently of (2),

$$
\deg A\ge\deg A_C\ge c_B,
\tag{15}
$$

where $c_B$ is the colength of the centre conductor in $\mathcal O_C$. The [type-two centre estimate](cdv-centre-type-two.md#the-full-vertical-chern-floor) further gives $c_B\ge\tfrac32\delta$, with $\delta=p_a(B)-g(C)$. This argument uses generic horizontal compatibility and $S_2$; it does not push the surface conductor, whose pushforward is zero in the horizontal case.

Now $A=0$ gives $A_C=0$. Equation (14) then yields $\mathcal O_C\subseteq\mathcal O_B$, so $B=C$ is smooth.

## The actual conductor identification

With $A=0$, the conductor on $S$ is the reduced smooth section $H$. The conductor quotient on $E$ is reduced, since it embeds into $\nu_*\mathcal O_H$. Its support is the integral curve $D=\nu(H)$. The map $D\to B$ is finite and birational: this is true generically for an $A_2$ fibre, and $D$ is the finite image of $H$, which is finite over $B$. Because $B$ is normal, $D\to B$ is an isomorphism.

The conductor square recovers $\mathcal O_E$ as

$$
\mathcal O_E
=\nu_*\mathcal O_S\times_{\nu_*\mathcal O_H}\mathcal O_B.
\tag{16}
$$

At an unramified point, the two formal normalization branches give the ordinary double-crossing ring $\mathbf C[[u,v,z]]/(uv)$. At a ramified point choose parameters $s,u$ on $S$ with $H=(u=0)$ and base coordinate $z=s^2$. The ring in (16) is

$$
\{a(s,u):a(s,0)\in\mathbf C[[s^2]]\}
=\mathbf C[[u,su,s^2]]
\simeq\frac{\mathbf C[[y,x,z]]}{(x^2-y^2z)}.
\tag{17}
$$

This is an ordinary pinch point. These are the actual completed local rings, including the conductor, rather than identifications of their reduced supports only.

## The conductor self-intersection

The established local rings permit the blowup of the smooth curve $D\subset X$. Write

$$
\rho:W=\operatorname{Bl}_D X\longrightarrow X,
\qquad F=\operatorname{Exc}(\rho).
$$

The strict transform of $E$ is $S$, and $S\cap F=H$. The node and pinch charts give

$$
\rho^*E=S+2F,\qquad K_W=F.
\tag{18}
$$

Viewed on the ruled surface $F\to D\simeq B$, the curve $H$ is a double section of genus $g'$. Ruled-surface adjunction gives

$$
H_F^2=4g'-8g+4.
\tag{19}
$$

Adjunction for the complete-intersection curve $H=S\cap F$ in $W$ then yields

$$
2g'-2=(S+2F)H=H_F^2+2H_S^2,
\qquad H_S^2=4g-g'-3.
\tag{20}
$$

Substitution into the exact normalization identities proves (3). Riemann–Hurwitz gives $g'\ge2g-1$; when $g=0$, also $g'\ge0$. Hence $6g'-4g-2\ge-2$. Finally

$$
E^3+2c_2(X)E=3(3g'-4g+1)\ge0,
\tag{21}
$$

which is the asserted cube inequality.

The only classification input in the conductor-vanishing proof is the list of simple contraction algebras in (10). The proof does not use the disproved unrestricted smooth-centre assertion, nor the conjectural uniqueness of a divisorial contraction with a given algebra.
