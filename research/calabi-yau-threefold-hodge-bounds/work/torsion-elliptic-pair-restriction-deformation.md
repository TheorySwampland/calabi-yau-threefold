# Torsion elliptic curve and restriction deformation

Date: 2026-10-27. Status: a new restriction-map calculation and precise deformation alternative, conditional on the rank-zero normal form and actual first-jet surjectivity. The nontrivial torsion case has a unique persistent curve. In the trivial torsion case, a reduced relative Hilbert germ forces the curve to leave the complete base; failure of this escape leaves a specific nonreduced Hilbert alternative. No unconditional base removal or null-chain bound is obtained.

## Setting and result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be nef and big, and let $C\subset X$ be a smooth elliptic curve contained in the complete base locus of $|H|$. Put

$$
L=H|_C,\qquad \deg L=1,\qquad W=H^0(X,H),\qquad N=N_{C/X}.
$$

Assume

$$
N\simeq P^{\oplus2},\qquad P\in\operatorname{Pic}^0(C),\qquad P^2\simeq\mathcal O_C,
\tag{1}
$$

and that the actual first-jet map is surjective:

$$
j:W\twoheadrightarrow H^0(C,N^*\otimes L).
\tag{2}
$$

These hypotheses are supplied by the smooth rank-zero case in [Rank-zero base jet geometry](rank-zero-base-jet-geometry.md): there $N^*\otimes L\simeq\mathcal O_C(p)^{\oplus2}$, whose section space has dimension two, and the actual first jets have generic rank two. The large minimum-selector hypotheses are used to reach that setting; the deformation calculation below needs only the stated assumptions.

The conclusions are as follows.

* If $P\not\simeq\mathcal O_C$, every sufficiently small ambient deformation has a unique deformation of $C$. Whether this curve leaves the complete base is controlled by a separate holomorphic restriction map $\rho$, and its first derivative is given explicitly in (8).
* If $P\simeq\mathcal O_C$, every nonzero embedded first-order curve direction is detected by $d\rho$. A positive-dimensional actual Hilbert motion in the fixed $X$ therefore leaves the complete base.
* If $P\simeq\mathcal O_C$ and $[C]$ is isolated in $\operatorname{Hilb}(X)$, the relative Hilbert germ is finite flat over the smooth ambient deformation germ, of degree $\mu\ge4$. If every nearby actual curve remains in the complete base, the reduction of this relative Hilbert germ is exactly the ambient base, and the whole Hilbert germ is a nonreduced finite flat thickening of that section. In particular, a reduced relative Hilbert germ forces actual escape.

Leaving the complete base means that $C_t$ is no longer wholly contained in it. A degree-one elliptic curve still supplies an individual basepoint, as explained at the end.

## The actual family and restriction map

