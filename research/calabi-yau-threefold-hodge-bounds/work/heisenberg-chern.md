# Heisenberg quotient with very ample Chern degree twelve

## Result

There is a fixed smooth projective Calabi–Yau threefold $Y$, with

\[
\pi_1(Y)\simeq (\mathbf Z/3)^2,\qquad h^{1,1}(Y)=4,\qquad h^{2,1}(Y)=0,
\]

and a sequence of primitive very ample integral line bundles $H_n$ such that

\[
c_2(Y)\cdot H_n=12,\qquad H_n^3\longrightarrow\infty.
\]

More precisely, $Y\to W$ is the crepant resolution of the second Heisenberg quotient in [Gleißner–Kotonski, Theorem 1.1, table row 8, p. 2](https://arxiv.org/pdf/2204.01414). There is a line bundle $H_0$ with

\[
H_0^{\otimes3}\simeq\mathcal O_Y(-B_1-2B_2-3B_0),
\]

where $B_0,B_1,B_2\simeq\mathbf P^2$ are the three exceptional divisors. For an ample line bundle $A$ on $W$, the bundles

\[
H_n=H_0\otimes f^*A^{\otimes n}
\]

are very ample for every sufficiently large $n$, and satisfy

\[
H_n^3=n^3A^3-12,\qquad c_2(Y)\cdot H_n=12.
\]

Their volume-normalized Ricci-flat metrics have uniformly bounded diameter and uniform ball-volume noncollapse, while their normalized second-Chern energy tends to zero. Thus fixing the very ample Chern degree at twelve does not bound polarization degree, even on one fixed threefold and under these metric bounds.

The explicit flat-bundle construction and its verification below are deductions made in this exploration; the cited classification supplies the quotient, its action, its singularity type, and its topology. This is a complete construction, recorded for subsequent independent review. It does not settle the uniform Hodge-bound problem.

## Classification context

If a smooth projective Calabi–Yau threefold has finite fundamental group and a big nef divisor $D$ with $c_2D=0$, base-point freeness gives a birational $c_2$-contraction. [Oguiso–Sakurai, Theorem 3.4, p. 26](https://arxiv.org/pdf/math/9909175) gives four group-theoretic types: the Klein quotient, the Beauville quotient, a free cyclic quotient of the latter, and a free $(\mathbf Z/3)^2$ quotient of the latter. An isomorphic contraction would instead have an étale abelian cover, so cannot occur with finite fundamental group.

The fine classification has eight contraction pairs: one Klein model, one Beauville model, four models with fundamental group $\mathbf Z/3$, and two Heisenberg models with fundamental group $(\mathbf Z/3)^2$. The source is Gleißner–Kotonski, Theorem 1.1; its Remark 2.5 explains the étale Beauville cover and rigidity. The two Heisenberg actions use different integral lattices even though their displayed complex linear representations agree. In particular, treating the displayed coordinates as a standard product polarization would give incorrect intersection arithmetic.

## Explicit quotient

Set

\[
\zeta=e^{2\pi i/3},\qquad R=\mathbf Z[\zeta],\qquad
t=\frac{1+2\zeta}{3},\qquad u=(1,1,1).
\]

Let

\[
\Lambda=R^3+\mathbf Z(t,t,t)+\mathbf Z(t,-t,0),
\qquad T=\mathbf C^3/\Lambda.
\]

Write $P(z_1,z_2,z_3)=(z_3,z_1,z_2)$ and $D=\operatorname{diag}(1,\zeta^2,\zeta)$. The generators act by

\[
g(z)=Pz+(t,0,0),\qquad
h(z)=Dz+\frac23u,\qquad k(z)=\zeta z.
\]

On $T$ they satisfy

\[
g^3=h^3=k^3=1,\qquad [g,k]=[h,k]=1,\qquad [g,h]=k,
\]

where $[g,h]=ghg^{-1}h^{-1}$. Thus they generate the order-27 Heisenberg group $G$. Its only nonidentity elements with fixed points are $k,k^2$. There are 27 $k$-fixed points, grouped into three $G/\langle k\rangle$-orbits of size nine. Consequently $W=T/G$ has exactly three singularities of type $\frac13(1,1,1)$. Its unique crepant resolution $f:Y\to W$ has three disjoint exceptional planes, each with normal bundle $\mathcal O_{\mathbf P^2}(-3)$.

## Lattice character

Put

\[
e=(1,0,0),\qquad s=t(1,-1,0),\qquad w=t(1,1,1),\qquad
q=t^{-1}=-1-2\zeta.
\]

Then

\[
\Lambda=Re\oplus Rs\oplus Rw.
\]

Indeed,

\[
e_2=e-qs,\qquad e_3=qw-2e+qs,
\]

and the extra generators in the displayed definition of $\Lambda$ are $s,w$. Multiplication by $\zeta$ preserves that lattice because $(\zeta-1)t=\zeta^2$, so the equality with the displayed $R$-span follows in both directions.

Let $\epsilon:R\to\mathbf F_3$ be reduction modulo $(\zeta-1)$, so $\epsilon(\zeta)=1$. Define

\[
\lambda(\alpha e+\beta s+\gamma w)=\epsilon(\beta).
\]

This is a nonzero lattice character. Its invariance under $P,D,\zeta$ can be checked from

\[
\begin{array}{c|ccc}
 & e & s & w\\\hline
P & e-qs & (1+2\zeta)e-2s-w & w\\
D & e & \zeta e+\zeta^2s & (2+\zeta)e+(\zeta-\zeta^2)s+\zeta w.
\end{array}
\]

Here $\epsilon(q)=\epsilon(1+2\zeta)=\epsilon(\zeta-\zeta^2)=0$ and $\epsilon(-2)=1$. Hence each column has the same $\lambda$-value as the original basis vector. Scalar multiplication by $\zeta$ also preserves $\lambda$.

## Equivariant flat bundle

Define the order-three flat holomorphic line bundle on $T$

\[
M=(\mathbf C^3\times\mathbf C)/\bigl((z,v)\sim(z+\ell,\zeta^{\lambda(\ell)}v)\bigr)_{\ell\in\Lambda}.
\]

Since $T$ is projective, this holomorphic line bundle is algebraic. Let the affine lifts $G,H,K$ of $g,h,k$ act on the product by their indicated affine action on the first factor and the identity on the second factor. The invariance of $\lambda$ makes each such map well-defined on $M$.

It remains to check that they satisfy the Heisenberg relations on $M$, rather than merely on $T$. If $T_v$ denotes translation by $v\in\Lambda$ on the universal cover, direct affine multiplication gives

\[
\begin{aligned}
G^3&=T_w,& H^3&=T_{2e},&K^3&=1,\\
KGK^{-1}&=T_{\zeta^2e}G,&
KHK^{-1}&=T_{-2\zeta^2w}H,\\
[G,H]&=T_{-\zeta^2e+2\zeta^2w}K.
\end{aligned}
\]

Every displayed translation lies in $Re+Rw\subset\ker\lambda$. It therefore acts trivially on $M$ after passing to the lattice quotient. All the Heisenberg relations hold, giving an honest $G$-linearization. Moreover $M^{\otimes3}$ is equivariantly trivial: its lattice monodromy is trivial and all three affine generators still act trivially on its fibre.

## Local character and Cartier extension

For a $k$-fixed point represented by $p\in\mathbf C^3$, write

\[
(\zeta-1)p=\ell\in\Lambda.
\]

The map $K$ sends $(p,v)$ to $(p+\ell,v)$, which equals $(p,\zeta^{-\lambda(\ell)}v)$ in $M$. Thus its stabilizer character is $\zeta^{-\lambda(\ell)}$.

The fixed-point group identifies with $\Lambda/(\zeta-1)\Lambda\simeq\mathbf F_3^3$. The nonzero functional $\lambda$ takes each of its three values nine times. Since $k$ is central and $M$ is honestly linearized, its character is constant along each $G/\langle k\rangle$-orbit. Each orbit has nine points, so the three singularities of $W$ have the three distinct local characters $1,\zeta,\zeta^2$.

On the smooth locus $U=W_{\mathrm{reg}}$, the linearized bundle descends to a line bundle $L_U$ with $L_U^{\otimes3}\simeq\mathcal O_U$. Extend it reflexively across the three singular points. On the smooth variety $Y$, a Cartier extension of its pullback from $Y\setminus(B_0\cup B_1\cup B_2)$ exists: take the closure of a divisor representing the line bundle on that open set.

The sign convention can be fixed explicitly. On the punctured scalar quotient, the line bundle associated to the character

\[
(z,v)\longmapsto(\zeta z,\zeta^r v)
\]

is the restriction of $\mathcal O_{\mathbf P^2}(r)$ from the local resolution $\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)$. For $r=1$, interpret $v$ as the value of a covector on the vector $z$; replacing $z$ by $\zeta z$ multiplies that value by $\zeta$. This establishes the congruence $\deg(H|_{B_r})\equiv r\pmod3$.

Tensoring an extension by $\mathcal O_Y(B_r)$ changes that degree by $-3$. Choose and label the extensions so that

\[
H_0|_{B_1}=\mathcal O_{\mathbf P^2}(1),\qquad
H_0|_{B_2}=\mathcal O_{\mathbf P^2}(2),\qquad
H_0|_{B_0}=\mathcal O_{\mathbf P^2}(3).
\]

The cube $H_0^{\otimes3}$ is trivial away from the exceptional divisor and therefore equals $\mathcal O_Y(\sum a_rB_r)$. Restriction to $B_r$ gives $3d_r=-3a_r$, proving the exact relation

\[
H_0^{\otimes3}\simeq\mathcal O_Y(-B_1-2B_2-3B_0).
\]

## Relative embedding

The resolution of $\frac13(1,1,1)$ is the blowup of the vertex of the cone over the third Veronese surface. It is $\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)$. Its map to the cone together with its projection to $\mathbf P^2$ is a closed embedding into the product of the cone with $\mathbf P^2$. Consequently the pullback of $\mathcal O_{\mathbf P^2}(1)$ is relatively very ample; composing with a Veronese embedding proves the same for every $\mathcal O_{\mathbf P^2}(d)$, $d\ge1$.

