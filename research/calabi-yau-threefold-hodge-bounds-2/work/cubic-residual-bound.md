# Cubic boundedness from a canonical normalization

Date: 2026-10-28. Status: new conditional boundedness and canonical-volume theorem, with complete derivations below, pending separate mathematical review. This continues the unit at commit d8741b3. It proves a substantial general-type subcase; it does not prove that every cubic map satisfies its singularity condition.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $K\subset F$ be a finite subfield whose smooth projective models are rationally connected. Let $L/K$ be the normal closure, and set

$$
e=[F:K],\qquad G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F).
\tag{1}
$$

The normalization in the next theorem is specifically

$$
q:Z=\operatorname{Norm}_{L}(X)\longrightarrow X.
\tag{2}
$$

It is the finite normalization of the **original smooth Calabi–Yau source** in its normal-closure field, not the canonical model of $L$.

**Theorem A.** Fix $M\ge1$. Suppose $e\le M$ and $Z$ in (2) has canonical singularities. Then the following bounds depend only on $M$.

* The source $X$ is birationally and Hodge bounded.
* The canonical volume of the normal closure satisfies $\operatorname{vol}(L)\le W(M)$.
* If $\kappa(L)=3$, the geometric genus of $L$, and hence that of any intermediate field, is bounded.

The theorem covers branched normal closures of general type. No bound for a branch degree, sign multiplicity, polarization, Picard number, or horizontal fixed divisor is assumed.

For a non-Galois cubic map, $G=S_3$ and $H=C_2$. The normalization (2) is a normal Gorenstein double cover with a reduced branch divisor $B$ on $X$.

**Corollary A.** All non-Galois degree-three rational maps from strict smooth Calabi–Yau threefolds to rationally connected threefolds for which

$$
\boxed{(X,\tfrac12B)\text{ is klt}}
\tag{3}
$$

have uniformly Hodge-bounded sources and uniformly bounded normal-closure canonical volume. In their general-type branch, the sign multiplicity $p_g(L^{A_3})$ is uniformly bounded.

The proof of (3)'s equivalence to the canonical hypothesis appears below. In particular, simple-normal-crossing reduced $B$ satisfies the criterion, but the criterion permits any singular branch divisor with log canonical threshold strictly greater than $1/2$.

Two further conclusions concern irregular normal closures.

* A canonical double cover of a strict smooth Calabi–Yau threefold with positive irregularity forces an actual fibration of the original $X$ onto $\mathbf P^1$.
* In the cubic setting, if $q(L)=1$ and $A_3$ acts nontrivially on the Albanese elliptic curve, then, **without assuming (3)**,

$$
(q,h^{2,0},p_g)(L)=(1,0,3),\qquad
(q,h^{2,0},p_g)(L^{A_3})=(1,0,1).
\tag{4}
$$

The latter is a sign-multiplicity bound in a remaining noncanonical sector. It does not by itself bound its canonical volume or source Hodge sum.

## A nonextracting Calabi–Yau model

The following elementary observation supplies the source side of the argument.

**Lemma.** Let $\phi:X\dashrightarrow T$ be a birational contraction to a normal projective variety, in the sense that every prime divisor of $T$ is represented by a prime divisor on smooth $X$. If $K_X\simeq\mathcal O_X$, then $T$ has canonical singularities and a Cartier canonical divisor equal to zero.

Fix a nowhere-zero rational top form $\Omega_X$. It has order zero at every prime represented on $X$, hence at every prime of $T$. Thus its canonical Weil divisor on $T$ is exactly zero and is Cartier. On a common resolution, the pullback of $\Omega_X$ is regular because it comes from smooth $X$. Every divisorial valuation $v$ therefore satisfies

$$
A_T(v)=1+\operatorname{ord}_v\Omega_X\ge1.
\tag{5}
$$

This proves the lemma. In particular, a nonextracting log minimal-model program followed by a birational semiample contraction cannot introduce a noncanonical underlying Calabi–Yau source.

