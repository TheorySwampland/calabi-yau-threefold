# Source contact with finite tangent collision

Date: 2026-10-28. Active baseline: `8620a6a`. Status: new global exclusion, bounded elliptic residue, and explicit source contraction, with complete arguments below; pending separate mathematical review. This continues the contact route beyond the already excluded everywhere ordinary quadruple configuration. It does not assert a bound for every remaining source defect.

## Result and actual field

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $R\subset F=\mathbf C(X)$ be an actual non-Galois cubic subfield with a rationally connected smooth projective model, and let $L/R$ be its $S_3$ normal closure. Write

$$
q:Z=\operatorname{Norm}_L(X)\longrightarrow X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad y^2=b,\quad b\in H^0(X,N^2),\quad B=(b=0)\text{ reduced}.
\tag{1}
$$

The actual standard forms and section are

$$
\Omega_1+\Omega_2+\Omega_3=0,
\qquad t=\frac{\Omega_2-\Omega_3}{\Omega_1}=\frac{s}{y},
\qquad s\in H^0(X,N),
\qquad t^2=\frac{s^2}{b}.
\tag{2}
$$

An actual reverse type-B companion is a prime divisor $D\subset X$ with

$$
\boxed{b-s^2=d_D^3h,\qquad s|_D\ne0,\qquad h|_D\ne0.}
\tag{3}
$$

It is not a component of $B$, and it is birationally ruled over the original reverse source curve. These are accepted conclusions of [reverse-branch-production.md](reverse-branch-production.md). In particular, neither a chosen local double-cover equation nor a formal contact example substitutes for (1)–(3).

The new results are as follows.

* **Global odd exclusion.** Suppose $N$ is ample and $C\subset D$ is a smooth connected projective curve at which the branch has constant odd multiplicity $m\ge3$. If its projective normal direction cover is finite étale of degree $m$ over the whole $C$, then (3) is impossible. The total branch may be reducible, and $D$ may be singular or nonnormal. No global resolution assumption away from $C$ is imposed.
* **Finite-collision quadruple bound.** Suppose only that $C\subset D$ is smooth projective and its generic transverse branch singularity is ordinary of multiplicity four. Let $P\to C$ be the relatively minimal smooth elliptic surface with the residue field of the double cover above the ordinary blowup of $C$. Then

$$
\boxed{\chi(\mathcal O_P)+2g(C)-2\le0.}
\tag{4}
$$

Consequently $g(C)\le1$, $0\le\chi(\mathcal O_P)\le2$, and the degree of the **minimal elliptic discriminant** is at most $24$. Tangent collisions and singularities of $D$ at finitely many points of $C$ are allowed. Ampleness of $N$ is not needed for this assertion.
* **Clean finite-collision calculation.** Add ampleness of $N$, smoothness of $D$ along all of $C$, and the condition that $s|_D$ has local zero divisor exactly $2C$ near all of $C$. Let $\Delta$ be the discriminant divisor of the quartic normal form, and write $\delta=\deg\Delta$. Then $D$ is normal, $C$ is ample Cartier on it, and

$$
\boxed{
N|_D\simeq\mathcal O_D(2C),\qquad
C^2=g(C)-1+\frac{\delta}{24}>0,\qquad
\delta\in24\mathbf Z_{>0}.
}
\tag{5}
$$

For an effective Cartier divisor $\Sigma$ on $D$,

$$
\boxed{
\operatorname{div}(h|_D)=C+\Sigma,\qquad
3K_D\sim3C-\Sigma,\qquad
C\Sigma=\frac{\delta}{4},\qquad
N\Sigma=\frac{\delta}{2}.
}
\tag{6}
$$

Thus $C^2\le\delta/24$. The quartic discriminant $\Delta$ in (5) need not equal the minimal elliptic discriminant in (4); nonminimal collision defects are retained.
* **Actual clean-contact contraction.** In the same clean scope, $D$ has an explicit projective crepant contraction. If $g(C)=0$, it is a Gorenstein surface of minimal degree and $D^3\in\{8,9\}$. If $g(C)=1$, either $K_D\sim-C$ and $N+2D$ contracts it to a point, or $D$ is a smooth elliptic ruled surface and $N+D$ contracts its ruling. The rational case has equally explicit nef-big supporting classes below. These contractions use the actual divisor on $X$; no flop or new field is assumed.
* **Odd collision charge.** Suppose $N$ is ample, $C$ has generic ordinary odd branch multiplicity $m\ge7$, and its normal direction curve is finite over all of $C$. If an actual cubic-contact prime is generically smooth along $C$, and if $\delta_m$ is the degree of this binary-form discriminant, then

