# Semismooth wall repair and conductor degree

Date: 2026-11-01. Continuation from the ninth-batch conductor calculation. A smooth rational negative curve through one semismooth pinch point admits two ordinary curve blowups that preserve the integral adjoint, cube, canonical intersection, and degree-one section space. An ordinary double crossing requires one blowup. Both blocks preserve semismoothness and consume one unit of conductor degree. In the retained source numerical sector, a direct Hodge-index bound prevents that conductor degree from becoming negative and bounds the number of blocks. New deductions await separate mathematical review.

## The scoped input

Let $T$ be a smooth projective threefold and $S\in|Q|$ an integral Cartier surface. Put

$$
L=K_T+Q.
$$

Assume a smooth rational curve $R\subset S$ satisfies

$$
LR=0,\qquad QR=-1.
\tag{1}
$$

Suppose $S$ is smooth along $R\setminus\{p\}$ and that the actual local pair at $p$ has coordinates

$$
S=(x^2=y^2z),\qquad R=(x=z=0).
\tag{2}
$$

Thus the surface is semismooth near $R$, and $R$ crosses its conductor at the pinch point. No assertion that every actual nonnormal wall has this form is needed for the calculation.

The normalization near this configuration is

$$
x=yt,\qquad z=t^2.
$$

Write $Y$ for the normalization, $C$ for its reduced conductor, and $D$ for the strict transform of $R$. Locally $C=(y=0)$ and $D=(t=0)$, so $CD=1$. The map $D\to R$ is an isomorphism. With $H=\nu^*(L|_S)$ and $B=\nu^*(K_T|_S)$, adjunction is

$$
K_Y+C=H,\qquad \nu^*Q=H-B.
$$

Since $HD=0$, adjunction on the smooth rational curve gives

$$
\boxed{D^2=-1,\qquad BD=1.}
\tag{3}
$$

These are local-to-the-curve statements; $Y$ need only be smooth in a neighborhood of $D$ for this argument. Other singularities of the global member are not resolved here.

## The first blowup moves the pinch

Blow up the actual smooth ambient curve $R$:

$$
\rho_1:T_1=\operatorname{Bl}_R T\to T,\qquad
F_1=\operatorname{Exc}(\rho_1),\qquad
Q_1=\rho_1^*Q-F_1.
$$

Since $S$ is generically smooth along $R$, $Q_1$ is the strict surface $S_1$. Its two charts are

$$
\begin{array}{ll}
x=za:&S_1=(y^2=za^2),\\
z=xb:&S_1=(x=y^2b).
\end{array}
\tag{4}
$$

The first chart still has a pinch point, at $a=y=z=0$, with conductor $(a=y=0)$. The second chart is smooth. The strict transform $R_1$ lies there, with equations $b=x=0$, and is disjoint from the conductor. The exceptional fibre over $p$, denoted $J\simeq\mathbf P^1$, connects this smooth point of $R_1$ to the new pinch point.

The normalization makes the transformation precise. On $Y$,

$$
I_R\mathcal O_Y=(yt,t^2)=(t)(y,t)=\mathcal O_Y(-D)I_p.
\tag{5}
$$

Consequently the normalization of $S_1$ is

$$
\beta:Y_1=\operatorname{Bl}_pY\to Y.
$$

Let $e$ be its exceptional curve and $D_1$ the strict transform of $D$. The map $e\to J$ has degree one. The normalized conductor is

$$
C_1=\beta^*C-e,
$$

and

$$
D_1^2=-2,\quad e^2=-1,\quad D_1e=1,
\quad D_1C_1=0,\quad eC_1=1.
\tag{6}
$$

Thus the new exceptional curve meets the conductor at the transported pinch; it is not disjoint from the conductor.

Pulling back the actual strict divisor gives

$$
\nu_1^*Q_1=\beta^*\nu^*Q-D_1-2e.
\tag{7}
$$

Using (3) and (6),

$$
\boxed{Q_1R_1=-1,\qquad Q_1J=1.}
\tag{8}
$$

The first blowup has moved the singularity off the negative curve, but the strict negative curve still requires repair.

## The second blowup completes the local repair

Blow up $R_1$, which now lies entirely in the smooth locus of $S_1$:

$$
\rho_2:T_2=\operatorname{Bl}_{R_1}T_1\to T_1,\qquad
Q_2=\rho_2^*Q_1-F_2.
$$

The center is Cartier on $S_1$, so its strict surface $S_2$ is isomorphic to $S_1$ near the whole configuration. Its normalization is still $Y_1$. Subtracting $D_1$ once more in (7) yields

$$
\begin{aligned}
\nu_2^*Q_2
&=\beta^*\nu^*Q-2D_1-2e\\
&=\boxed{\beta^*(\nu^*Q-2D)}.
\end{aligned}
\tag{9}
$$

In particular,