Each restriction of $H_0$ near the exceptional divisor is such a bundle with $d=1,2,3$. Away from the exceptional divisor, $f$ is an isomorphism. Thus $H_0$ is $f$-very ample. This is a local assertion on the base and can be checked in the étale local quotient model. If $A$ is ample on $W$, the standard relative embedding argument then makes $H_0\otimes f^*A^{\otimes n}$ very ample for all sufficiently large $n$.

For a line $\ell_1\subset B_1$, one has $H_n\cdot\ell_1=1$. Therefore every $H_n$ is primitive in the integral divisor lattice, including modulo torsion: divisibility by an integer $m>1$ would make this intersection divisible by $m$.

## Chern calculation

Let $\ell_r$ be a line in $B_r$. The tangent bundle on $Y\setminus\bigcup B_r$ has a finite étale cover by an open subset of the abelian threefold $T$, so its second Chern class vanishes rationally. Chow localization supports $c_2(Y)$ on the exceptional planes. Since each $\mathrm{CH}_1(B_r)$ is generated by $\ell_r$, write $c_2(Y)=\sum a_r[\ell_r]$ in $\mathrm{CH}_1(Y)_{\mathbf Q}$. Adjunction gives

\[
c_2(Y)\cdot B_r=e(\mathbf P^2)-K_{\mathbf P^2}^2=3-9=-6,
\qquad B_r\cdot\ell_r=-3.
\]