$$
\boxed{
2g(C)-2\le\frac{m+2}{m-1}\delta_m,
\qquad
\delta_m\in2(m-1)\mathbf Z_{>0},
\qquad
g(C)\le\frac56\delta_m.
}
\tag{7}
$$

The last result charges the actual ruled-companion Hodge contribution to collision data, but does not bound that data uniformly.

The exact everywhere ordinary quadruple theorem in [contact-source-transfer.md](contact-source-transfer.md) is accepted and left unchanged. The new quadruple argument uses the generic exceptional residue and therefore reaches curves with finite tangent collisions.

## The odd contact inclusion on the full curve blowup

First assume the hypotheses of the global odd assertion. Put

$$
a=\operatorname{ord}_C s,\qquad e=\operatorname{ord}_C d_D,
\qquad c=\operatorname{ord}_C h.
$$

Squarefreeness of the degree-$m$ branch tangent form and oddness of $m$ force

$$
3e+c=2a<m.
\tag{8}
$$

Indeed, a unique leading square or a unique leading term divisible by the cube of the positive-degree $d_e$ cannot be squarefree. Equality $m=2a$ is impossible. Holomorphicity of the actual standard form in (2), as in the accepted source-order calculation, gives $m-2a\le3$. Thus

$$
\epsilon:=m-2a\in\{1,3\}.
\tag{9}
$$

Blow up the entire smooth curve:

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,
\qquad E=\mathbf P(N_{C/X}),
\qquad B'=\pi^*B-mE,
\qquad D'=\pi^*D-eE.
$$

The convention is that $\mathbf P(N_{C/X})$ parametrizes lines and $\mathcal O_E(E)=\mathcal O_E(-1)$. Write $\Gamma=B'|_E$ for the normal direction cover.

The generic ideal orders used above hold sheaf-theoretically along the whole smooth curve. For example, all earlier normal graded pieces of $s$ vanish generically and hence vanish identically, because they are sections of locally free sheaves on $C$. Locally on $W$, after division by the corresponding exceptional powers, (3) becomes

$$
\rho^\epsilon\beta=\sigma^2+\gamma^3\theta,
\qquad E=(\rho=0),\quad D'=(\gamma=0),\quad
\Gamma=(\rho=\beta=0).
\tag{10}
$$

All four functions are regular. This includes points at which the first nonzero generic jets acquire additional zeros.

We claim the global support inclusion