## Canonical rings and the quotient by the source stabilizer

Assume first that $\kappa(L)=3$ and that $Z$ in (2) is canonical. Write $\Delta$ for the divisorial branch boundary of the Galois cover $q$, with coefficient $1-1/r$ at a branch component of inertia order $r$. Using the source form to choose $K_X=0$, finite ramification gives

$$
K_Z=q^*(K_X+\Delta)=q^*\Delta.
\tag{6}
$$

The finite-cover discrepancy formula is

$$
A_Z(w)=r(w/v)A_{X,\Delta}(v).
\tag{7}
$$

Canonical singularities upstairs imply that $(X,\Delta)$ is klt. Because canonical forms on a resolution extend exactly from a canonical variety, the canonical ring of a smooth projective model of $L$ agrees with the reflexive canonical ring of $Z$. In particular $K_Z$ is big, so $\Delta$ is big by (6).

For every sufficiently divisible $m$, $m\Delta$ is Cartier and

$$
\boxed{H^0(Z,mK_Z)^H=H^0(X,m(K_X+\Delta))=H^0(X,m\Delta).}
\tag{8}
$$

Here is the equivariance in (8). The actual form $q^*\Omega_X$ is $H$-invariant and has canonical divisor equal to the ramification divisor $R=q^*\Delta$. Hence the identification $\mathcal O_Z(mK_Z)=q^*\mathcal O_X(m\Delta)$ uses the natural pullback linearization; there is no omitted character twist. Projection formula and $(q_*\mathcal O_Z)^H=\mathcal O_X$ give (8). Passing to a common Veronese handles all denominators.

Let $Y_{\mathrm{can}}$ be the canonical model of $L$. Its canonical ring carries the full $G$-action, so this action is regular on $Y_{\mathrm{can}}$. Taking finite-group invariants in the canonical ring and using (8) gives

$$
\boxed{
Y_{\mathrm{can}}/H
=
\operatorname{Proj}R(X,K_X+\Delta)
=:T.
}
\tag{9}
$$

The supplied ordinary minimal-model theorem and log abundance construct this log canonical model by a nonextracting program from the effective klt pair $(X,\Delta)$, followed by the birational contraction of its big semiample adjoint. Thus $X\dashrightarrow T$ is a birational contraction. By the lemma,

$$
K_T=0\text{ is Cartier},\qquad T\text{ is canonical},
\qquad
\text{every prime of }T\text{ is represented on }X.
\tag{10}
$$

