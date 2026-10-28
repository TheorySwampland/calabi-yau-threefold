# A smooth branch transform after one point blowup

Date: 2026-10-28. Status: new extension of the ample ordinary-branch theorem to singular and reducible tangent curves, with complete derivations below; pending separate mathematical review. The argument uses the regular action on the normalization of a surviving canonical-model prime. It does not require the tangent double plane to have canonical or rational singularities. Earlier notes remain unchanged.

## Result

Let $X$ be a strict smooth projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ be a non-Galois cubic subfield with a rationally connected smooth projective model. Let $L/K$ be its $S_3$ normal closure and put $H=\operatorname{Gal}(L/F)\simeq C_2$. Write

$$
q:Z=\operatorname{Norm}_L(X)\longrightarrow X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad B\in|2N|
\tag{1}
$$

for the normal double cover and its reduced branch divisor.

Assume that $N$ is ample, that $\operatorname{Sing}(B)=\{p_i\}$ is finite, and that the strict transform of $B$ is smooth after blowing up each $p_i$ once. No transversality with the exceptional planes is assumed, and their tangent curves may be singular or reducible.

**Theorem.** Every branch multiplicity satisfies $\operatorname{mult}_{p_i}B\le5$. The original normalization $Z$ is canonical and is the projective canonical model of $L$. Consequently the original source admits a finite degree-three morphism

$$
\boxed{X=Z/H\longrightarrow Q=Z/S_3}
\tag{2}
$$

to a normal projective variety with function field $K$. These sources are uniformly Hodge bounded, and their normal-closure canonical volumes are uniformly bounded.

Thus the [mixed ordinary-branch theorem](mixed-ordinary-branch.md) extends to every isolated branch singularity resolved as a smooth surface by this single ambient point blowup. Reducedness of the projectivized tangent curve follows from the stated hypothesis; it need not be imposed separately.

## The tangent curve is automatically reduced

At a point $p$ of multiplicity $m$, choose local coordinates and expand the branch equation as

$$
b=b_m+b_{m+1}+\cdots,
$$

where $b_j$ is homogeneous of degree $j$. The tangent curve in the exceptional plane $E\simeq\mathbf P^2$ is $D=(b_m=0)$. On the point blowup the strict transform has local equation

$$
b_m+\rho b_{m+1}+\rho^2b_{m+2}+\cdots=0,
\tag{3}
$$

with the usual chart trivializations and exceptional parameter $\rho$.

If $b_m$ has a repeated irreducible factor, let $C\subset E$ be its reduced curve. Every tangent derivative of $b_m$ vanishes along $C$. Smoothness of the strict transform therefore requires its normal derivative $b_{m+1}|_C$ to be nowhere zero. This derivative is a section of $\mathcal O_C(m+1)$. The latter has positive degree, so no nowhere-zero section exists. If the derivative vanishes identically, the contradiction is immediate; otherwise any zero gives a singular point of (3).

Therefore $D$ is reduced. Its singular set is finite, but its components need not be smooth and need not meet transversely.

## Tangency and the canonical double cover

The local singularity calculation does not require a normal-crossing branch divisor. Let $S$ and $E$ be distinct smooth divisors on a smooth variety $W$. Then

$$
\boxed{\left(W,\tfrac12(S+E)\right)\text{ is klt}.}
\tag{4}
$$

Indeed, the pairs $(W,S)$ and $(W,E)$ are plt. Every exceptional divisorial valuation has positive log discrepancy for both, so it has positive log discrepancy for their average. The valuations of $S$ and $E$ themselves have log discrepancy $1/2$ for the average, and every other prime of $W$ has discrepancy one. This proves (4), even at arbitrary tangency.

