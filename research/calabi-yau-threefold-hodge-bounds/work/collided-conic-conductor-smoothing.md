# Smoothing a conic blowup with collided conductor points

Date: 2026-10-25. Status: new local differential and conductor calculation, pending separate mathematical review. This extends the actual nodal conic-blowup theorem to vertical double fibres whose two pinch points collide, and extends its Hodge estimate to nodes on the normal part of the exceptional divisor. No deformation separating the pinch points is required.

## Result

Retain the global setup of the [nodal-blowup smoothing theorem](nodal-blowup-nonnormal-conic-smoothing.md): the projective Gorenstein canonical Calabi–Yau target $Z$ is locally a hypersurface along its reduced singular locus $B\simeq\mathbf P^1$, has generic transverse type $A_1$, and its actual reduced-centre blowup is a normal crepant morphism

$$
g:W=\operatorname{Bl}_B Z\longrightarrow Z.
\tag{1}
$$

Assume $W$ has only ordinary double points, all on its integral exceptional Cartier divisor $F$, and admits a projective small resolution $\pi:X\to W$ with $X$ a smooth strict Calabi–Yau threefold. Assume $p:F\to B$ is a flat plane-conic bundle with rational normalization resolution. Require that $F$ be normal Du Val away from finitely many fibres, and that each nonnormal fibre have an analytic conic equation

$$
x^2+t^2y^2+t^n z^2=0,
\qquad n\ge2,
\qquad [x:y:z]\in\mathbf P^2.
\tag{2}
$$

Let $m$ be the number of these fibres, $r$ the number with $n\ge3$, and $n_0$ the number of nodes of $W$ on the normal part of $F$. Put

$$
E=\pi^*F,\qquad d=F^3=E^3,
\qquad \nu:N\longrightarrow E,
\qquad \kappa=\text{the total Du Val rank of }N.
\tag{3}
$$

The normalization $N$ is Du Val; in particular, $\kappa$ is defined on the normalization after the small resolution. It includes the $A_{n-3}$ point for each fibre with $n\ge4$ and any Du Val singularities remaining over the normal part of $F$.

The natural free-coefficient map is surjective:

$$
\boxed{T\operatorname{Def}(Z)\twoheadrightarrow
H^0\bigl(B,\mathcal O_B(4-d)\bigr).}
\tag{4}
$$

For $d\le4$, this produces an actual full projective smoothing to a smooth strict Calabi–Yau threefold $T$. The [one-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md) then decreases the carried null-prime count in its full-ring scope, with the previously established polarization and minimum transport.

Every actual projective smoothing in this setup, whether constructed by (4) or otherwise, satisfies

$$
\boxed{
\begin{aligned}
e(X)-e(T)&=28-4d+6m+2n_0,\\
\rho(X/Z)&\le9-d-m-\kappa-r.
\end{aligned}}
\tag{5}
$$

Write $S(Y)=h^{1,1}(Y)+h^{2,1}(Y)$ and $\delta=h^{1,1}(X)-h^{1,1}(T)$. Then

$$
\boxed{
\begin{aligned}
S(T)-S(X)&=14-2d+3m+n_0-2\delta,\\
\delta&\le\rho(X/Z),\\
S(T)-S(X)&\ge5m+2\kappa+2r+n_0-4.
\end{aligned}}
\tag{6}
$$

Thus the presence of any nonnormal fibre gives strictly positive Hodge-sum gain. For $m=0$, the same calculation gives a uniform loss bound of four, with the indicated improvements from the remaining Du Val rank and nodes.

## Normalization of a collided fibre

Write $\nu_0:N_0\to F$ for the normalization before the small resolution. Replacing $x$ by $t\xi$ in (2) gives

$$
N_0:\quad \xi^2+y^2+t^{n-2}z^2=0.
\tag{7}
$$

For $n=2$, the conductor $C_0$ is a smooth conic and maps two to one onto $D=\{x=t=0\}\simeq\mathbf P^1$, with two branch points. For $n\ge3$, the conductor is the reduced Cartier fibre

$$
C_0=C_0^+\cup C_0^-:
\quad t=0,\quad (\xi+iy)(\xi-iy)=0.
\tag{8}
$$