Take a sufficiently small projective Kuranishi family $\pi:\mathcal X\to B$ of $X$, with $B$ a smooth contractible analytic germ. Smoothness is Bogomolov–Tian–Todorov. The projective-family preparation and unique extension of line bundles are the ones used in [Small deformation closure](small-deformation-closure.md#local-source-family). They use $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ and openness of ampleness for an auxiliary ample line bundle.

Let $\mathcal H$ extend $H$. Nef-big vanishing gives $H^i(X,H)=0$ for $i>0$. After shrinking, cohomology and base change make $\mathcal E=\pi_*\mathcal H$ locally free with fiber $W$. One can also retain nefness and bigness: a generated positive multiple of $H$ remains generated after shrinking, and its cube is constant.

Let $\mathscr T\to B$ be the relative Hilbert germ at $[C]$, with universal curve $p:\mathcal C\to\mathscr T$. Shrink to the open locus where these curves are smooth and connected. Their genus and $\mathcal H$-degree are constant, so

$$
\mathcal F=p_*(\mathcal H|_{\mathcal C})
$$

is a line bundle and commutes with base change, including over nonreduced bases. The actual restriction homomorphism is

$$
\rho:\mathcal E|_{\mathscr T}\longrightarrow\mathcal F,
\qquad \rho_{[C]}=0.
\tag{3}
$$

Its zero scheme $\mathscr Z\subseteq\mathscr T$ is precisely the germ parametrizing curves lying scheme-theoretically in the complete base. Since (3) is zero at the central point, its derivative

$$
d\rho:T_{[C]}\mathscr T\longrightarrow
\operatorname{Hom}\bigl(W,H^0(C,L)\bigr)
\tag{4}
$$

is independent of the local trivializations of the two bundles.

## The exact derivative

Write $I=I_C$. The ideal sequence, the complete-base assumption, and $H^1(X,H)=0$ identify the connecting map as an isomorphism:

$$
\partial_L:H^0(C,L)\xrightarrow{\ \sim\ }H^1(X,I(H)).
\tag{5}
$$

Let $\mathcal A_H$ be the Atiyah sheaf of scalar-symbol first-order differential operators on $H$. Define $\mathcal A_{H,C}$ by requiring the symbol to preserve $I$. There are exact sequences

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal A_H
\longrightarrow T_X\longrightarrow0,
\qquad
0\longrightarrow\mathcal A_{H,C}\longrightarrow\mathcal A_H
\longrightarrow i_*N\longrightarrow0.
\tag{6}
$$

The tangent space of triples $(X,C,H)$ is $H^1(X,\mathcal A_{H,C})$. This is also the tangent space in (4), because the extension of $H$ is unique. The Atiyah description for $(X,H)$ is explained in [Chan–Suen, *A differential-geometric approach to deformations of pairs*](https://arxiv.org/abs/1406.6753); the curve-preserving version and its local gluing proof are given in [The Atiyah map for a persistent null elliptic curve](elliptic-restriction-atiyah-map.md#operators-preserving-the-curve). No degree-zero assumption on $H|_C$ is needed for (6).

For $s\in W=H^0(X,I(H))$, evaluation on $s$ gives an $\mathcal O_X$-linear map

$$
e_s:\mathcal A_{H,C}\longrightarrow I(H),\qquad D\longmapsto D(s).
\tag{7}
$$

With consistent Čech sign conventions, the desired formula is

$$
\boxed{
\partial_L\bigl(d\rho(\xi)(s)\bigr)=H^1(e_s)(\xi),
\qquad \xi\in H^1(X,\mathcal A_{H,C}).
}
\tag{8}
$$

To verify it, represent the first-order triple by transition operators $D_{ab}\in\mathcal A_{H,C}$. A global lift of $s$ as a section of the deformed $H$ exists because $H^1(X,H)=0$. Its local corrections $u_a$ satisfy $u_b-u_a=D_{ab}(s)$. The right side lies in $I(H)$, so the restrictions $u_a|_C$ glue to a section $\tau\in H^0(C,L)$. This is $d\rho(\xi)(s)$, and its connecting class is represented by $D_{ab}(s)$. Changing the global lift adds a section of $H$, whose restriction to $C$ is zero; thus $\tau$ is well defined. This proves (8).

There is a useful compatibility with an embedded tangent $v\in H^0(C,N)$. Let $\partial_C(v)\in H^1(X,\mathcal A_{H,C})$ be the boundary from (6). Evaluation on $s$ maps (6) to the ideal sequence defining (5): the right-hand map is contraction with $j(s)$, since the scalar and tangential terms of $D(s)$ vanish on $C$. Naturality of the connecting homomorphism therefore gives

$$
\boxed{
d\rho\bigl(\partial_C(v)\bigr)(s)=j(s)\mathbin{\lrcorner}v.
}
\tag{9}
$$

The possible common sign in (8)–(9) has no effect on the conclusions.

## Nontrivial torsion gives unique persistence

Suppose $P\not\simeq\mathcal O_C$. A nontrivial degree-zero line bundle on an elliptic curve has no cohomology, so

$$
H^0(C,N)=H^1(C,N)=0.
\tag{10}
$$

For the relative embedded deformation problem, the first group parametrizes changes between lifts and the second contains every obstruction. Indeed, lift the two local equations of the regular embedding across a small extension. Their differences give a Čech cocycle in $N$ tensored with the extension kernel; its vanishing is exactly the gluing condition. This is the same lifting argument used in [Persistence of isolated elliptic null curves](elliptic-null-curve-deformation-persistence.md#equal-tangent-and-obstruction-dimensions).

Consequently $\mathscr T\to B$ is formally étale at $[C]$, and after shrinking it is an isomorphism of analytic germs. Thus $C$ persists uniquely as an actual embedded curve over every small ambient deformation. The sequences (6) also identify

$$
H^1(X,\mathcal A_{H,C})\simeq H^1(X,\mathcal A_H)
\simeq H^1(X,T_X).
\tag{11}
$$

Formula (8) is therefore the explicit ambient derivative

$$
H^1(X,T_X)\longrightarrow\operatorname{Hom}\bigl(W,H^0(C,L)\bigr).
\tag{12}
$$

A nonzero value of (12) integrates to an actual curve in the smooth base $B$ along which $\rho\ne0$. However, (10) supplies no nonvanishing for (12). If (12) is zero, higher-order terms of $\rho$ can still give escape; if the full germ $\rho$ is zero, the unique persistent curve remains in the complete base. Unobstructedness of $X$ alone distinguishes none of these possibilities. In particular, a zero-dimensional ambient deformation germ provides no ambient direction at all.

## Trivial torsion detects every embedded direction

Now suppose $P\simeq\mathcal O_C$. Then

$$
H^0(C,N)\simeq\mathbf C^2,
\qquad H^0(C,N^*\otimes L)\simeq H^0(C,L)\otimes(\mathbf C^2)^*.
$$

Surjectivity in (2) and formula (9) show that

$$
\boxed{
d\rho|_{H^0(C,N)}\text{ is injective}.
}
\tag{13}
$$

Here $H^0(C,N)$ injects into the triple tangent space because every global Atiyah operator has zero normal symbol: $H^0(X,T_X)=0$ and the remaining operators are scalars.

It follows that the fiber $\mathscr Z_0$ has zero Zariski tangent space at $[C]$. Its local germ is therefore one reduced point. Any positive-dimensional reduced Hilbert germ in the fixed $X$ contains actual curves outside $\mathscr Z_0$, so it supplies a nearby elliptic degree-one curve which is not wholly in the complete base. This assertion does not integrate an arbitrary tangent vector: it uses an already positive-dimensional reduced Hilbert germ.

There is also a concrete sufficient condition making the entire pair germ smooth. Let

$$
\kappa_C:H^1(X,T_X)\longrightarrow H^1(C,N)
\tag{14}
$$

be the ambient-to-normal obstruction map. If $\kappa_C$ is surjective, then $\mathscr T$ is smooth and (13) yields actual escape.

For completeness, mark line bundles whose Chern classes form a basis of $H^1(X,\Omega_X^1)$. Their simultaneous Atiyah sheaf $\mathcal A_{\mathbf L}$ satisfies $H^2(X,\mathcal A_{\mathbf L})=0$: the map $H^2(X,T_X)\to H^3(X,\mathcal O_X)^{\oplus h^{1,1}}$ is an isomorphism, because its Serre-dual map sends the standard basis to those Chern classes. The curve-preserving sequence then gives

$$
H^2(X,\mathcal A_{\mathbf L,C})\simeq\operatorname{coker}\kappa_C.
$$

This group is a complete gluing obstruction space for the marked triple. Surjectivity of (14) makes it zero, and unique extension of the marked line bundles identifies that smooth triple germ with $\mathscr T$. This is the full-Picard argument of [The Atiyah map](elliptic-restriction-atiyah-map.md#the-remaining-curve-obstruction-after-full-picard-marking), applied to the present positive-degree restriction. Surjectivity of (14) remains an additional hypothesis.

## The isolated case and exact nilpotent alternative

Continue with $P\simeq\mathcal O_C$ and assume $[C]$ is isolated in $\operatorname{Hilb}(X)$. Put $R=\widehat{\mathcal O}_{B,0}$. The equal relative tangent and obstruction dimensions

$$
h^0(C,N)=h^1(C,N)=2
$$

give a presentation of the completed relative Hilbert ring

$$
A\simeq R[[x,y]]/(f,g),
\qquad \bar f,\bar g\in(x,y)^2.
\tag{15}
$$

The reductions have finite colength because the central Hilbert point is isolated. The regular-sequence and flatness argument in [Persistence of isolated elliptic null curves](elliptic-null-curve-deformation-persistence.md#the-complete-intersection-and-flatness-argument) therefore makes $A$ finite free over $R$, of rank

$$
\mu=\operatorname{length}\mathbf C[[x,y]]/(\bar f,\bar g).
\tag{16}
$$

The general obstruction equation bound used there is stated in [Starr's obstruction-theory talk, notes by Vakil, pp. 3–4](https://math.stanford.edu/~vakil/defthy/starr.pdf#page=3). Since the two equations have no linear term, the central algebra has graded-piece dimensions at least $1,2,1$ in degrees $0,1,2$: two quadratic initial forms cannot span all three quadratics in $x,y$. Thus

$$
\boxed{\mu\ge4.}
\tag{17}
$$

Let $J\subseteq A$ be generated by the coordinates of $\rho$. Equation (13) says that the central fiber of $A/J$ is $\mathbf C$. Since $A/J$ is finite over $R$, Nakayama's lemma makes the map $R\to A/J$ surjective. Hence

$$
A/J\simeq R/K
\tag{18}
$$

for some ideal $K\subseteq R$. The same argument on local analytic rings says that $\mathscr Z\to B$ is a closed immersion of germs.

Suppose there is no actual escape: every point of $\mathscr T$ sufficiently near $[C]$ lies in $\mathscr Z$. Then $V(J)=\operatorname{Spec}A$ at the level of germs. The finite flat positive-degree map $\mathscr T\to B$ is surjective, so (18) has support all of $B$. Since $B$ is reduced, $K=0$. Moreover, $A/J\simeq R$ is reduced and $J$ vanishes at every point, so $J$ is exactly the nilradical. Consequently

$$
\boxed{
\text{No actual escape}\quad\Longrightarrow\quad
\mathscr T_{\mathrm{red}}=\mathscr Z\simeq B,
\quad\mathscr T\to B\text{ finite flat of degree }\mu\ge4.
}
\tag{19}
$$

In particular, a reduced $\mathscr T$ forces escape. It is enough that the generic fiber of $\mathscr T\to B$ be reduced: a finite flat algebra over the domain $R$ embeds into its generic fiber, so reducedness of that fiber makes $A$ reduced.

The possibility in (19) is not removed by tangent and obstruction dimensions. For any $m,n\ge2$, the abstract deformation algebra

$$
A_{m,n}=R[[x,y]]/(x^m,y^n),
\qquad \rho=(x,y,0,\ldots,0)
\tag{20}
$$

is finite flat of degree $mn$, has two vertical tangent directions detected by $d\rho$, and satisfies $V(\rho)\simeq\operatorname{Spec}R=(\operatorname{Spec}A_{m,n})_{\mathrm{red}}$. Thus those data do not bound the nilpotent multiplicity. This is an algebraic model of the remaining gap, not a construction of a projective Calabi–Yau threefold satisfying the minimum-selector hypotheses.

## Semiregularity and the remaining requirement

The classical codimension-two semiregularity map has target

$$
H^1(C,N)\longrightarrow H^3(X,\Omega_X^1)=0.
\tag{21}
$$

The target and map are described in [Iacono–Manetti, *Semiregularity and obstructions of complete intersections*, introduction](https://arxiv.org/pdf/1112.0425#page=1). The vanishing here is Serre duality and $H^0(X,T_X)=0$, the latter also following from contraction with the Calabi–Yau volume form and $H^0(X,\Omega_X^2)=0$. Therefore semiregularity supplies no injectivity that would remove the two-dimensional obstruction space in the trivial-torsion case.

The remaining global requirement is now precise. For nontrivial $P$, one must control the actual restriction germ (3), for example by proving nonvanishing of (12). For trivial $P$, one can force escape by showing that the relevant relative Hilbert germ is reduced, or by proving surjectivity of (14); otherwise (19) is the exact persistent alternative. The normal form and first jets alone supply neither assertion and do not bound the multiplicity in (16), much less a separate null chain on a resolved surface.

Finally, even when $\rho_t\ne0$, its image is the unique section line of the degree-one bundle $L_t$. If that section vanishes at $q_t\in C_t$, every global section of $H_t$ still vanishes at $q_t$. Thus the proved escape changes an entire elliptic base curve into a curve meeting the base at one point; it does not assert that the whole linear system becomes basepoint-free.