The exceptional divisors are disjoint, so

\[
c_2(Y)=2([\ell_0]+[\ell_1]+[\ell_2]).
\]

In particular $c_2(Y)\cdot H_0=2(3+1+2)=12$, while $c_2(Y)\cdot f^*A=0$. Also $B_r^3=9$ and every mixed intersection between $f^*A$ and an exceptional divisor vanishes. Therefore

\[
H_0^3=-\frac{1^3+2^3+3^3}{3}=-12,
\qquad
H_n^3=n^3A^3-12.
\]

The elementary plane-degree estimate and the construction give the rigorous interval

\[
6\ \le\ \min\{c_2(Y)\cdot H:H\text{ very ample}\}\ \le\ 12.
\]

This flat-bundle construction alone does not determine the exact minimum. The subsequent [integral lattice calculation](heisenberg-progression.md) excludes degree six, and a separate [equivariant positive-bundle construction](heisenberg-minimum.md) attains degree eight. Thus the exact minimum on this fixed model is eight. The degree-twelve construction and its other conclusions remain valid.

## Ricci-flat degeneration

Write $d_n=n^3A^3-12$ and let $g_n$ be the Ricci-flat metric whose Kähler class is

\[
\alpha_n=\frac{c_1(H_n)}{d_n^{1/3}}.
\]

