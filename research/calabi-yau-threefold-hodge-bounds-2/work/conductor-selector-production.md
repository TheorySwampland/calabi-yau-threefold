# The second conductor field has degree at most six

Date: 2026-10-28. Starting state: b151f8f. Status: a new actual field operation and exact normal-jet geometry, with proofs below; pending separate mathematical review. The operation has degree at most six outside an inherited bounded alternative. Properness is produced under the explicit generic-normality test below, not asserted universally.

## Result and source

Retain the smooth Picard-one, ample free minimum, one-generator line-conductor source of [the actual projection theorem](projection-source-production.md#source-and-result). The full inverse conductor $D$ is smooth elliptic. Put

$$
F=\mathbf C(X),\quad V=H^3\ge730,\quad
c=c_2(X)H\ge0,\quad r=h^0(X,H)=\frac{2V+c}{12},
$$

$$
L_D=H|_D,\quad \deg L_D=2,\quad N=N_{D/X},\quad
\det N\simeq\mathcal O_D,\quad H^0(D,N)=H^1(D,N)=0.
\tag{1}
$$

Let $p:D\to\mathbf P^1$ be the original conductor double cover, so $L_D=p^*\mathcal O(1)$. On

$$
\pi:W=\operatorname{Bl}_D X\to X,\qquad E=\operatorname{Exc}(\pi),
$$

the first conductor divisor $M=\pi^*H-E$ is free, with $M^3=V-6$. Its complete space is $U_1=H^0(X,\mathcal I_D(H))$, of dimension $r-2$.

The proper first-field branch is closed by [conductor-field-production.md](conductor-field-production.md). Here its degree is one. Define the next system from the actual source:

$$
U_2=H^0(X,\mathcal I_D^2(H)),\qquad
K_2=\mathbf C(s/s_0:s\in U_2)\subset F.
\tag{2}
$$

The [first normal-jet calculation](birational-conductor-production.md#a-necessary-test-from-the-real-second-normal-jet) gives

$$
\dim U_2=r-6,\qquad
\theta_2:U_2\longrightarrow
H^0(D,\operatorname{Sym}^2N^*\otimes L_D),\qquad
t:=\operatorname{rank}\theta_2\le6.
\tag{3}
$$

**Field theorem.** Either $h^{1,1}(X)+h^{2,1}(X)\le42$, or the actual field (2) satisfies

$$
\boxed{\operatorname{trdeg}K_2=3,\qquad 1\le[F:K_2]\le6.}
\tag{4}
$$

This conclusion includes every additional base component of the complete $U_2$-system. It assumes neither nefness nor generation of $\pi^*H-2E$.

**Properness test.** Suppose additionally that

* $N\simeq\tau\oplus\tau$ for a nontrivial two-torsion line bundle $\tau$ on $D$;
* the actual rank $t$ in (3) is at least four;
* the threefold image of $U_2$ is normal at the generic point of the surface which is the image of $E$.

Then the map is generically finite even without invoking the Hodge-$42$ alternative, and

$$
\boxed{2\le[F:K_2]\le6.}
\tag{5}
$$

The first extra hypothesis is equivalent to the first exceptional image being a quadric; that quadric is necessarily smooth. The second and third hypotheses are not produced for every source. No rational-connectedness or nonbig-extraction conclusion for this second field is asserted here.

## The actual moving divisor gives the degree bound

The space $U_2$ has dimension at least six in the stated range. Section atomicity excludes a fixed prime divisor on $X$. The inherited [image-dimension alternative](normal-selector-feedback.md#the-image-dimension-alternative) applies to this actual subsystem: a curve image is excluded by the minimum property, and a surface image places the source in the Hodge-$42$ class. Outside that class its image $Y_2\subset\mathbf P^{r-7}$ is a threefold.

Resolve the full base ideal of $U_2$ on $W$:

$$
b:T\longrightarrow W,\qquad
b^*M=B+G,\qquad G\ge0,
\tag{6}
$$

where $B$ is the generated moving divisor of this same system. The difference is effective because $U_2\subset U_1$. Both $b^*M$ and $B$ are nef, so

$$
B^3\le(b^*M)^3=V-6.
\tag{7}
$$

Every unresolved base curve, point, or infinitely near condition is retained in $G$; no reduced-base hypothesis is used.

The independent sections in $U_2$ make $Y_2$ nondegenerate. Its degree is at least its codimension plus one, namely $r-9$. Writing $e_2=[F:K_2]$, one obtains

$$
e_2(r-9)\le e_2\deg Y_2=B^3\le V-6.
\tag{8}
$$

If $e_2\ge7$, then $r\ge V/6$ gives

$$
V-6\ge7(r-9)\ge\frac{7V}{6}-63,
$$

hence $V\le342$, a contradiction. This proves (4).

The construction does not identify $B$ with $\pi^*H-2E$, and the latter divisor's cube $V-24$ is not inserted into (7). Its global nefness and actual base ideal are separate questions.

## The real jet is a complete surface restriction

Choose a general smooth $S=(s=0)$ with $s\in U_1$. Its smoothness along $D$ follows from the actual conormal generation, as in [the first-field surface calculation](conductor-field-production.md#the-exact-surface-quotient-and-its-complete-canonical-map). This smoothness statement does not require an involution. One has

$$
K_S=H|_S,\qquad K_S^2=V,\qquad
q(S)=0,\qquad p_g(S)=r-1,\qquad D_S^2=-2.
\tag{9}
$$

Because $s$ has normal order one along $D$, the local ideal identity $(\mathcal I_D^2:s)=\mathcal I_D$ gives the exact sequence

$$
0\longrightarrow\mathcal I_D
\xrightarrow{\ \cdot s\ }\mathcal I_D^2(H)
\longrightarrow\mathcal O_S(K_S-2D)
\longrightarrow0.
$$

Connectedness of $D$ and $H^1(X,\mathcal O_X)=0$ give $H^0(X,\mathcal I_D)=H^1(X,\mathcal I_D)=0$. Consequently

$$
\boxed{U_2\simeq H^0(S,K_S-2D).}
\tag{10}
$$

Thus (2) restricts to the **complete** residual canonical system on this actual surface.

The conormal sequence is

$$
0\longrightarrow L_D^{-1}\longrightarrow N^*
\longrightarrow L_D\longrightarrow0.
$$

Its symmetric-square sequence, twisted by $L_D$, is

$$
0\longrightarrow N^*
\longrightarrow\operatorname{Sym}^2N^*\otimes L_D
\longrightarrow L_D^3
\longrightarrow0.
$$

Acyclicity of $N\simeq N^*$ gives an isomorphism

$$
\boxed{
H^0(D,\operatorname{Sym}^2N^*\otimes L_D)
\xrightarrow{\sim}H^0(D,L_D^3).
}
\tag{11}
$$

Under (10)–(11), $\theta_2$ is precisely restriction of $H^0(S,K_S-2D)$ to $D$. In particular its target has dimension six.

This also records the low-rank gate exactly. Since $\chi(\mathcal O_S)=r$ and $h^0(S,2D)=1$, surface Riemann–Roch gives $h^1(S,K_S-2D)=1$. The restriction sequence then gives

$$
\boxed{
h^0(S,K_S-3D)=r-6-t,\qquad
h^1(S,K_S-3D)=7-t.
}
\tag{12}
$$

The case $t\le3$ therefore requires the last cohomology dimension to be at least four. Nothing here proves its vanishing.

## Rank four exposes an exceptional surface

Write $p_E:E\to D$ and use the convention

$$
\mathcal B_2=\mathcal O_E(2)\otimes p_E^*L_D,\qquad
(p_E)_*\mathcal B_2=\operatorname{Sym}^2N^*\otimes L_D.
\tag{13}
$$

The actual restriction of $U_2$, after dividing its normal order two, is the subsystem $\operatorname{im}\theta_2\subset H^0(E,\mathcal B_2)$.

The degree-zero bundle $N$ is semistable. Its split or unipotent description from [Atiyah's degree-zero classification](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19) also makes $\operatorname{Sym}^2N^*\otimes L_D$ semistable of slope two.

Suppose $t\ge4$ but the exceptional image is a curve $\Gamma\subset\mathbf P^{t-1}$. It is nondegenerate, so $\deg\Gamma\ge t-1\ge3$. A ruling fibre of $E$ has $\mathcal B_2$-degree two. Its image must therefore be a point; otherwise that degree would be at least $\deg\Gamma$.

The jet sections then span rank one over $\mathbf C(D)$ in $(p_E)_*\mathcal B_2$. Saturate their rank-one subsheaf to a line bundle $A_D$. Semistability gives $\deg A_D\le2$, hence $h^0(D,A_D)\le2$. This contradicts the $t$ independent sections. Thus the exceptional image is a surface.

It lies in $\mathbf P^{t-1}\subseteq\mathbf P^5$ inside the total target $\mathbf P^{r-7}$. If the total $U_2$ image had dimension two, it would equal this surface. That contradicts nondegeneracy because $\dim U_2=r-6>6$. Therefore

$$
\boxed{t\ge4\ \Longrightarrow\ \operatorname{trdeg}K_2=3.}
\tag{14}
$$

This direct dimension argument does not require that $\theta_2$ generate $\mathcal B_2$ everywhere.

## The complete exceptional map and its unique double case

The complete system $|\mathcal B_2|$ is free and ample. Indeed its pushforward in (13) has slope two on the elliptic curve; twisting by the negative of a point still has positive slope, so evaluation on each normal fibre is surjective. Semistability of the degree-zero $N$ makes its tautological class nef; the positive base degree and positive fibre degree then make $\mathcal B_2$ ample on the ruled surface. Its numerical invariants are

$$
h^0(E,\mathcal B_2)=6,\qquad \mathcal B_2^2=8.
\tag{15}
$$

**Proposition.** The complete map $E\to\mathbf P^5$ is birational unless $N\simeq\tau\oplus\tau$ with $\tau$ nontrivial two-torsion. In that exceptional case it has degree two onto $S(2,2)$.

**Proof.** If the finite map has degree greater than one, its nondegenerate image has degree at least four, so (15) forces degree two onto a surface of minimal degree. The classification gives $S(0,4)$, $S(1,3)$, $S(2,2)$, or the Veronese surface; see [Eisenbud–Green–Hulek–Popescu, Theorem 0.1](https://eisenbud.github.io/papers/pdfs/2006-002.pdf#page=2).

Every ruling fibre of $E$ is mapped as an embedded conic. The scroll $S(1,3)$ and the cone $S(0,4)$ have no covering family of irreducible conics. On their Hirzebruch resolutions, an irreducible curve other than the negative section has class $aC_0+bf$ with respectively $b\ge2a$ or $b\ge4a$; its hyperplane degree is respectively $a+b$ or $b$, which excludes such a conic.

For a Veronese image, the pullback $A$ of the plane line would satisfy $\mathcal B_2=2A$. Then $A=\mathcal O_E(1)\otimes p_E^*A_0$ with $\deg A_0=1$. Semistability gives $h^0(E,A)=h^0(D,N^*\otimes A_0)=2$, contradicting the three independent pulled-back plane coordinates.

Thus the image is $S(2,2)$. Its irreducible conics form its conic ruling. The ruling fibres of $E$ map isomorphically to them, so $E$ is the pullback of this trivial ruled surface along a degree-two map from $D$. Hence $E\simeq D\times\mathbf P^1$, and $N\simeq\tau\otimes\mathbf C^2$. Its trivial determinant and acyclicity give $\tau^2\simeq\mathcal O_D$ and $\tau\ne\mathcal O_D$.

Conversely, for that bundle,

$$
\mathcal B_2=p_E^*L_D\otimes
\operatorname{pr}_{\mathbf P^1}^*\mathcal O(2).
$$

Its complete map is exactly

$$
\boxed{
E=D\times\mathbf P^1
\xrightarrow{\ p\times\nu_2\ }
\mathbf P^1\times\nu_2(\mathbf P^1)
=S(2,2)\subset\mathbf P^5,
}
\tag{16}
$$

of degree two. $\square$

The same ruling argument identifies the first exceptional quadric case. Its fibres map as lines. A quadric cone would contract a section of $E$ to the vertex, contrary to finiteness. A smooth quadric makes $E$ the pullback of one of its rulings, again forcing $N=\tau\oplus\tau$. The first map then uses the degree-two pencil $|L_D\otimes\tau|$, whereas (16) uses the original $|L_D|$. The two involutions on $D$ are distinct; their difference is the nonzero two-torsion translation.

Equation (16) applies to **every actual** $\theta_2$-subsystem in this branch: its map is a linear projection of the displayed map. No independent formal choice of second jets has replaced the source sections.

## When the double residue map produces a proper field

Assume the scalar two-torsion case and $t\ge4$. By (14), the total image $Y_2$ is a threefold, and the image $S_2$ of the exceptional divisor is a surface. The actual rational map on $E$ factors through (16), so

$$
[\mathbf C(E):\mathbf C(S_2)]\ge2.
\tag{17}
$$

Suppose $Y_2$ is normal at the generic point of $S_2$. This gives an actual target DVR. The extension valuation represented by $E$ has residue degree at least two, so the fundamental inequality for the finite extension $F/K_2$ gives

$$
[F:K_2]\ge
r_E[\mathbf C(E):\mathbf C(S_2)]\ge2.
\tag{18}
$$

Together with (8), this proves (5). This uses an actual target valuation, not an involution asserted from the exceptional cover.

If $Y_2$ is not generically normal there, the normalization can change the residue field of that divisor. In particular, if $K_2=F$, the normal target has a prime birational to $E$ even though its map to the raw $S_2$ has degree at least two. Thus birationality forces generic nonnormality along this explicit exceptional surface in the scalar case. The first birational conductor projection already illustrates why residue degree cannot be substituted for global field degree.

The new operation supplies the bounded-degree field (4), the exact complete-surface description (10)–(12), and the properness test (18). It does not universally produce the rank or generic normality required by that test. Nor does it control the full source extraction of the second map or make its target rationally connected. These are the remaining selection steps; the first-field birational sector and the unrestricted Hodge problem remain unresolved.