$$
\boxed{Q_2R_2=1,\qquad Q_2J_2=0.}
\tag{10}
$$

Here $R_2$ is the strict transform of the original curve and $J_2$ is the transformed exceptional fibre. The pinch remains at $J_2\cap\operatorname{Cond}(S_2)$, away from $R_2$.

Every curve in the strict surface lying over $R$ is one of these two curves. Curves outside that effective Cartier surface have nonnegative intersection with it. Thus no negative curve remains over the repaired wall. This is a local nef repair; (9) can change the degree on other surface curves that meet $D$.

## Exact preservation of the numerical and section data

Both centers have divisor degree $-1$ and adjoint degree zero. Therefore

$$
K_{T_i}R_i=1,\qquad \deg N_{R_i/T_i}=-3
$$

before their respective blowups. Ordinary curve-blowup formulas give, at each step,

$$
\begin{aligned}
Q_{i+1}^3-Q_i^3&=-3(-1)+(-3)=0,\\
K_{T_{i+1}}Q_{i+1}^2-K_{T_i}Q_i^2
&=-1+2(-1)-(-3)=0.
\end{aligned}
$$

Also the generic surface multiplicity is one at both centers, so

$$
\boxed{
K_{T_2}+Q_2=(\rho_1\rho_2)^*L,\qquad
Q_2^3=Q^3,\qquad K_{T_2}Q_2^2=K_TQ^2.
}
\tag{11}
$$

Every section of $Q_i$ vanishes on its negative rational center because the restricted line bundle is $\mathcal O_{\mathbf P^1}(-1)$. Hence both blowups transport the entire degree-one section space. Equation (11) transports the complete adjoint ring.

On the normalization, the ambient canonical restriction after the completed block is

$$
\boxed{B_2=\beta^*(B+2D),\qquad H_2=\beta^*H.}
\tag{12}
$$

Because $D^2=-1$, $BD=1$, and $HD=0$, this is the integral reflection

$$
B\longmapsto B+2D,
$$

which preserves $B^2$ and $HB$. The new exceptional class $e$ is orthogonal to both $B_2$ and $H_2$. Unlike the Du Val repair, the normalization has changed by a point blowup; unlike an uncontrolled extraction, the completed numerical class descends to the original normalization.

## The ordinary double crossing takes one blowup

The other semismooth possibility has local equation and wall

$$
S=(xy=0),\qquad R=(x=z=0).
\tag{13}
$$

Although the global surface may be integral, its analytic germ has two branches. The normalization has two conductor points $p_1,p_2$ over the crossing, with $D$ passing through $p_1$. The numerical input is again $D^2=-1$, $BD=1$, and $HD=0$.

Blowing up the actual smooth ambient curve $R$ gives

$$
x=zu:\quad S_1=(uy=0),\qquad
z=xt:\quad S_1=(y=0).
\tag{14}
$$

Thus the new surface is again semismooth. On the normalization the branch containing $D$ is unchanged; the other branch is blown up at $p_2$. Globally,

$$
I_R\mathcal O_Y=\mathcal O_Y(-D)I_{p_2},\qquad
\beta:Y_1=\operatorname{Bl}_{p_2}Y\to Y.
$$

The exceptional curve $e$ is disjoint from the strict transform of $D$, and the exact class changes are

$$
\boxed{
\nu_1^*Q_1=\beta^*(\nu^*Q-D)-e,\qquad
B_1=\beta^*(B+D)+e.
}
\tag{15}
$$

They give

$$
Q_1R_1=0,\qquad Q_1J=1,\qquad
B_1^2=B^2+2BD+D^2+e^2=B^2.
$$

The ambient center still has $QR=-1$, $K_TR=1$, and normal degree $-3$. Hence this single blowup has the same zero changes to cube and canonical intersection as in (11), and preserves the adjoint and degree-one sections. No negative curve remains over this repaired wall. The normalized conductor is $C_1=\beta^*C-e$.

The node block differs from the completed pinch block: the new ambient canonical class in (15) need not descend to the old normalization. Both blocks nevertheless have the same total-conductor transformation used below.

In either case, transversality of $D$ to the normalized conductor follows from $CD=1$. At a double crossing this gives (13) after choosing coordinates on the two branches. At a pinch, write $D$ in normalized coordinates as $t=g(y)$ with $g(0)=0$. The regular changes $x'=x-yg(y)$ and $z'=z-2(g(y)/y)x+g(y)^2$ preserve the equation $x'^2=y^2z'$ and put $D$ in the form (2). Thus the displayed blocks cover the semismooth conductor crossing with total normalized intersection one.

## Either crossing consumes one unit of conductor degree

Let $\Gamma$ be the downstairs conductor component through $p$, and suppose $R$ meets the conductor only there. Its strict transform remains isomorphic to $\Gamma$. In the first blowup, $F_1\Gamma_1=1$: on the conductor axis in (2), the center ideal restricts to the simple ideal $(z)$. The second center is disjoint from the conductor. Therefore