The supplied inputs are *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, [Corollary cor:ordinary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and *Log abundance in characteristic zero*, the same date, [Theorem thm:main](../input/openai/log-abundance/sections/introduction.tex), both at source commit 1581d4cbdd69a0faf34b2089614fe2a814316a6a. They are applied directly to their ordinary effective-boundary scope.

The canonical hypothesis on (2) is used in identifying the smooth canonical ring with the ring on $Z$. Merely observing that $L$ has a canonical model would not justify (8)–(9).

## The effective rationally connected norm pair

Form the further quotient

$$
Q=Y_{\mathrm{can}}/G.
$$

Its field is $K$, so it is rationally connected. The subgroup inclusion gives a finite map

$$
p:T=Y_{\mathrm{can}}/H\longrightarrow Q,
\qquad \deg p=e.
\tag{11}
$$

Apply the norm construction with the nowhere-zero canonical form on $T$. At a prime of $Q$, let $r_i,f_i$ be the ramification and residue degrees of the primes of $T$ above it. The norm boundary has coefficient

$$
\gamma=1-\frac1e\sum_i f_i.
\tag{12}
$$

Since $\sum_i r_if_i=e$, this coefficient is nonnegative, is at most $1-1/e$, and, if positive, is at least $1/e$. The norm identity and its valuation version give

$$
e(K_Q+\Gamma)\sim0,
\qquad
A_{Q,\Gamma}(v)=\frac1e\sum_{w_i\mid v}f_iA_T(w_i)\ge\frac1e.
\tag{13}
$$

The last inequality uses the canonical singularities and Cartier canonical divisor of $T$, not smoothness of $T$. Thus $(Q,\Gamma)$ is a rationally connected $1/M$-lc log Calabi–Yau pair whose positive coefficients are at least $1/M$.

For clarity, $\Gamma$ is nonzero in the present general-type case. Let $\Theta$ be the branch boundary for the full Galois map

$$
\pi:Y_{\mathrm{can}}\longrightarrow Q.
$$

At a target prime with full inertia order $r$, its coefficient is $1-1/r$. The partial ramification indices $r_i$ in (12) divide $r$, so

$$
\Gamma\le\Theta.
\tag{14}
$$

Moreover,

$$
\boxed{\operatorname{Supp}\Gamma=\operatorname{Supp}\Theta.}
\tag{15}
$$

Indeed, $\gamma=0$ means that every $r_i=1$. The inertia group then acts trivially on the coset set $G/H$. The kernel of this action is the core of $H$, which is trivial because $L$ is the normal closure of $F/K$. Hence the full inertia is trivial. The reverse implication is immediate. If $\Gamma=0$, then $\Theta=0$ and $K_{Y_{\mathrm{can}}}=\pi^*K_Q$ is torsion by (13), contradicting general type.

[Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6 and Definition 2.4, arXiv:1804.09127v2](https://arxiv.org/pdf/1804.09127) therefore make these pairs log bounded modulo flops. In particular, there is a bounded normal projective model $Q'$ isomorphic to $Q$ in codimension one, with a very ample Cartier divisor $A$ satisfying

$$
A^3\le v(M).
\tag{16}
$$

The strict transform of the reduced support of $\Gamma$ also belongs to a bounded family.

## Source movable volume and Hodge bound

Normalize $Q'$ in $F$, obtaining $p':T'\to Q'$. The codimension-one isomorphism of the targets identifies every prime of $T'$ with a prime of $T$. By (10), all of these primes are represented on $X$.

Transfer the ample generated Cartier divisor $(p')^*A$ to its integral movable trace $D$ on smooth $X$. The same prime-divisor section test as in [the extraction-support theorem](extraction-support-bound.md) gives

$$
R(X,D)=R(T',(p')^*A),
\qquad
\operatorname{vol}_X(D)=eA^3\le Mv(M).
\tag{17}
$$

The inclusion from right to left comes from pulling back generated sections on a common resolution and pushing their effective divisors to $X$. For the opposite inclusion, every prime inequality on $T'$ is present on $X$. Additional source primes impose no extra restriction on sections already regular on $T'$.

The inherited [movable-volume boundedness theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) gives the claimed birational and Hodge bounds. This finishes the new general-type part of Theorem A. If $\kappa(L)\le2$, the source bound already follows from [the non-general-type normal-closure theorem](non-general-type-normal-closure.md), without needing the canonical assumption in (2).

## Bounding the normal-closure volume itself

The bounded reduced support in (16) also gives an actual canonical-volume bound. Put

$$
E=\Theta-\Gamma.
$$

Equations (13)–(15) show

$$
0\le E\le(\operatorname{Supp}\Gamma)_{\mathrm{red}},
\qquad
K_{Y_{\mathrm{can}}}
=\pi^*(K_Q+\Theta)
\sim_{\mathbf Q}\pi^*E.
\tag{18}
$$

Write $E'$ for the strict transform on $Q'$ and let $Y'$ be the normalization of $Q'$ in $L$. The map $Y'\dashrightarrow Y_{\mathrm{can}}$ is an isomorphism in codimension one: finite maps preserve the codimension of the complements of the common open target. Hence their reflexive pluricanonical section spaces are equal.

No assertion that $Y'$ is canonical is needed here. Its **reflexive section ring** is being compared with the actual canonical model, not identified with the canonical ring of an arbitrary resolution by a singularity-free argument.

Log boundedness of the support provides a uniform integer $d(M)$ and an effective Cartier divisor

$$
C'\in|d(M)A|,
\qquad E'\le C'.
\tag{19}
$$

To see this directly, use a projective bounded family for the normal models and their reduced support, stratify it so the support ideals are flat, and choose a common sufficiently large twist that generates these ideals. A nonzero section gives a bounded-degree hypersurface containing the entire reduced support. Its coefficient at every support prime is at least one, which suffices for (19).

Let $\pi':Y'\to Q'$ be the finite map. Its codimension-one ramification formula and the norm relation give

$$
K_{Y'}\sim_{\mathbf Q}(\pi')^*E'.
$$

For sufficiently divisible $m$, (19) therefore injects its reflexive canonical sections into the sections of $m(\pi')^*C'$. Since the latter is an ample Cartier divisor and $|G|\le e!\le M!$,

$$
\begin{aligned}
\operatorname{vol}(L)
&=\operatorname{vol}(Y_{\mathrm{can}},K_{Y_{\mathrm{can}}})\\
&\le \bigl((\pi')^*C'\bigr)^3\\
&=|G|\,d(M)^3A^3\\
&\le M!\,d(M)^3v(M)=:W(M).
\end{aligned}
\tag{20}
$$

When $\kappa(L)\le2$ the canonical volume is zero, so the same bound applies.

In the non-Galois cubic case, let $B_2,B_3$ denote the reduced full-inertia-two and full-inertia-three divisors on $Q$. Since $T\to Q$ is now a finite canonical Calabi–Yau cover with no extracted source prime,

$$
\Gamma=\frac13B_2+\frac23B_3,\qquad
\Theta=\frac12B_2+\frac23B_3,\qquad
\boxed{E=\frac16B_2.}
\tag{21}
$$

Thus the transposition branch alone controls the general-type canonical volume on this canonical model. Unlike the analogous formula on an arbitrary original normalization, (21) is now attached to an actual canonical model and bounded branch support.

For completeness, bounded volume also bounds the sign multiplicity in this general-type subcase. Let $r_3$ be a uniform birational pluricanonical multiple for smooth threefolds of general type, supplied for example by the global-quotient effective-birationality theorem with trivial group in [Hacon–McKernan–Xu, Theorem 1.4](https://arxiv.org/pdf/1011.1464). The nondegenerate birational image of $|r_3K|$ has degree at most $r_3^3W(M)$. A nondegenerate threefold in $\mathbf P^N$ has degree at least $N-2$. Consequently

$$
p_g(L)\le h^0(r_3K_L)\le r_3^3W(M)+3,
\qquad
p_g(L^{A_3})\le p_g(L).
\tag{22}
$$

The first inequality uses multiplication by a power of a nonzero canonical form pulled from $X$. This proves the remaining assertion of Theorem A.

## The cubic branch criterion

Suppose $e=3$ and $F/K$ is not Galois. Then $L/F$ has degree two. The finite trace algebra over smooth $X$ splits as

$$
q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1}
\tag{23}
$$

for a line bundle $N$. Indeed, normality makes the rank-two finite module reflexive; its trace-zero summand is reflexive of rank one, hence invertible on smooth $X$. Multiplication is a section $b\in H^0(X,N^2)$. Normality makes its divisor $B$ reduced: a square factor at a prime would be removed by normalization. Thus $Z$ is the finite flat double-cover hypersurface and is Gorenstein.

Finite ramification gives

$$
K_Z=q^*(K_X+\tfrac12B),\qquad
A_Z(w)=r(w/v)\left(A_X(v)-\tfrac12v(B)\right).
\tag{24}
$$

The finite-cover discrepancy criterion identifies klt singularities of $Z$ with klt singularities of $(X,B/2)$. Since $Z$ is Gorenstein, its discrepancies are integral; klt therefore implies canonical. Conversely canonical implies klt. This proves

$$
\boxed{
Z\text{ canonical}
\quad\Longleftrightarrow\quad
Z\text{ klt}
\quad\Longleftrightarrow\quad
(X,\tfrac12B)\text{ klt}.
}
\tag{25}
$$

Equivalently, $B=0$ or $\operatorname{lct}_X(B)>1/2$. The criterion concerns the reduced branch divisor of the double cover $L/F$ on smooth $X$, not the cubic discriminant on a possibly singular lower target.

A precise remaining obstruction is consequently available. Any cubic source outside Theorem A must have a divisorial valuation $v$ over $X$ with

$$
\boxed{v(B)\ge2A_X(v).}
\tag{26}
$$

Such a valuation is exceptional over $X$, because $B$ is reduced and every actual branch prime has pair log discrepancy $1/2$. Its centre is a curve or a point. The earlier inertia restrictions over a model of $K$ do not rule out (26): they concern the source-volume orders over target valuations, whereas (26) measures the accumulated branch multiplicity on higher source models.

## An irregular canonical double cover forces a fibration

Here the cubic degree and the rationally connected lower field are unnecessary. Let $Z\to X$ be any connected canonical double cover of a strict smooth Calabi–Yau threefold, and let $a:Y\to Z$ be an equivariant projective resolution. Suppose $q(Y)>0$.

The deck involution $\sigma$ has no invariant holomorphic one-forms or two-forms, since these would descend to $X$. It therefore acts as minus one on both spaces. Wedges of two one-forms are invariant and must vanish. The Albanese image is a curve, and its connected Stein factorization is

$$
f:Y\longrightarrow C,\qquad g(C)=q(Y)>0.
$$

The involution acts by minus one on $H^0(C,K_C)$, so $C/\sigma$ has genus zero.

Resolution fibres over a klt variety are rationally chain connected by [Hacon–McKernan, *On Shokurov's rational connectedness conjecture*, Corollary 1.6](https://arxiv.org/pdf/math/0504330). Each fibre of $a$ therefore maps constantly to the positive-genus curve $C$. Normality and $a_*\mathcal O_Y=\mathcal O_Z$ make $f$ descend to an equivariant morphism $Z\to C$. Taking the finite involution quotient gives

$$
\boxed{X\longrightarrow C/\sigma\simeq\mathbf P^1.}
\tag{27}
$$

Its fibres are connected, either by the finite-invariant pushforward calculation or by Stein factorization; the latter cannot produce a positive-genus base because $H^1(X,\mathcal O_X)=0$. Thus this is an actual fibration of the original smooth source.

More generally, the descent works whenever $f$ is constant on every resolution fibre. In an irregular nonfibred cubic residual case, some exceptional fibre of $Y\to Z$ must therefore map nonconstantly to the Albanese curve. This isolates a geometric failure at the non-klt normalization.

## A sign bound without canonical normalization

Return to the cubic setting and assume $q(L)=1$. Let $f:Y\to C$ be the Albanese Stein factorization on a smooth projective $G$-model, so $C$ is elliptic. Suppose the $A_3$-action on $C$ is nontrivial. It acts by translations of order three, because it is trivial on the holomorphic one-form. Set

$$
E=f_*\omega_{Y/C}.
$$

We first prove $H^1(C,E)=0$, without any assumption on the original normalization.

Fujita's second decomposition gives $E=A\oplus U$, where $A$ is ample and $U$ is unitary flat; see [Catanese–Dettweiler, Theorem 17 and its proof](https://arxiv.org/pdf/1311.3232). On the smooth locus of $f$, the flat summand is a sub-local-system of the degree-two Gauss–Manin system.

If $H^1(C,E)\ne0$, elliptic Serre duality gives a nonzero section of $E^\vee$. The ample summand contributes none, while a section of the unitary-flat dual is parallel. Hence $U$ contains a trivial flat line. This supplies a nonzero monodromy-invariant fibre class of type $(2,0)$.

The global invariant-cycle theorem and Hodge strictness lift that class to a holomorphic two-form $\theta$ on $Y$: see [Deligne, *Théorie de Hodge II*, Theorem 4.1.1(ii) and Corollary 4.1.2, printed pages 40–42](https://publications.ias.edu/sites/default/files/Number15.pdf), applied to the smooth locus of $f$ and its smooth compactification $Y$.

Let $\eta=f^*\eta_C$ be a nonzero holomorphic one-form. Both $\eta$ and every holomorphic two-form on $Y$ transform by the sign character, by the [cubic representation calculation](cubic-resolvent-geometry.md). Thus $\eta\wedge\theta$ is $G$-invariant and must vanish. But the restriction of $\theta$ to a general fibre is the nonzero class just lifted, so its wedge with the base form is nonzero there. This contradiction proves

$$
H^1(C,E)=0.
\tag{28}
$$

The free translation action gives an étale isogeny $\pi:C\to C'=C/A_3$ of degree three. The equivariant bundle $E$ descends to a vector bundle $E'$ on $C'$, and

$$
\pi_*\mathcal O_C
=
\mathcal O_{C'}\oplus P\oplus P^2,
\qquad P^3\simeq\mathcal O_{C'},\quad P\not\simeq\mathcal O_{C'}.
$$

Consequently

$$
H^i(C,E)=\bigoplus_{j=0}^2 H^i(C',E'\otimes P^j).
\tag{29}
$$

Equation (28) makes all three $H^1$ terms zero. Riemann–Roch on the elliptic curve therefore makes their $H^0$ dimensions equal to $\deg E'$. Translations act trivially on $\eta_C$, so these character dimensions are exactly the $A_3$-character dimensions of canonical forms. The standard-plus-sign decomposition makes them $(m,1,1)$, where $m=p_g(L^{A_3})$. Hence

$$
\boxed{m=1,\qquad p_g(L)=3,\qquad \deg E'=1,\qquad \deg E=3.}
\tag{30}
$$

There is also an automatic determination of the two-form dimension. The $A_3$-action on $Y$ is free, because a fixed point would give a fixed point of its translation action on $C$. Thus $T=Y/A_3$ is smooth and $Y\to T$ is étale of degree three. Put $p=h^{2,0}(Y)=h^{2,0}(T)$; equality follows from sign-isotypy. Since $q(Y)=q(T)=1$, étale multiplicativity of the holomorphic Euler characteristic gives

$$
p-3=\chi(\mathcal O_Y)
=3\chi(\mathcal O_T)=3(p-1).
$$

Thus $p=0$, proving (4).

This argument genuinely reaches beyond the canonical-normalization subcase. It fixes all holomorphic-form dimensions in the stated translation sector, but leaves its higher pluricanonical growth and horizontal non-klt contribution uncontrolled.

## Remaining case

The new mechanism removes every cubic map whose normalization over some eligible smooth Calabi–Yau source model is canonical, including its general-type branch. It also bounds the sign multiplicity in the elliptic-translation sector without that assumption.

A still-uncontrolled cubic source must therefore admit a general-type normal closure with a non-klt reduced double-cover branch pair on the source, witnessed by (26), unless another previously established bounded sector applies. If it is irregular and nonfibred, its exceptional resolution geometry must obstruct Albanese descent as described after (27). The translation sector has fixed holomorphic-form dimensions by (4), but those dimensions alone have not been converted into a volume bound for a possibly non-Gorenstein minimal model.

No argument here proves that a minimal-degree cubic map has klt branch, replaces a non-klt cubic map by an eligible map, or bounds the defect in (26). Those are concrete production questions left after the new boundedness theorem. The unrestricted Hodge proposition remains unresolved.