The two lines meet once and each maps isomorphically to $D$. At their meeting point, $N_0$ is smooth for $n=3$ and has an $A_{n-3}$ singularity for $n\ge4$. This follows directly from $\xi^2+y^2+t^{n-2}=0$ in the chart $z=1$. The surface singularity and its crepant resolution are the standard $A$ case; see [Reid, *The Du Val singularities*, §1](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

The conductor is reduced even when the surface has an $A_{n-3}$ point. Indeed, set $A=\mathbf C[[t,v]]$ near the meeting point. The normalization inclusion is

$$
R=A\oplus t\xi A\ \subset\ S=A\oplus\xi A,
\qquad \xi^2=-v^2-t^{n-2},
\tag{9}
$$

and its conductor ideal is $tS=(t,x)\subset R$. Thus the conductor square has $C_0=\operatorname{Spec}(S/tS)$ and $D=\operatorname{Spec}(R/(t,x))$.

The finite map $\alpha_0:C_0\to D$ is a flat double cover. Its trace-free summand is $\mathcal O_D(-1)$: in the projective conic presentation the extra coordinate $\xi$ has degree one. Equivalently, $C_0$ is connected of arithmetic genus zero, so a degree-two locally free algebra $\mathcal O_D\oplus L$ has $\chi(L)=0$. Consequently, for both the smooth and collided conductor,

$$
\mathcal Q:=\nu_{0*}\mathcal O_{N_0}/\mathcal O_F
\simeq\bigoplus_D\mathcal O_D(-1).
\tag{10}
$$

## Differential torsion at the collision

Let $\mathscr T$ be the torsion subsheaf of $\Omega_F^1$. The standard two-pinch-point computation is established in the [preceding smoothing theorem](nodal-blowup-nonnormal-conic-smoothing.md#differential-torsion-on-the-conic-model). It remains to check the meeting point of (8), including its possibly singular normalization.

Take $n\ge3$ and write

$$
f=x^2+t^2v^2+t^n,
\qquad g=\xi^2+v^2+t^{n-2},
\qquad x=t\xi.
\tag{11}
$$

The normal hypersurface $S$ in (9) has torsion-free differentials. A vector $(a,b,c)\in R^3$, interpreted as $a\,dx+b\,dt+c\,dv$, vanishes in $\Omega_S^1$ exactly when, for some $\lambda\in S$,

$$
at=2\lambda\xi,
\qquad a\xi+b=(n-2)\lambda t^{n-3},
\qquad c=2\lambda v.
\tag{12}
$$

The element $\xi$ is a non-zero-divisor in $S/(t)$, so the first relation forces $\lambda=t\mu$. Substitution gives

$$
a=2\mu\xi,
\qquad b=\mu(2v^2+nt^{n-2}),
\qquad c=2t\mu v.
\tag{13}
$$

Write $\mu=A_0+\xi A_1$ with $A_i\in A$. Requiring $a\in R$ forces $A_0\in tA$. Requiring $b\in R$ forces $A_1(2v^2+nt^{n-2})\in tA$, and reduction modulo $t$ then forces $A_1\in tA$. Therefore $\mu\in tS$. Conversely, every $\mu=t\eta$ with $\eta\in S$ gives an $R$-valued relation. Hence

$$
\ker(R^3\longrightarrow\Omega_S^1)=S\,df,
\qquad
\ker(\Omega_R^1\longrightarrow\Omega_S^1)
\simeq (S/R)\,df.
\tag{14}
$$

There is no additional finite-length torsion at the collision. The conormal transition in (14) gives the same global twist as on the standard fibre. If $F\subset P$ is the plane-conic embedding, then $\mathcal O_P(F)|_D=\mathcal O_D(2)$. Together with (10), this proves

$$
\boxed{\mathscr T\simeq
\mathcal Q\otimes\mathcal O_P(-F)|_F
\simeq\bigoplus_D\mathcal O_D(-3).}
\tag{15}
$$

The other normal Du Val points contribute no differential torsion. Pullback to a rational resolution of $N_0$ and the negativity in (15) yield $H^0(F,\Omega_F^1)=0$. Flat conic cohomology gives $Rp_*\mathcal O_F=\mathcal O_B$. In the relative cotangent sequence, the one-dimensional space $H^1(F,p^*\Omega_B^1)$ maps to the nonzero fibre Chern class. Thus

$$
\boxed{H^0(F,\Omega_{F/B}^1)=0.}
\tag{16}
$$

## Global smoothing

The proof of the [nodal-blowup smoothing theorem](nodal-blowup-nonnormal-conic-smoothing.md#cotangent-comparison-across-the-nodes) now applies without further change. Its cotangent comparison across an ordinary node depends only on $W$ and $\pi$; its actual-blowup cotangent sequence depends on the conic embedding and Cartier adjunction. The only use of the standard conductor equation in the global lifting argument was precisely the vanishing (16).

In particular, the free deformation line remains $\mathscr L=\mathcal O_B(4-d)$. The dual boundary vanishes because the relevant divisor classes have degree zero on every $g\pi$-contracted curve and descend to $Z$. For a collided double curve, its two finite degree-one preimages test the same zero degree; the descent argument therefore loses no condition at the collision. This proves (4).

For $d\le4$, choose a section of $\mathscr L$ nonzero at every dissident point and with simple zeros on the remaining transverse-$A_1$ locus. Surjectivity lifts it, the canonical locally hypersurface Calabi–Yau unobstructedness theorem integrates it, and the [unit-section theorem](unit-free-section-smoothing.md) makes the integrated family a full smoothing. The projective extension and one-divisor removal arguments are exactly those in the preceding theorem. No preliminary deformation of (2) is part of this construction.

## Node geometry and the final normalization

There are exactly three nodes of $W$ on each nonnormal fibre in (2). To see why the nodality hypothesis itself supplies the necessary cubic condition, write the target equation, after splitting off its rank-one quadratic term, as

$$
x^2+t^2y^2+t^n z^2+G(y,z,t)=0,
\qquad G\in(y,z)^3.
\tag{17}
$$

On the blowup chart $z=s$, $y=sv$, $x=su$, its equation is

$$
u^2+t^2v^2+t^n+s\,g_3(v,1)+s^2(\cdots)=0,
\tag{18}
$$

where $g_3$ is the binary cubic at $t=0$. Along the double line $s=t=u=0$, singular points are exactly the zeros of $g_3$. If $g_3$ vanished identically, the singular locus would not be isolated. At a zero $v_0$, the quadratic form contains $u^2$, the coefficient of $t^2$, and the term $s\,g_3'(v_0)(v-v_0)$, together with possible $s^2$ and $st$ terms. Nondegeneracy forces both $g_3'(v_0)\ne0$ and a nonzero $t^2$ coefficient. The same argument applies in the other projective chart. Thus $g_3$ has three distinct roots, away from the two branch positions when $n=2$ and away from the meeting position when $n\ge3$.

Near each of these nodes, the pair is analytically

$$
W:\ ab+ev=0,
\qquad F:\ e=0.
\tag{19}
$$

Either small resolution blows up exactly one of the two normalization points above the node and is an isomorphism on the other branch. This follows from the chart $e=a\lambda$, $b=-\lambda v$, where $E$ is $a\lambda=0$; the other resolution interchanges the branches. Accordingly, $N$ is obtained from $N_0$ near each conductor fibre by three ordinary point blowups, all away from the meeting point in (8).

Nodes on the normal part of $F$ cause no further conductor. At such a point $F$ is Du Val, hence klt; inversion of adjunction makes $(W,F)$ plt nearby. See [Kollár, *Families of varieties of general type*, Theorem 11.17(1)](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf#page=417). The pair identity

$$
K_X+E=\pi^*(K_W+F)
\tag{20}
$$

makes $(X,E)$ plt there. Thus $E$ is normal and klt near those exceptional curves; since it is a Cartier surface in smooth $X$, it is Gorenstein and therefore Du Val. Adjunction in (20) makes its map to $F$ a crepant partial resolution. It does not change the canonical square. Defining $\kappa$ on the final $N$ incorporates any Du Val classes extracted at these nodes.

Let $C_a$ be the total reduced conductor over the $a$th nonnormal fibre after the three point blowups. It is a smooth rational curve in the standard case and two rational curves meeting once in the collided case. As a whole it is Cartier, including at an $A_{n-3}$ meeting point. Before the blowups it is a whole conic fibre, of square zero and canonical degree $-2$. After the three blowups,

$$
C_a^2=-3,
\qquad K_NC_a=1,
\qquad C_aC_b=0\quad(a\ne b).
\tag{21}
$$

Finite normalization duality and Cartier adjunction give

$$
\nu^*\omega_E=\omega_N\Bigl(\sum_a C_a\Bigr),
\qquad
d=K_N^2-m,
\qquad K_N^2=d+m.
\tag{22}
$$

The minimal resolution of $N$ is rational and crepant, so

$$
b_2(N)=10-d-m-\kappa.
\tag{23}
$$

## Conductor topology and curve rank

Write $C=\coprod C_a$, $D=\coprod D_a$, and $\alpha:C\to D$ for the conductor map. The normalization-conductor square gives the exact sequence of rational constant sheaves

$$
0\longrightarrow\mathbf Q_E
\longrightarrow\nu_*\mathbf Q_N\oplus\mathbf Q_D
\longrightarrow\alpha_*\mathbf Q_C\longrightarrow0.
\tag{24}
$$

The stalk calculation at a collided point is still exact: its normalization preimage is a single point, and the two conductor branches meet there. Away from that point the usual two-branch calculation applies. Thus (24) does not require $C$ to be smooth.

Both $C$ and $D$ are disjoint unions of rational trees, so $H^1(C,\mathbf Q)=H^1(D,\mathbf Q)=0$. Their second Betti numbers are

$$
b_2(C)=m+r,
\qquad b_2(D)=m.
\tag{25}
$$

For a standard conductor component, $\alpha^*$ acts on $H^2$ by multiplication by two. For a collided component, it is the diagonal map $\mathbf Q\to\mathbf Q^2$, since the two lines each map with degree one.

The remaining direction for each collided component comes from $H^2(N,\mathbf Q)$. Choose any one of the three exceptional curves $L$ of the normalization point blowups over that fibre. It is a Cartier curve in the smooth locus of $N$, meets exactly one of the two conductor components transversely once, and misses every other conductor fibre. Hence $c_1(\mathcal O_N(L))$ has restriction vector $(1,0)$ or $(0,1)$ on that pair of components. Together with the diagonal vector from $H^2(D)$, this spans their full $H^2$. Doing this separately at each collided fibre proves that

$$
H^2(N,\mathbf Q)\oplus H^2(D,\mathbf Q)
\longrightarrow H^2(C,\mathbf Q)
\quad\text{is surjective}.
\tag{26}
$$

The cohomology of (24), (23), and (25) now gives

$$
\boxed{b_2(E)=b_2(N)-r=10-d-m-\kappa-r.}
\tag{27}
$$

All $X\to Z$ contracted curves lie in $E$ and map to points of $B$. The pushforward $H_2(E,\mathbf Q)\to H_2(B,\mathbf Q)$ has rank one, since a curve section of the projective surface $E\to B$ dominates $B$. Therefore their numerical span has dimension at most $b_2(E)-1$. This proves the relative Picard-rank bound in (5).

## Euler and Hodge calculation

The virtual-Chern argument in the [nodal conic-blowup cost theorem](nodal-conic-blowup-hodge-gain.md#virtual-euler-calculation-on-the-singular-blowup) uses the actual conic-blowup cotangent class, Cartier adjunction, and $\chi(\mathcal O_F)=1$. Those ingredients hold here; neither the conductor's smoothness nor the location of the ordinary nodes enters the calculation. It therefore gives

$$
e_{\mathrm{vir}}(W)-e_{\mathrm{vir}}(Z)=28-4d.
\tag{28}
$$

There are $3m+n_0$ ordinary nodes. Each contributes two to the difference between the Euler characteristic of its small resolution and its virtual Euler characteristic. For an actual smoothing $T$ of $Z$, deformation invariance of virtual Chern numbers gives $e_{\mathrm{vir}}(Z)=e(T)$. Thus

$$
e(X)-e(T)=28-4d+2(3m+n_0),
\tag{29}
$$

which is the first formula in (5). The established Picard-extension argument gives $\delta\le\rho(X/Z)$. The strict Calabi–Yau Euler identity and (29) give the equality in (6); substitution of the rank bound yields

$$
\begin{aligned}
S(T)-S(X)
&\ge14-2d+3m+n_0-2(9-d-m-\kappa-r)\\
&=5m+2\kappa+2r+n_0-4.
\end{aligned}
\tag{30}
$$

This theorem requires an actual nodal reduced-centre blowup and an actual projective small resolution. It does not assert that an arbitrary nonnormal exceptional surface produces those threefold models. Once those models and the local exponent condition (2) are supplied, however, collided conductor points and additional nodes on the normal part introduce no further smoothing or Hodge-cost obstruction.