$$
\boxed{
Q_2\Gamma_2=Q\Gamma-1,\qquad
L_2\Gamma_2=L\Gamma.
}
\tag{16}
$$

On the normalized conductor, the corresponding total divisor degree falls by two, consistent with its double cover of $\Gamma$. Other conductor components have unchanged degree. Exactly the same conclusion holds for the ordinary-crossing block: the original conductor axis has simple intersection with the ambient blowup center.

Thus the first block preserves nonnegative conductor degree whenever $Q\Gamma\ge1$. A bound for a whole sequence needs an argument that the degree cannot be exhausted.

The abstract negative-curve reduction of [nonnormal-negative-curve.md](nonnormal-negative-curve.md) applies to tested curves outside the effective canonical/conductor cycle. A conductor component lies inside that cycle. Its positive adjoint degree does not, by that argument alone, prohibit its $Q$-degree from becoming negative. The following separate calculation supplies that prohibition in the stated numerical sector.

## The source Hodge budget prevents exhaustion

Assume now that the initial member is semismooth with smooth disjoint downstairs conductor curves. On its smooth normalization retain

$$
H^2=s>40,\qquad B^2=-1,\qquad HB=3,
\qquad H\text{ nef-big}.
\tag{17}
$$

Fix an initial conductor component $\Gamma$ with

$$
d=Q\Gamma>0,\qquad K_T\Gamma=0,
\qquad g=g(\Gamma).
$$

Let $F$ be its entire normalized inverse image, including both components when the double cover is disconnected. Then

$$
HF=2d,\qquad BF=0,\qquad
F^2=-d+4g-4\ge-d-4.
\tag{18}
$$

For the self-intersection identity, blow up the initial smooth double curve. The strict surface is its normalization near that curve, with class $\rho^*S-2G$, and $F=G|_{S^\nu}$. Therefore

$$
F^2=G^2(\rho^*S-2G)
=-d+2\deg N_{\Gamma/T}
=-d+4g-4.
$$

This uses $K_T\Gamma=0$. In the original elliptic setup it holds when the conductor avoids the original exceptional divisor.

After $n$ completed crossing blocks on this conductor, and any intervening smooth $(-2)$ repairs disjoint from the conductor, the total inverse image satisfies

$$
H_nF_n=2d,\qquad B_nF_n=2n,\qquad
F_n^2=F^2-n\ge-d-4-n.
\tag{19}
$$

For a pinch block these follow from $F_{n+1}=\beta^*F_n-e$ and $B_{n+1}=\beta^*(B_n+2D)$. For a node block they follow from the same conductor formula and (15): the contribution from $D$ is one and from $e$ is one. Thus each block increases $BF$ by two. Both blocks preserve (17). Smooth $(-2)$ repairs have $DF=0$ and change none of the data in (19).

Projecting $B_n$ and $F_n$ to the negative definite space $H_n^\perp$, Hodge index gives

$$
\left(2n-\frac{6d}{s}\right)^2
\le\left(1+\frac9s\right)
\left(d+4+n+\frac{4d^2}{s}\right).
$$

Equivalently,

$$
\boxed{
s(4n^2-n-d-4)
\le4d^2+24nd+9d+9n+36.
}
\tag{20}
$$

The first possible negative conductor degree would occur at $n=d+1$. Substitution into (20) would force

$$
s\le\frac{28d^2+42d+45}{4d^2+6d-1}
=7+\frac{52}{4d^2+6d-1}
\le\frac{115}{9}<40,
$$

contradicting (17). Hence

$$
\boxed{Q_n\Gamma_n\ge0,\qquad n\le d.}
\tag{21}
$$

This proof uses the total conductor cycle throughout; connectedness of its double cover is unnecessary. It does not apply to an arbitrary nonnormal conductor or to an initial component with uncontrolled $K_T\Gamma$.

## The remaining global gate

The construction proves integral, zero-cost repair blocks for both semismooth conductor crossings. Equations (17)–(21) bound all such normalization-changing blocks in the stated source sector. After the last block the normalization is fixed, and only smooth $(-2)$ wall repairs remain; the usual negative-definite reflection argument can then be applied on that fixed surface. During the sequence, newly exceptional curves must still be tested by the actual wall classification rather than discarded: they meet the conductor and can participate in later blocks.

No blowup of the whole double curve is used in the repair blocks, and no additional ruled boundary is introduced. The strict surface remains semismooth and integral throughout: (4) and (14) verify stability at the crossings, while a blowup of a smooth Cartier wall leaves the surface unchanged. Existence of a semismooth member with smooth disjoint conductor and the initial numerical properties in (17)–(18) remains a genuine hypothesis. The argument does not establish those properties for every actual second-subtraction member.