$$
\boxed{D'\cap E\subseteq\Gamma.}
\tag{11}
$$

Suppose a point of $D'\cap E$ has $\beta$ a unit. After an étale or formal extension take its $\epsilon$th root and use the regular parameter $x=\rho\beta^{1/\epsilon}$. Then

$$
\sigma^2-x^\epsilon\in(\gamma^3).
\tag{12}
$$

On an irreducible local component of $D'$ through this point, take a divisorial valuation of its normalization above $x=0$. The function $x$ is nonzero on that component, because $D'$ has no exceptional component; its value $n$ is positive. For $\epsilon=1$, differentiating (12) with respect to $x$ and reducing modulo that component gives $2\sigma\sigma_x=1$. But $\operatorname{ord}(\sigma)=n/2$, so the regular function $\sigma_x$ would have negative value. For $\epsilon=3$, the first two derivatives give

$$
\sigma^2=x^3,\qquad
2\sigma\sigma_x=3x^2,\qquad
2\sigma_x^2+2\sigma\sigma_{xx}=6x,
$$

and hence $\sigma_{xx}=3x/(4\sigma)$, again of negative value $-n/2$. Differentiating at most twice is legitimate because the remainder in (12) is divisible by the cube of the local prime equation. This contradiction proves (11) on the whole blowup, not only over the generic point of $C$.

In particular $D'|_E$ has no vertical fibre component when $\Gamma\to C$ is finite. This observation will also be used for finite collisions below.

## Projective odd directions force an impossible intersection

Now use the finite étale hypothesis. Pass to a finite étale cover $C'\to C$ which labels the $m$ distinct directions. Three disjoint sections trivialize the projective-line bundle, and each further section is constant: a nonconstant map from a projective curve to $\mathbf P^1$ would meet the three fixed values. Consequently

$$
E\times_C C'\simeq C'\times\mathbf P^1,
\qquad N_{C/X}|_{C'}\simeq M\oplus M,
\qquad M^2\simeq K_{C'}.
\tag{13}
$$

The last equality is adjunction on the Calabi–Yau source. Since the direction divisor is a sum of constant sections, restricting $B'=\pi^*B-mE$ to $E$ gives

$$
\boxed{B\cdot C=m(g(C)-1).}
\tag{14}
$$

Ampleness of $N$ and $B\sim2N$ imply $g(C)>1$.

By (11), $D'|_E$ is likewise a sum of constant sections after this cover, now with positive integral multiplicities totaling $e$. Its base-degree part is zero, so

$$
\boxed{D\cdot C=e(g(C)-1).}
\tag{15}
$$

Choose a connected component $\Gamma_j$ of $\Gamma$ contained in $D'|_E$, and let $d_j=\deg(\Gamma_j/C)$. The strict branch is smooth near $\Gamma$, because its normal form has distinct directions everywhere. The component $\Gamma_j$ lies in one actual branch surface $S_j$. Normalize and resolve $S_j$ away from this smooth neighborhood. On that smooth projective surface, the distinct components of $E|_{S_j}$ are disjoint. Therefore

$$
\boxed{
\Gamma_j^2=E\cdot\Gamma_j=d_j(g(C)-1)>0,
\qquad
D'\cdot\Gamma_j=d_j\bigl(D\cdot C-e(g(C)-1)\bigr)=0.
}
\tag{16}
$$

The effective Cartier restriction of $D'$ to this resolved branch surface contains $\Gamma_j$ with positive multiplicity. Its other components have nonnegative intersection with $\Gamma_j$. Its degree on $\Gamma_j$ must therefore be strictly positive by (16), contradicting the second equality there.

This proves the global odd exclusion. The proof uses only the individual branch surface through $\Gamma_j$, so it neither assumes irreducibility of $B$ nor discards isolated defects on other parts of the source. In fact positivity of $N\cdot C$ suffices in place of ampleness for this exclusion itself.

## The quadruple residue retains the actual group action

Assume now only that the generic transverse branch along a smooth projective contact curve $C$ is a squarefree quartic. The contact equation forces generic normal orders

$$
\operatorname{ord}_C s=2,\qquad
\operatorname{ord}_C d_D=1,\qquad
\operatorname{ord}_C h=1.
\tag{17}
$$

On the generic exceptional line of the blowup of $C$, the quadratic residue extension is the smooth genus-one curve

$$
G:\ y^2=b_4=s_2^2+d_1^3h_1
\quad\text{over }\mathbf C(C).
\tag{18}
$$

The value of $s_2$ at $d_1=0$ is nonzero; otherwise $b_4$ has a repeated tangent factor. Thus (18) has the two rational points $y=\pm s_2$ at that direction. It has a relatively minimal smooth elliptic surface with section $P\to C$.

Let $w$ be the corresponding divisorial valuation of $L$. The three actual forms have order one at $w$. Indeed the original source blowup has log discrepancy two, the quadratic extension is unramified there, and $s$ and $y$ have order two. The residue $t=s_2/y$ is nonconstant, so neither of $\Omega_2$ and $\Omega_3$ acquires an additional zero.

The full inertia at $w$ is trivial. An inertia element would fix the nonconstant residue $t$, whereas the standard $S_3$ action on this ratio is faithful. The decomposition group contains $H=\operatorname{Gal}(L/F)\simeq C_2$ and is therefore either $H$ or $S_3$.

Suppose $P$ is not uniruled. If the decomposition group were $H$, the other cubic source valuation above the same target valuation would have residue field $\mathbf C(P)$ and log discrepancy two. Over smooth $X$, a divisorial valuation of discrepancy two is the ordinary blowup of a curve; its residue surface is ruled. This contradicts non-uniruledness of $P$. Hence

$$
P\text{ non-uniruled}\quad\Longrightarrow\quad
\operatorname{Dec}(w)=S_3.
\tag{19}
$$

This is the point at which actual source discrepancy and the normal-closure action are used. A generic elliptic double-plane family by itself would not imply (19).

## Cubic contact excludes a positive canonical degree of the residue

For a relatively minimal elliptic surface with section in characteristic zero, the canonical bundle formula gives

$$
K_P\sim f^*(K_C+\mathcal L),\qquad
\deg\mathcal L=\chi(\mathcal O_P)\ge0,
\qquad
\deg\Delta_{\min}=12\chi(\mathcal O_P).
\tag{20}
$$

See [Schütt–Shioda, *Elliptic Surfaces*, Theorem 6.8 and the Euler-number calculation in §6.7](https://arxiv.org/pdf/0907.0298). If $2g(C)-2+\chi(\mathcal O_P)>0$, this elliptic fibration is precisely the intrinsic Iitaka fibration and $P$ is not uniruled.

Equation (19) then gives a birational $S_3$ action on $P$ preserving its Iitaka base $C$. The subgroup $H$ fixes that base pointwise. The kernel of the induced action on $C$ contains every conjugate of $H$, hence all of $S_3$. Thus the group acts on the generic elliptic fibre and the function $t$ in (18) is equivariant.

At the rational point $d_1=0$, $y=s_2$, cubic contact gives

$$
t-1=-\frac{d_1^3h_1}{y(s_2+y)}.
\tag{21}
$$

Its order is at least three. On the other hand, every pole of $t$ on $G$ is simple. A pole is a simple branch zero of the squarefree $b_4$ at which $s_2$ is nonzero; a common zero cancels the pole rather than increasing its order. These statements are invariant under changes of the normal coordinate on the projective line.

The standard group element $t\mapsto(t+3)/(1-t)$ sends the value $1$ to infinity. Its action on the smooth generic fibre preserves the multiplicities of those fibres of $t$, contradicting (21) and the simple-pole assertion. Therefore the positive canonical degree assumed above cannot occur. This proves (4).

In particular, the minimal elliptic residue can be rational or ruled, K3, or have canonical degree zero in the appropriate genus; this argument does not force a fibration of $X$. It controls an actual exceptional residue surface while retaining all finite degeneration points of the original normal quartic.

## The global clean quartic calculation

Impose the clean hypotheses stated before (5). Put

$$
M=N_{C/D},\qquad Q=N_{D/X}|_C,\qquad V=N_{C/X},
\qquad M\otimes Q\simeq K_C.
$$

The quadratic normal term of $s$ restricts nowhere vanishingly to $M^{\otimes2}$, so $N|_C\simeq M^2$. Its polarization splits the normal sequence $V\simeq M\oplus Q$. With $R=M\otimes Q^{-1}$, the global normal quartic can be written

$$
b_4=(z^2+\beta x^2)^2+x^3(\gamma z+\zeta x),
\qquad
\beta\in H^0(C,R^2),\quad
\gamma\in H^0(C,R^3),\quad
\zeta\in H^0(C,R^4).
\tag{22}
$$

The discriminant is a nonzero section of $R^{12}$. Set $p=\deg M=C^2$ and $r=\deg R=2p-2g(C)+2$. Then

$$
\boxed{\delta=12r=24\bigl(p-g(C)+1\bigr).}
\tag{23}
$$

Here $p$ is initially computed in the smooth neighborhood of $C$ in $D$. It is positive because $N\cdot C=2p$ and $N$ is ample.

Take a resolution of the normalization of $D$ which is an isomorphism near $C$. The zero divisor of the pulled-back $s|_D$ is $2C+F$ with $F\ge0$ disjoint from $C$. The pulled-back $N$ is nef and big. If $F\ne0$, then

$$
0\le N\cdot F=F^2,\qquad C\cdot F=0,
$$

contradicting Hodge index and $C^2>0$. Thus $F=0$, and $N|_D\simeq\mathcal O_D(2C)$. The curve $C$ is Cartier and ample on $D$. A singular curve of $D$ would meet $C$, where $D$ is smooth, so $D$ has only isolated singularities. Being an integral Cartier surface in smooth $X$, it is Cohen–Macaulay and hence normal.

The generic order of $h$ is one, so its restriction vanishes along $C$ and defines $C+\Sigma$ with $\Sigma\ge0$ Cartier. It is permitted that $\Sigma$ itself contains $C$. Adjunction and (3) give

$$
K_D=D|_D,\qquad 2N|_D-3K_D\sim C+\Sigma,
\qquad 3K_D\sim3C-\Sigma.
$$

Intersecting with $C$ and using $(K_D+C)C=2g(C)-2$ proves (6). Equations (4), (23), and $p>0$ give (5), including positivity and divisibility of $\delta$.

The positive remainder $\Sigma$ is the actual divisor which replaces the vanished remainder in the earlier everywhere ordinary calculation. It has degree exactly charged by the quartic discriminant, and it is not discarded when passing to the contact surface.

## The exact nonminimal collision divisor

For the quartic (22), the classical invariants are

$$
I=16\beta^2+12\zeta\in H^0(C,R^4),\qquad
J=128\beta^3+144\beta\zeta-27\gamma^2\in H^0(C,R^6),
\qquad
\operatorname{Disc}(b_4)=\frac{4I^3-J^2}{27}.
\tag{24}
$$

The genus-one curve (18) has a rational point, so its short Weierstrass model is the Jacobian model obtained from these invariants. At a point $c\in C$, set

$$
k_c=\min\left\{\left\lfloor\frac{\operatorname{ord}_c I}{4}\right\rfloor,
\left\lfloor\frac{\operatorname{ord}_c J}{6}\right\rfloor\right\},
\qquad Z_{\mathrm{nm}}=\sum_c k_c c.
\tag{25}
$$

An identically zero invariant has order infinity in this expression; they cannot both be identically zero because the generic quartic is squarefree. In characteristic zero, replacing the Weierstrass coordinates by $x=\tau^{2k_c}x'$, $y=\tau^{3k_c}y'$ is exactly the local nonminimal scaling. The resulting coefficients are integral and minimal. Thus

$$
\boxed{
R_{\min}=R(-Z_{\mathrm{nm}}),\qquad
\Delta=\Delta_{\min}+12Z_{\mathrm{nm}},\qquad
\deg\Delta_{\min}=12\chi(\mathcal O_P)\le24.
}
\tag{26}
$$

The minimal Weierstrass convention and scaling criterion are the characteristic-zero formulas in [Schütt–Shioda, §4.8 and §4.9](https://arxiv.org/pdf/0907.0298). Here $R$ is indeed the initial fundamental line: finite double-cover adjunction over $\mathbf P(V)$ gives

$$
\omega_{P_0/C}=f^*(N|_C\otimes K_C^{-1})=f^*R
$$

on the normal double-plane model $P_0$ of (22), and its connected finite fibres give $f_*\omega_{P_0/C}=R$. The generic model with its rational point has the same Weierstrass invariants. Taking the minimal elliptic model removes precisely (25).

When $g(C)=1$, (4) gives $\chi(\mathcal O_P)=0$, so

$$
\boxed{\Delta_{\min}=0,\qquad \Delta=12Z_{\mathrm{nm}}.}
\tag{27}
$$

Thus every collision in this clean elliptic-contact sector is a nonminimal defect of the displayed normal model. Equations (26)–(27) are not an upper bound for $Z_{\mathrm{nm}}$; the full correction is retained.

## A rational clean contact gives a concrete source contraction

Suppose $g(C)=0$ in the clean scope, and write $p=C^2>0$. Then

$$
K_D\cdot C=-p-2<0,\qquad h^0(D,K_D)=0.
$$

The actual companion is birationally ruled. A ruling base of positive genus is impossible: the positive-square rational curve $C$ on a resolution would have to be vertical, while every vertical curve has nonpositive square. Hence a smooth resolution $\nu:S\to D$ is rational. Serre duality on the Gorenstein surface gives $H^2(D,\mathcal O_D)=0$. The Leray sequence, together with $H^1(S,\mathcal O_S)=H^2(S,\mathcal O_S)=0$, forces $R^1\nu_*\mathcal O_S=0$. Thus all singularities of $D$ are rational, and its Gorenstein singularities are Du Val.

The sequence for the Cartier curve $C$ gives

$$
h^0(D,\mathcal O_D(C))=p+2,
$$

and the complete system is generated: its restriction generates $\mathcal O_C(p)$, and the defining section of $C$ is nonzero off $C$. Since $C$ is ample, this system gives a finite map to $\mathbf P^{p+1}$. Its degree times the degree of its nondegenerate surface image is $p$. That image has degree at least its codimension plus one, namely $p$. Thus the map is finite birational onto a surface of minimal degree, and is an isomorphism because those surfaces are normal.

The classification gives $D\simeq\mathbf P^2$, a smooth rational normal scroll, or the quadric cone; see [Eisenbud–Green–Hulek–Popescu, *Small Schemes and Varieties of Minimal Degree*, Theorem 0.1](https://www.math.stonybrook.edu/~sorin/eprints/2-regular.pdf). A cone over a rational normal curve of degree greater than two is excluded by the Gorenstein condition: its vertex has cyclic quotient type $\frac1p(1,1)$, which is Gorenstein only for $p=1,2$. Therefore

$$
\boxed{D^3=K_D^2\in\{8,9\}.}
\tag{28}
$$

The following actual Cartier divisors on $X$ support the contraction.

| Contact surface | Supporting divisor on $X$ | Restriction to $D$ |
| --- | --- | --- |
| Smooth scroll $\mathbb F_e$, $C=C_0+b f$, $p=2b-e\ge2$ | $N+D$ | $(p-2)f$ |
| $\mathbf P^2$, $C=aH$, $a\in\{1,2\}$ | $3N+2aD$ | $0$ |
| Quadric cone, $C$ its hyperplane class | $N+D$ | $0$ |

The restrictions follow from $N|_D=2C$ and $D|_D=K_D$. Each displayed divisor is big because it is a positive ample class plus an effective multiple of $D$. It is nef because its restriction is nef on $D$, and every curve outside $D$ has positive intersection with its ample summand and nonnegative intersection with $D$.

The basepoint-free theorem gives a projective birational contraction. Its exceptional locus is exactly $D$. For a scroll with $p>2$, it contracts the ruling fibres; for $p=2$ it contracts $D$ to a point. The other two rows also contract $D$ to a point. The nowhere-zero source canonical form gives Cartier trivial canonical divisor on the normal target, and pullback to a common resolution gives canonical singularities. Thus the contraction is crepant. No existence or projectivity of a preliminary flop is required.

This is a genuine source operation even when the raw discriminant degree $24(p+1)$ is large. The bounded number (28) is not a polarization bound: $D$ is generally not nef, and no bound on the untouched source or on the contraction endpoint is inferred from it alone.

## An elliptic clean contact also contracts

Suppose instead $g(C)=1$. Then $p=C^2>0$ and $K_D\cdot C=-p$, so again $H^2(D,\mathcal O_D)=0$. A ruled resolution has base genus at most one. One way to see this is to map the positive-square curve $C$ to the ruling base: it is horizontal, and a nonconstant map from an elliptic curve cannot have a target of genus greater than one. Consequently

$$
q(D)\le q(S)\le1.
$$

If $q(D)=0$, use the residue sequence

$$
0\longrightarrow\omega_D\longrightarrow\omega_D(C)
\longrightarrow\omega_C\longrightarrow0.
$$

Serre duality gives $H^1(D,\omega_D)=0$. There is a section of $K_D+C$ whose restriction is the nonzero constant on $C$. Its effective zero divisor is disjoint from the ample $C$ and hence empty. Thus

$$
\boxed{K_D\sim-C.}
\tag{29}
$$

The actual divisor $N+2D$ is nef and big and restricts to zero on $D$. It is positive on every curve outside $D$, so its semiample contraction contracts exactly $D$ to a point and is crepant by the same canonical-form argument. Here $D^3=p=\delta/24$; this calculation does not make that degree uniformly bounded.

If $q(D)=1$, the Leray sequence and $q(S)\le1$ show that all singularities of $D$ are rational, hence Du Val. The minimal resolution is crepant. Its ruling base is elliptic, and $C$ maps to it étale. The degree is one: otherwise base change along this étale map splits the inverse image of $C$ into at least two disjoint positive-square sections, contradicting the Hodge index theorem. Thus $C$ is a section of the ruling.

Every other component of a ruling fibre is $C$-null. Since $C$ is the pullback of an ample divisor on $D$, those components are exactly resolution-exceptional $(-2)$-curves. The component $F_0$ met by $C$ has multiplicity one. Since $K_S$ has degree zero on all the other components and $K_S\cdot F=-2$, one has $K_S\cdot F_0=-2$. Adjunction gives $F_0^2=0$. The identity $F\cdot F_0=0$ and connectedness of the fibre then exclude any other component. Hence there are no exceptional curves and $D$ itself is a smooth $\mathbf P^1$-bundle over its elliptic ruling base.

Now $2C+K_D$ is pulled back from a degree-$p$ line bundle on that base. Therefore

$$
\boxed{(N+D)|_D=2C+K_D}
\tag{30}
$$

is nef and vanishes precisely on the ruling fibres. The big nef divisor $N+D$ produces the actual projective crepant ruling contraction, and $D^3=K_D^2=0$.

These two cases finish the clean-contact model production. They retain $\Sigma$ and $Z_{\mathrm{nm}}$ as actual divisors; the contraction is not asserted to erase the full normal-closure defect or to produce a smooth Calabi–Yau endpoint.

## The broader normal-jet defect is still charged

For a generically ordinary quadruple curve, the clean hypotheses can fail at finitely many points. Saturate the generic linear normal equation

$$
d_1:V=N_{C/X}\longrightarrow\mathcal O_X(D)|_C.
$$

Write its image as $\mathcal O_X(D)|_C(-Z_d)$, with $Z_d\ge0$, and let $M$ be its line kernel. Let $Z_s$ be the zero divisor of the generically nonzero restriction $s_2|_{M^2}$. The discriminant of the full quartic normal form remains a section of $(N|_C\otimes K_C^{-1})^{12}$, and

$$
\boxed{3Z_s+6Z_d\le\Delta.}
\tag{31}
$$

Indeed, at a point with uniformizer $\tau$ write $d_1=\tau^b x$ and $s_2=A z^2+Bzx+Cx^2$, with $\operatorname{ord}A=\operatorname{mult}Z_s$. The quartic is $s_2^2+x^3(Dz+Ex)$, where $D,E$ are both divisible by $\tau^{3b}$. Its polynomial discriminant satisfies the universal identity

$$
\operatorname{Disc}\bigl((Az^2+Bzx+Cx^2)^2+x^3(Dz+Ex)\bigr)
\in A^3(D,E)^2.
$$

This follows by the ordinary resultant expansion; after division by $A^3$, every monomial has total degree at least two in $D,E$. Taking orders gives (31).

Equation (31) charges these first normal-jet failures to the raw collision divisor. It does not remove them. The Hodge-index argument which makes $C$ ample on normal $D$, and hence the explicit contractions above, requires $Z_s=Z_d=0$ together with the stated clean local condition on $s|_D$. No bound for arbitrary higher singularities is inferred from their first-jet multiplicities.

## Odd finite collisions charge the genus

Return to a generic ordinary odd curve of multiplicity $m\ge7$, with $N$ ample and finite normal direction curve $\Gamma\to C$. Suppose the cubic-contact prime has generic multiplicity one along $C$. The full inclusion (11) applies because the generic gap is still one or three. It also excludes any vertical component of $D'|_E$. Thus the linear normal equation of $D$ has no common zero on $C$: the divisor $D$ is smooth along the whole curve, even if this was initially assumed only generically.

Let $M\subset V=N_{C/X}$ be its tangent normal line, and put

$$
p=\deg M,\qquad n=\deg V=2g(C)-2,
\qquad \ell=N\cdot C>0.
$$

The direction of $M$ is a section $\Xi\subset E$ and a reduced component of $\Gamma$ at its generic point. Let

$$
c=(\Gamma-\Xi)\cdot\Xi\ge0.
$$

The ruled-surface intersection calculation and the binary-form discriminant line give

$$
\boxed{
c=2\ell-(m-2)p-n,\qquad
\delta_m=(m-1)(4\ell-mn),\qquad
2c\le\delta_m.
}
\tag{32}
$$

For the first identity, $\Gamma\cdot\Xi=2\ell-mp$ and $\Xi^2=n-2p$. For the last inequality, factor the binary form by the tangent linear factor. Its discriminant is the discriminant of the residual form multiplied by the square of the resultant. The resultant divisor has degree $c$, and the remaining discriminant divisor is effective. This keeps collision multiplicities, not merely their support.

On the smooth surface neighborhood of $C$ in $D$, let $k$ be the vanishing order of $s|_D$ along $C$. The tangent direction of $D$ is a zero of the degree-$m$ normal branch, so (3) restricted to $D$ gives $2k\ge m+1$. The nonzero leading restriction jet is a section of $N|_C\otimes M^{-k}$, hence $\ell\ge kp$. For $p\ge0$ this yields $\ell\ge(m+1)p/2$; for $p<0$ the same latter inequality follows from $\ell>0$. Thus

$$
\ell\ge\frac{m+1}{2}p.
\tag{33}
$$

Eliminating $\ell$ and $p$ from (32)–(33) gives

$$
n\le\frac{2(m+1)c}{m-2}
-\frac{3\delta_m}{(m-1)(m-2)}
\le\frac{m+2}{m-1}\delta_m.
\tag{34}
$$

The discriminant degree is an even multiple of $m-1$, because $n=2g(C)-2$ is even. It cannot be zero: a finite generically reduced direction cover with zero discriminant is finite étale, excluded by the global odd theorem. Thus $\delta_m\ge2(m-1)\ge12$. Equation (34) consequently gives

$$
g(C)\le\frac{m+3}{2(m-1)}\delta_m\le\frac56\delta_m,
$$

proving (7).

For a finite collection of reverse source curves satisfying this incoming-contact hypothesis, set $A=\sum_i\delta_{m_i}$. The actual corresponding companions $D_i$ are birationally ruled over those curves. Their divisor classes span a space of dimension at most $A/12$, and their Gysin images satisfy

$$
\boxed{
\dim_{\mathbf Q}\sum_i\operatorname{im}
\bigl(H^1(\widetilde D_i,\mathbf Q)(-1)\longrightarrow H^3(X,\mathbf Q)\bigr)
\le2\sum_i g(C_i)\le\frac53A.
}
\tag{35}
$$

The smooth resolutions $\widetilde D_i$ have $h^{1,0}=g(C_i)$ by the actual ruling. Equation (35) is a bound for these represented source contributions. It does not identify them with all of $H^3(X)$, and it does not bound $A$ independently of the source.

## Remaining production gate

The odd theorem excludes an entire projective ordinary-contact sector without requiring irreducibility of the total branch or normality of the companion. The quadruple theorem controls the minimal elliptic residue even in the presence of finite collisions. The clean calculation retains the exact positive contact remainder and constructs an actual crepant contraction of the companion. The odd calculation charges genera and represented Hodge contributions to discriminant multiplicity.

The raw collision divisor can still have unbounded nonminimal multiplicity. Singular contact centres, higher common-tangent contact with a companion of multiplicity greater than one, and nonample half-branch classes remain outside the quantitative calculation. The minimal elliptic residue bound does not itself bound singularities on the full threefold normalization or produce an effective norm endpoint.

The full source-incidence traces in [cubic-cycle-production.md](cubic-cycle-production.md) also contain represented primes over higher target centres. They cannot be replaced by the generic cubic-contact companions studied here; a source prime of contact order one or two is not covered by the cubic-contact inclusion. No step drops that additional inventory or treats a target blowup as a decrease of an invariant.

Accordingly, these results do not prove the unrestricted Hodge-bound proposition. The remaining concrete gate is to control the nonminimal collision and jet contribution outside the clean sector, and to compare the complete source invariant across the produced contractions, including their canonical endpoint and the untouched defect inventory.