The normal double cover branched in $S+E$ is consequently klt. It is a hypersurface, hence Gorenstein; its integral discrepancies are therefore nonnegative, so it is canonical. These finite-cover and dualizing identities are recalled in [Druel, *On Fano varieties whose effective divisors are nef*, Section 3.1](https://druel.perso.math.cnrs.fr/textes/fnp.pdf).

For a local equation, at a tangent point take $E=(x=0)$ and, after absorbing a unit, $S=(x-h(y,z)=0)$. The cover is

$$
t^2=x(x-h(y,z)).
$$

Putting $U=2x-h+2t$ and $V=2x-h-2t$ gives

$$
UV=h(y,z)^2.
\tag{5}
$$

At a transverse point the cover is the usual $t^2=xy$. Formula (4) proves canonicality in both cases without restricting the singularity of the plane curve $h=0$.

The same observation treats low multiplicities on the original source. On the point blowup, the crepant half-branch sub-boundary is

$$
\frac12S+\left(\frac m2-2\right)E.
\tag{6}
$$

For $2\le m\le5$, the exceptional coefficient is respectively $-1,-1/2,0,1/2$. This sub-boundary is at most $(S+E)/2$, so (4) makes it klt. Hence the original pair $(X,B/2)$ is klt near every such point, and its normal Gorenstein double cover is canonical there.

## The actual model and the auxiliary surface

Suppose for contradiction that at least one multiplicity is at least six. Divide the points into

$$
I_{\mathrm h}=\{i:m_i\ge6\},\qquad
I_{\mathrm l}=\{i:2\le m_i\le5\},
\qquad m_i=2r_i+\epsilon_i,
\quad\epsilon_i\in\{0,1\}.
$$

At a high point put $a_i=r_i-2>0$. The actual model used for the canonical cover is

$$
\pi_{\mathrm h}:W_{\mathrm h}
=\operatorname{Bl}_{\{p_i:i\in I_{\mathrm h}\}}X
\longrightarrow X,
\qquad
A_{\mathrm h}=\pi_{\mathrm h}^*N-
\sum_{i\in I_{\mathrm h}}a_iE_i.
\tag{7}
$$

Blow up the low points only on an auxiliary model:

$$
\rho:\widehat W\longrightarrow W_{\mathrm h},
\qquad\widehat\pi=\pi_{\mathrm h}\rho,
\qquad
\widehat A=\rho^*A_{\mathrm h}.
\tag{8}
$$

The strict transform $S\subset\widehat W$ of $B$ is smooth by hypothesis. The ample divisor $B$ is connected by Kodaira vanishing and its divisor sequence. Distinct components of a reduced divisor on smooth $X$ would meet along a singular curve, so the isolated-singularity assumption makes $B$ irreducible. Thus $S$ is a smooth projective integral surface.

Set $D_i=S\cap E_i$. These are reduced plane curves, possibly singular and reducible, of degree $m_i$. They are pairwise disjoint as $i$ varies. If $C$ is an irreducible component of $D_i$ and $e=\deg_{E_i}C$, then

$$
D_i\cdot C=-e,
\qquad D_i^2=-m_i,
\qquad K_S\cdot C=(m_i-2)e.
\tag{9}
$$

The first formula uses $\mathcal O_{E_i}(E_i)=\mathcal O_{\mathbf P^2}(-1)$, and the last follows from adjunction

$$
K_S=\left(\widehat\pi^*B+
\sum_i(2-m_i)E_i\right)|_S.
$$

In particular, every component of a high $D_i$ has positive canonical degree, even when it is rational. This replaces the smooth-curve genus calculation in the ordinary case.

Put $P=\widehat A|_S$. Adjunction gives the integral identity

$$
\boxed{
2P\sim K_S+\Delta_S,
\qquad
\Delta_S=
\sum_{i\in I_{\mathrm h}}(2+\epsilon_i)D_i+
\sum_{i\in I_{\mathrm l}}(m_i-2)D_i.
}
\tag{10}
$$

For every irreducible $C\subset D_i$ of plane degree $e$,

$$
P\cdot C=
\begin{cases}
a_i e>0,&i\in I_{\mathrm h},\\
0,&i\in I_{\mathrm l}.
\end{cases}
\tag{11}
$$

The divisor $\Delta_S$ is effective. Its coefficients may exceed one; it is not being used as a log boundary.

## Surface nefness

Assume $P$ is not nef and choose a $P$-negative extremal ray $R$ of $\overline{\operatorname{NE}}(S)$. An extremal ray on which an effective divisor has negative intersection must be generated by one of that divisor's irreducible components. One can check this by taking an ample-normalized compact slice of the cone: all other curve classes lie in the nonnegative half-space for that divisor, and the finitely many component classes are the only possible negative extreme points.

Equations (10)–(11) therefore give

$$
\Delta_S\cdot R\ge0,
\qquad K_S\cdot R=2P\cdot R-\Delta_S\cdot R<0.
\tag{12}
$$

Apply the ordinary cone and contraction theorem to the smooth surface with boundary zero; [Fujino, *On minimal model theory for algebraic log surfaces*, Theorem 5.5](https://www.math.kyoto-u.ac.jp/~fujino/GMRLC7.pdf) supplies the theorem. The possible contraction dimensions give a contradiction in each case.

* In the birational case the exceptional curve is a $(-1)$-curve $C$, so $K_S\cdot C=-1$. It is not a component of $\Delta_S$, by (11). Thus $2P\cdot C=-1+\Delta_S\cdot C\ge-1$, whereas negative intersection with the Cartier divisor $P$ gives $2P\cdot C\le-2$.
* For a contraction to a curve, a general fibre $G\simeq\mathbf P^1$ has $K_S\cdot G=-2$. Choose any irreducible component $C$ of any high $D_i$. Its positive canonical degree in (9) prevents its contraction by the $K_S$-negative ray. It is therefore horizontal, with $C\cdot G\ge1$. Its coefficient in $\Delta_S$ is at least two. Hence $2P\cdot G=-2+\Delta_S\cdot G\ge0$.
* A contraction to a point gives $\rho(S)=1$. This contradicts the effective divisor $D_i$ with $D_i^2=-m_i<0$ at a high point.

Consequently

$$
\boxed{\widehat A|_S\text{ is nef}.}
\tag{13}
$$

This proof permits arbitrary reduced singularities and reducible components in each $D_i$. It uses neither their geometric genera nor a normal-crossing condition.

## Global nefness and bigness

The restriction of $\widehat A$ to $E_i$ is $a_i\mathcal O(1)$ at a high point and zero at a low point. Thus curves in the exceptional planes have nonnegative degree; curves in $S$ do as well by (13).

For any remaining curve $\widetilde C\subset\widehat W$, its image $C\subset X$ is not contained in $B$. Local intersection multiplicity yields

$$
2N\cdot C=B\cdot C
\ge\sum_i m_i\operatorname{mult}_{p_i}C.
$$

It follows that

$$
\begin{aligned}
\widehat A\cdot\widetilde C
&=N\cdot C-
\sum_{i\in I_{\mathrm h}}a_i\operatorname{mult}_{p_i}C\\
&\ge
\sum_{i\in I_{\mathrm h}}
\left(2+\frac{\epsilon_i}{2}\right)\operatorname{mult}_{p_i}C
+\sum_{i\in I_{\mathrm l}}\frac{m_i}{2}\operatorname{mult}_{p_i}C
\ge0.
\end{aligned}
\tag{14}
$$

Therefore $\widehat A$ is nef, and nefness descends to $A_{\mathrm h}$.

There is also an effective rational representative

$$
\widehat A\sim_{\mathbf Q}
\frac12S+
\sum_{i\in I_{\mathrm h}}
\left(2+\frac{\epsilon_i}{2}\right)E_i
+\sum_{i\in I_{\mathrm l}}\frac{m_i}{2}E_i.
\tag{15}
$$

Intersecting with the square of the nef $\widehat A$ gives

$$
\boxed{
A_{\mathrm h}^3=\widehat A^3
\ge\sum_{i\in I_{\mathrm h}}
\left(2+\frac{\epsilon_i}{2}\right)a_i^2>0.
}
\tag{16}
$$

Thus the actual corrected adjoint $A_{\mathrm h}$ is nef and big. The low exceptional divisors occur only in the auxiliary surface argument and carry no subtraction in $\widehat A$.

## The canonical model retains each high exceptional prime

Let $q_{\mathrm h}:Y_{\mathrm h}\to W_{\mathrm h}$ be normalization in $L$. At an even high point its branch is the smooth strict transform of $B$, so the cover is smooth there. At an odd high point its branch is that transform plus $E_i$; (4) proves that the cover is canonical, including every tangent intersection. The retained low-point cover singularities are canonical by (6). Hence $Y_{\mathrm h}$ is a projective canonical threefold and

$$
\boxed{K_{Y_{\mathrm h}}=q_{\mathrm h}^*A_{\mathrm h}.}
\tag{17}
$$

Its nef and big canonical bundle is semiample. The resulting canonical contraction

$$
c:Y_{\mathrm h}\longrightarrow Y_{\mathrm{can}}
\tag{18}
$$

is birational, and $Y_{\mathrm{can}}$ carries the regular $S_3$ action on the canonical ring of $L$.

For every high point there is a unique reduced prime $P_i$ above $E_i$. At an odd point it is $\mathbf P^2$, and $H$ fixes it pointwise. At an even point it is the normal double plane

$$
\tau_i:P_i\longrightarrow\mathbf P^2
$$

branched in the reduced tangent curve of degree $2r_i$, and $H$ is its deck involution. Normality follows from the reduced branch curve: the hypersurface double plane is Cohen–Macaulay and is smooth in codimension one. The cover is integral because the nonempty reduced branch divisor is not a square.

Writing $J_i=\tau_i^*\mathcal O(1)$ at an even point, one has

$$
\omega_{P_i}\simeq\mathcal O_{P_i}((r_i-3)J_i),
\qquad
K_{Y_{\mathrm h}}|_{P_i}=(r_i-2)J_i.
\tag{19}
$$

At an odd point the restriction in (19) is instead $a_i\mathcal O_{\mathbf P^2}(1)$. It is ample in both cases. Thus $c|_{P_i}$ is finite and birational onto a prime of $Y_{\mathrm{can}}$, and $P_i$ is the normalization of that prime.

Every prime of $Y_{\mathrm{can}}$ has a strict transform on $Y_{\mathrm h}$. The only primes on $Y_{\mathrm h}$ exceptional over the original $X$ are the $P_i$, and each is individually $H$-stable.

## The intrinsic involution of a singular double plane

Let $P\to\mathbf P^2$ be the normal double plane associated to an even high point, and put $r=m/2\ge3$ and $J=\tau^*\mathcal O(1)$. No singularity condition beyond normality is needed in this section.

For $r\ge4$, the double-cover algebra gives

$$
\tau_*\mathcal O_P=\mathcal O_{\mathbf P^2}\oplus\mathcal O_{\mathbf P^2}(-r),
\qquad
H^0(P,\omega_P)=H^0(\mathbf P^2,\mathcal O(r-3)),
\tag{20}
$$

because the other summand is $H^0(\mathbf P^2,\mathcal O(-3))=0$. The complete dualizing linear system is base-point-free and defines exactly $\tau$ followed by the degree-$(r-3)$ Veronese embedding. Every regular automorphism of $P$ preserves this intrinsic morphism up to its projective linear action on the section space. It therefore normalizes the order-two deck group and commutes with its involution.

For $r=3$, one has $\omega_P\simeq\mathcal O_P$ and

$$
\chi(\mathcal O_P)
=\chi(\mathcal O_{\mathbf P^2})+
\chi(\mathcal O_{\mathbf P^2}(-3))=2.
\tag{21}
$$

The Picard group of $P$ is torsion-free, even if $P$ is not a K3 surface with rational singularities. To prove this, suppose $T$ is a nontrivial torsion line bundle. A nonzero section of $T$ would have a positive tensor power equal to a nonzero constant, making $T$ trivial. Hence $h^0(T)=h^0(T^{-1})=0$. Serre duality on the projective Gorenstein surface gives $h^2(T)=h^0(T^{-1})=0$.

On the other hand, $n\mapsto\chi(T^{\otimes n})$ is a polynomial, by [Stacks Project, Lemma 33.45.1](https://stacks.math.columbia.edu/tag/0BEM). It is periodic because $T$ is torsion, so it is constant. Thus $\chi(T)=\chi(\mathcal O_P)=2$, contradicting $\chi(T)=-h^1(T)\le0$.

An automorphism preserving a positive multiple of $J$ therefore preserves $J$ itself. Since

$$
H^0(P,J)=H^0(\mathbf P^2,\mathcal O(1)),
$$

the complete system $|J|$ is the double-plane map. Its deck involution is central in the group of regular automorphisms preserving that multiple of $J$.

These assertions concern regular automorphisms and the dualizing sheaf of the actual normal double plane. They do not identify its birational automorphism group or the canonical ring of a resolution.

## The orbit forces global contact

Fix a high exceptional valuation. Its stabilizer in $G=S_3$ contains $H$ and is therefore either $H$ or $G$.

At an odd point the inertia group contains $H$ and is cyclic, so it equals $H$. A decomposition group normalizes inertia; since a transposition is self-normalizing in $S_3$, the stabilizer is $H$.

At an even point, suppose the stabilizer were all of $G$. The regular action on its canonical-model image lifts to its normalization $P$. Tame inertia is central in the decomposition group over $\mathbf C$, because the roots of unity giving the normal tangent character are fixed constants. The centre of $S_3$ is trivial, so this action on $P$ is faithful.

For $r\ge4$, (20) makes its deck involution central in this faithful action, a contradiction. For $r=3$, a Cartier multiple of $K_{Y_{\mathrm{can}}}$ pulls back to a positive multiple of $J$ by (19). The lifted action preserves it. The torsion-free argument following (21) again makes the deck involution central, giving the same contradiction. Thus the stabilizer is $H$ in every parity.

There are three orbit primes on $Y_{\mathrm{can}}$. The other two are exchanged by $H$. Their strict transforms cannot be among the individually $H$-stable source-exceptional primes $P_i$. They are therefore represented by a prime divisor $D\subset X$ and are unramified over its generic point.

Choose the conjugate source volume forms with

$$
\Omega_1+\Omega_2+\Omega_3=0,
\qquad H\text{ fixing }\Omega_1.
$$

The source point-blowup valuation has log discrepancy three. Consequently $\Omega_1$ has order two at its exceptional prime when the cover is unramified there, and order $2\cdot3-1=5$ when it is ramified. Conjugating gives a form of order

$$
\ell=
\begin{cases}
2,&m_i\text{ even},\\
5,&m_i\text{ odd}
\end{cases}
\tag{22}
$$

at each represented orbit mate, while the original $\Omega_1$ has order zero there.

For completeness, the [global contact construction](conductor-field-descent.md#a-contact-lemma-that-does-not-require-normality) gives an actual section $s\in H^0(X,N)$ with

$$
\Omega_2-\Omega_3=s\,\frac{\Omega_1}{y},
\qquad y^2=b.
$$

The section comes from pushing the anti-invariant canonical form to the dualizing sheaf of the original normal Gorenstein cover $Z$. The trace relation gives

$$
b-s^2=4b\,\frac{\Omega_2\Omega_3}{\Omega_1^2}.
\tag{23}
$$

At a represented mate, $b$ and $\Omega_1$ are units. One of $\Omega_2,\Omega_3$ has order $\ell$ and the other is a unit. Hence $\operatorname{ord}_D(b-s^2)=\ell$, and the global factorization is

$$
\boxed{b=s^2+d_D^{\,\ell}u,\qquad \ell\ge2,}
\tag{24}
$$

where $d_D$ cuts out the Cartier prime $D$ and $u\in H^0(X,N^2(-\ell D))$. The restriction $s|_D$ is nonzero.

At every zero of $s|_D$, differentiation of (24) gives $db=0$. Thus its zero set lies in the finite set $\operatorname{Sing}(B)$. A nonzero section of a line bundle on an integral surface cannot have a nonempty zero set supported only at isolated points: a nonempty Cartier zero locus has a curve in its support. Therefore $s|_D$ is nowhere zero and

$$
N|_D\simeq\mathcal O_D.
\tag{25}
$$

This contradicts the ampleness of $N$. No normality or rational-singularity assertion for $D$ has been used. The assumed high set is consequently empty, proving $m_i\le5$.

## The original quotient and the uniform bound

Equation (6) now proves that the original normalization $Z$ is canonical at every branch singularity. It is smooth over the smooth branch locus and elsewhere. Its canonical bundle is

$$
K_Z=q^*N,
$$

which is ample. Hence $Z$ itself is the projective canonical model of $L$, and the full $S_3$ field action is regular on it. Its $H$ quotient is the original $X$. This proves the finite morphism (2), whose target has the given rationally connected field $K$.

The finite cubic canonical norm pair on $Q$ has effective boundary $\Gamma$ satisfying

$$
K_Q+\Gamma\sim_{\mathbf Q}0,
\qquad A_{Q,\Gamma}(v)\ge\frac13,
\qquad \operatorname{coeff}^{+}(\Gamma)\subseteq\left\{\frac13,\frac23\right\}.
\tag{26}
$$

The boundary is nonzero: if it vanished, the faithful degree-three permutation action would make the full normal closure unramified in codimension one, contradicting the ample $K_Z$. [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6](https://arxiv.org/pdf/1804.09127) therefore applies with $\epsilon=\delta=1/3$ and gives log boundedness modulo flops.

The section-transfer argument of [the canonical-normalization theorem](cubic-residual-bound.md#result) now applies to the actual finite source $X$: a bounded very ample divisor on a bounded small target model pulls back to a bounded integral big movable divisor on $X$, because its codimension-one prime inequalities are all represented on $X$. The established movable-volume bound gives the uniform Hodge bound. The same bounded branch support controls the canonical volume of $L$, here equal to $2N^3$.

## Scope

The theorem allows arbitrary singular and reducible tangent curves compatible with a smooth strict branch transform after one point blowup. The exceptional even double plane may have noncanonical and nonrational singularities. The regular action on its intrinsic dualizing map, together with the torsion argument in degree six, is sufficient.

The remaining isolated-point regime consists of branch singularities whose strict transform is still singular after the first point blowup. Positive-dimensional branch singular loci and nonample half-branch line bundles also remain outside this result. No uniform resolution depth or bound for these residual defects has been proved, and the unrestricted Hodge-bound question remains unresolved.