Then $\int_Y\alpha_n^3=1$, so $\operatorname{Vol}_{g_n}(Y)=1/6$, and

\[
\alpha_n\longrightarrow\alpha_\infty
=\frac{f^*c_1(A)}{(A^3)^{1/3}},\qquad
c_2(Y)\cdot\alpha_n=\frac{12}{(n^3A^3-12)^{1/3}}\longrightarrow0.
\]

The limit class is pulled back from a flat orbifold Kähler class on $W=T/G$. Indeed, the pullback of $A$ to $T$ has a translation-invariant flat Kähler representative, and uniqueness in its class makes that representative $G$-invariant. [Ruan–Zhang, Corollary 1.1](https://arxiv.org/pdf/0905.3424) gives Gromov–Hausdorff convergence of these Ricci-flat metrics on the crepant resolution to the flat orbifold metric on $W$.

Consequently there is $D_0<\infty$ with $\operatorname{diam}_{g_n}Y\le D_0$. Bishop–Gromov comparison then gives

\[
\operatorname{Vol}_{g_n}B(x,r)
\ge\frac16\left(\frac r{D_0}\right)^6,
\qquad x\in Y,\quad0<r\le D_0.
\]

The Ricci-flat Chern–Weil identity identifies $c_2(Y)\cdot\alpha_n$ with a fixed positive multiple of $\int_Y|\operatorname{Rm}_{g_n}|^2\,dV_{g_n}$. Thus the normalized curvature energy tends to zero despite these diameter and noncollapse bounds. The topology and Hodge numbers remain fixed; this is an obstruction to a degree or general energy-gap argument, not a family with unbounded Hodge numbers. The example is compatible with the integral neck-scale restriction and conditional cap count in [polarized-neck.md](polarized-neck.md), and its Picard rank four does not conflict with the conditional rank-one theorem in [rank-one-energy.md](rank-one-energy.md).

## Source

* C. Gleißner and J. Kotonski, [*Crystallographic Groups and Calabi–Yau 3-folds of Type III₀*](https://arxiv.org/pdf/2204.01414), Theorem 1.1 and its table, pp. 1–2; Remark 2.5, pp. 4–5. The table's row 8 is the quotient used here.
* K. Oguiso and J. Sakurai, [*Calabi–Yau Threefolds of Quotient Type*](https://arxiv.org/pdf/math/9909175), Theorem 3.4, p. 26, for the birational $c_2$-contraction classification and the Picard and fundamental-group data.
* X. Ruan and Y. Zhang, [*Convergence of Calabi–Yau Manifolds*](https://arxiv.org/pdf/0905.3424), Corollary 1.1, for Ricci-flat convergence from a crepant resolution to the Calabi–Yau orbifold.
