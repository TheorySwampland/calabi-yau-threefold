# Quadratic relation for a degree-six conic contraction

Date: 2026-10-25. Status: new normalized local-to-global calculation and all-component obstruction, pending separate mathematical review. The cotangent tangent-rank theorem and the single-node principal-part calculation are accepted inputs. The new point is that one global holomorphic volume form fixes the relative normalization at the two degenerate fibres. It makes the quadratic obstruction comparable with their actual ambient curve classes.

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume its entire exceptional locus is a smooth rational divisor $E$, its image is $C\simeq\mathbf P^1$, and $g$ is the blowup of the reduced curve $C$ in a target with canonical hypersurface singularities. Suppose

$$
E^3=6,\qquad \rho(X/Z)=2.
\tag{1}
$$

Then $p= g|_E:E\to C$ is a conic bundle with two simple degenerate fibres, over $p_1,p_2$. Write

$$
p^{-1}(p_i)=\ell_i^+\cup\ell_i^-,\qquad
f=[\ell_i^+]+[\ell_i^-],\qquad
v_i=[\ell_i^+]-[\ell_i^-]\in N_1(X)_{\mathbf Q}.
\tag{2}
$$

Call the configuration balanced when $v_1=\pm v_2$, equivalently when the two unordered pairs of ambient component classes coincide. The sign accounts for independently exchanging the labels in a fibre.

Choose one nonzero global holomorphic three-form $\Omega$ on $X$. There are compatible normalized local torsion coordinates $\tau_1,\tau_2$ for which the extra tangent directions of $Z$ satisfy exactly

$$
\boxed{\tau_1v_1+\tau_2v_2=0,}
\tag{3}
$$

and their quadratic obstruction in the one-dimensional space $H^1(C,\mathcal O_C(-2))$ is a nonzero common scalar times

$$
\boxed{q(\tau_1,\tau_2)=\tau_1^2-\tau_2^2.}
\tag{4}
$$

Consequently, the restriction of $q$ to the one-dimensional space (3) vanishes exactly in the balanced case. If the configuration is unbalanced, there is an isomorphism of analytic germs

$$
\boxed{
\operatorname{Def}(Z)\simeq
\operatorname{Def}(X)\times
\operatorname{Specan}\bigl(\mathbf C[u]/(u^2)\bigr).
}
\tag{5}
$$

Every reduced deformation then remains singular along a rational curve. In particular, every actual smoothing in the stated scope must be balanced.

Equation (4) alone is not used to assert integration in the balanced case. The separate [degree-six rank-two geometric construction](degree-six-rank-two-flop-geometry.md) uses the matching component classes to contract two disjoint ordinary curves and obtain an actual neutral smoothing branch. Its existence argument is geometric; the present note supplies the obstruction and the precise normalization needed to distinguish that branch from the unbalanced case.

## A single volume form fixes the torsion scale

At the intersection point of a simple line-pair fibre, the accepted local blowup model is

$$
F_i=x_i y_i-t_i z_i^2=0,\qquad
(x_i,y_i,z_i,t_i)=(z_i u_i,z_i v_i,z_i,u_i v_i),
\tag{6}
$$

with $E=(z_i=0)$. The symbol $v_i$ in the coordinate tuple of (6) is a local coordinate only; the numerical class in (2) will always be written in a curve-class expression below. The local analytic model is established in [rational-conic-one-fibre-local-model.md](rational-conic-one-fibre-local-model.md#exact-local-equation); its use at each simple degenerate fibre does not require there to be only one such fibre globally.

Choose the residue convention so that the standard volume form in (6) pulls back to

$$
\Omega_0=du_i\wedge dv_i\wedge dz_i.
$$

The actual global form is $h\Omega_0$ for a unit $h$ on the target germ: both forms are crepant canonical generators, and $g_*\mathcal O_X=\mathcal O_Z$ descends their ratio and its inverse. The following coordinate change normalizes it exactly. Suppress the index and put

$$
\psi(x,y,z,t)=\int_0^1 h(sx,sy,sz,t)\,ds,
\qquad
(x',y',z',t')=(\psi x,\psi y,\psi z,t).
\tag{7}
$$

This is an invertible analytic change near the point and satisfies $F'=\psi^2F$. On the blowup chart $u'=u$, $v'=v$, and

$$
z'=\int_0^z h(su,sv,s,uv)\,ds.
$$

Thus $du'\wedge dv'\wedge dz'=\Omega$. Use these coordinates at both points, and let the torsion deformation be

$$
F_i+\tau_i z_i=0.
\tag{8}
$$

These choices have no independent remaining scalar at the two points. For example, rescale the base coordinate by $t'=d t$. Taking $u'=a u$, $v'=b v$ with $ab=d$ forces $z'=z/d$ to preserve $\Omega$. Then $F'=F/d$ and $z'=z/d$, so the coefficient $\tau$ in (8) is unchanged. The same assertion for a general change of base coordinate follows from its first derivative at the node. Interchanging the two branches exchanges $u,v$ and requires $z'=-z$ to preserve $\Omega$; it reverses both $\tau_i$ and the numerical difference $[\ell_i^+]-[\ell_i^-]$. Rescaling the single global form $\Omega$ rescales both torsion coordinates by the same scalar.

The calculation below also provides an intrinsic check of these transformation rules through adjunction and the determinant of the quadratic form. In particular, the relative coefficient in (4) is not chosen independently of the coefficients in (3).

## The linear lifting map

Write $B=\Omega^1_{E/C}$, $L_E=\omega_{E/C}$, and let $Q$ be the two fibre nodes. The accepted conic cotangent calculation gives

$$
B=I_Q L_E,\qquad
0\longrightarrow B\longrightarrow L_E\longrightarrow L_E|_Q\longrightarrow0.
\tag{9}
$$

In the normalized source coordinates of (6), the relative dualizing generator is

$$
\lambda_i=\frac{du_i}{u_i}=-\frac{dv_i}{v_i}.
$$

Its class generates $(L_E/B)_{p_i}$. Label $\ell_i^+=(u_i=0)$ and $\ell_i^-=(v_i=0)$. The boundary of $\lambda_i$ in $H^1(E,B)$ is the image of $c_1(\mathcal O_E(\ell_i^+))$, modulo the fibre class: the usual logarithmic representative is $d\log u_i$. All signs here can be reversed together by reversing the Čech boundary convention.

The same identification follows by contracting one component in each degenerate fibre on the surface. This gives a ruled surface, with exceptional classes $e_i=[\ell_i^+]$ on $E$. Any divisor class $D|_E$ with $D\cdot f=0$ has the form

$$
D|_E\equiv a f+b_1e_1+b_2e_2.
$$

Since $e_i^2=-1$ and $e_i\cdot f=0$,

$$
b_i=-\frac12 D\cdot\bigl([\ell_i^+]-[\ell_i^-]\bigr).
\tag{10}
$$

Thus (10) is the coefficient of $\lambda_i$ in the boundary description of the restriction of $D$.

For precision, the cotangent resolutions identify the dual local torsion coordinates with exactly this normalization. Put $R=\mathbf C\{u,v,z\}$. With relative differentials $du,dv$ mapping to $u\lambda,-v\lambda$, the $R$-module $B$ has resolution

$$
0\longrightarrow R
\xrightarrow{(z,-v,-u)^{\mathsf t}}R^3
\xrightarrow{\left(\begin{smallmatrix}v&z&0\\u&0&z\end{smallmatrix}\right)}R^2
\longrightarrow B\longrightarrow0.
\tag{11}
$$

Let $A=\ker(\Omega_X^1\to B)$. Its generators $(dt,z\,du,z\,dv,dz)$ have the one relation

$$
r_A=(z,-v,-u,0).
$$

The pulled-back cotangent module $g^*\Omega_Z^1$ has generators $(dx,dy,dz,dt)$ and relation

$$
r_Z=z(v,u,-2uv,-z).
$$

Its map to $A$ sends $dx\mapsto z\,du+u\,dz$, $dy\mapsto z\,dv+v\,dz$, and fixes $dz,dt$. On the relation modules this is multiplication by $-z$, because the image of $r_Z$ is $-z r_A$. Consequently

$$
\mathcal Ext_X^1(A,\mathcal O_X)\longrightarrow
\mathcal Ext_X^1(g^*\Omega_Z^1,\mathcal O_X)
\quad\text{sends the node generator to }-z.
\tag{12}
$$

The Koszul trace for (11), using $\Omega=du\wedge dv\wedge dz$, pairs that node generator with the class $\lambda$ by $-1$ under this ordering. Equivalently, the torsion class $z$ in (12) is dual to $\lambda$ with value $+1$. One can change the common sign by changing the trace convention, but there is no node-dependent unit: (11)–(12) and the normalized volume form are the same at both points.

In the local-to-global sequence from [nonprimitive-conic-tangent-rank.md](nonprimitive-conic-tangent-rank.md#exact-tangent-excess), the obstruction to lifting a torsion vector is a class in $H^2(X,T_X)$ modulo the general-fibre class. Pairing with ambient divisors $D$ satisfying $D\cdot f=0$, equations (10)–(12) give the functional

$$
D\longmapsto-\frac12\sum_{i=1}^2
\tau_i D\cdot\bigl([\ell_i^+]-[\ell_i^-]\bigr).
\tag{13}
$$

Since $X$ is strict, $H^1(X,\Omega_X^1)=N^1(X)\otimes\mathbf C$, so these divisor pairings determine that class. Vanishing means $\sum_i\tau_i v_i\in\mathbf C f$. But

$$
E\cdot v_i=0,\qquad E\cdot f=-2,
$$

so this is equivalent to $\sum_i\tau_i v_i=0$ in $N_1(X)\otimes\mathbf C$. This proves (3), including its common normalization.

## The free deformation line and its determinant normalization

Put $D_C=p_1+p_2$, and let $L$ be the torsion-free quotient of $\mathcal T_Z^1$ along $C$. Let $V=I_C/I_C^2$, and let $R_C\subset\operatorname{Sym}^2V$ be the line of initial quadratic equations. The hypersurface presentation and adjunction with the chosen volume form give

$$
L=R_C^{-1},\qquad R_C\simeq K_C\otimes\det V.
\tag{14}
$$

The determinant of the conormal quadratic form is a section of

$$
M=(\det V)^2\otimes R_C^{-3}
$$

with divisor exactly $D_C$. Its distinguished section identifies $M$ with $\mathcal O_C(D_C)$, and (14) therefore gives

$$
\boxed{L\simeq K_C^2(D_C)\simeq\mathcal O_{\mathbf P^1}(-2).}
\tag{15}
$$

This isomorphism keeps the relative scale at both points. In (6), the quadratic matrix of $xy-tz^2$ has determinant $t/4$. If $e_i$ is the local free $T^1$ frame dual to the equation $F_i$, the isomorphism (15) sends it, with the common residue convention, to

$$
e_i\longmapsto 4\frac{(dt_i)^2}{t_i}.
\tag{16}
$$

Indeed, the normalized adjunction identifies the equation frame with $(x_i\wedge y_i\wedge z_i)\otimes dt_i$, while the determinant section is $(t_i/4)$ times the corresponding frame of $M$. Sending that section to the canonical section with divisor $D_C$ sends its frame to $4/t_i$. This proves (16). An alternative common residue sign only changes both sides of the final obstruction formula by one common nonzero scalar.

## The quadratic obstruction

The accepted local square calculation completes the square in (8):

$$
xy-tz^2+\tau z
=xy-t\left(z-\frac{\tau}{2t}\right)^2
+\frac{\tau^2}{4t}.
\tag{17}
$$

Thus the second-order obstruction in the free quotient is the sum of the two principal-part boundary classes

$$
Q(\tau_1,\tau_2)
=\sum_{i=1}^2
\partial_i\left(\frac{\tau_i^2 e_i}{4t_i}\right)
\in H^1(C,L).
\tag{18}
$$

This applies the principal-part argument in [rational-conic-quadratic-obstruction.md](rational-conic-quadratic-obstruction.md) at two disjoint points. The same argument shows that changing a locally trivial first-order lift does not change (18): its derivations preserve the reduced singular ideal, so their mixed terms with $\tau_i z_i$ have zero image in the free quotient. Changes of second-order local lifts alter (18) by a Čech coboundary. The two point-supported torsion terms have no cross term in this free-quotient obstruction.

Under (16), the principal part at $p_i$ becomes

$$
\tau_i^2\frac{(dt_i)^2}{t_i^2}.
$$

Serre duality pairs $H^1(C,L)$ with

$$
H^0(C,K_C\otimes L^{-1})
=H^0(C,T_C(-D_C)).
$$

Take a global coordinate $t$ with $p_1=0$, $p_2=\infty$. The vector field $\xi=t\,\partial_t$ generates this one-dimensional space. Its linearizations at the two zeros are $+1$ and $-1$: with $t_1=t$ and $t_2=t^{-1}$,

$$
\xi=t_1\partial_{t_1}=-t_2\partial_{t_2}.
$$

The Serre-duality pairing of (18) with $\xi$ is therefore a common nonzero scalar times the sum of residues

$$
\operatorname{Res}_{p_1}\left(\tau_1^2\frac{dt_1}{t_1}\right)
-
\operatorname{Res}_{p_2}\left(\tau_2^2\frac{dt_2}{t_2}\right)
=\tau_1^2-\tau_2^2.
\tag{19}
$$

This proves (4). The opposite signs come from a global vector field on the base, while the equal magnitudes come from the common volume normalization and the determinant calculation. Arbitrary independent rescalings of the local torsion bases would obscure precisely this comparison.

## The curve-class criterion

All contracted curve classes are generated by $f$ and the two differences $v_i$. Since the relative rank is two and $E\cdot f\ne0$ while $E\cdot v_i=0$, the nonzero $v_i$ span one rational line. At least one is nonzero. Relabel and reorder so that

$$
v_2=t v_1,\qquad 0\le t\le1.
\tag{20}
$$

This $t$ is a rational ratio of curve classes, not a coordinate on $C$. The line (3) is $\tau_1+t\tau_2=0$, and (4) restricts to

$$
q|_{\mathrm{liftable}}=(t^2-1)\tau_2^2.
\tag{21}
$$

It is zero exactly when $t=1$. Before relabelling, that condition is $v_1=\pm v_2$. Since $[\ell_i^\pm]=(f\pm v_i)/2$, it is exactly equality of the unordered pairs of component classes. The possibility that one $v_i$ is zero corresponds to $t=0$ and has a nonzero square.

## From the square to every deformation component

Here is the all-component step for the unbalanced case. Let $B=\operatorname{Def}(X)$ and $h=h^{2,1}(X)$. The accepted tangent-rank theorem gives an injective blowdown differential and excess one:

$$
\dim T\operatorname{Def}(Z)=h+1.
\tag{22}
$$

These assertions hold along a full small neighborhood of the blowdown image. Adjunction and rationality give $H^0(E,N_{E/X})=H^1(E,N_{E/X})=0$, so $E$ extends uniquely over $B$. The smooth conic bundle, its two simple degenerate fibres, and their four ordinary curve components persist. The components have normal bundle $\mathcal O(-1)^{\oplus2}$, so their Hilbert points also extend uniquely. Their marked curve classes and the ratio in (20) are constant.

The extended contraction remains the indicated conic blowup after shrinking. Relative ampleness of $-E$ keeps every contracted curve inside the continued divisor; the smooth base and the two simple degeneracies are open conditions. Consequently the relative rank stays two, and the tangent excess remains one at every nearby target in the blowdown image. In particular, unbalancedness and the nonzero square in (21) persist.

Bogomolov–Tian–Todorov makes $B$ smooth. The injective blowdown differential embeds it as a smooth germ $S$ in a minimal ambient germ $W\simeq\mathbf C^{h+1}$ for $\operatorname{Def}(Z)$. Openness of versality supplies the same tangent dimension $h+1$ at every point of $S$, exactly as in the all-component argument in [degree-seven-type-iii-obstruction.md](degree-seven-type-iii-obstruction.md#all-component-argument). That analytic argument is used here with the new degree-six square; no degree-seven nonsmoothability claim is being reproved.

Choose coordinates on $W$ such that $S=(u=0)$, and let $I$ define $\operatorname{Def}(Z)$ in $W$. Every equation lies in $(u)$ because $S$ belongs to the deformation base. Its first derivatives vanish throughout $S$ because the tangent dimension is the full ambient dimension. Hence

$$
I\subseteq(u^2).
\tag{23}
$$

The nonzero obstruction (21) says that some equation has nonzero $u^2$ coefficient at the origin. By (23), that equation is $u^2$ times a holomorphic unit. It follows that $I=(u^2)$, proving (5). Every reduced arc then lies in $S$ and is a blowdown of a smooth source deformation retaining its exceptional conic divisor. Its target remains singular. This excludes smoothings tangent to $S$ to arbitrary order as well as those transverse at first order.

## Scope

The theorem concerns a single smooth rational conic exceptional divisor with two simple degenerate fibres and relative rank two. It does not use the tangent-rank formula for singular $E$, does not include additional exceptional curves outside $E$, and does not claim that a vanishing quadratic obstruction alone integrates. In the balanced case, the companion geometric argument supplies the actual transition. In the unbalanced case, (5) is the stronger obstruction: the entire reduced deformation germ is the blowdown locus.

The follow-up [all-component neutrality theorem](degree-six-conic-all-component-neutrality.md) combines that actual balanced smoothing with the exact tangent dimension. It proves that the balanced deformation base is smooth of dimension $h^{2,1}(X)+1$ and every smoothing has Hodge change $(-1,+1)$. Together with (5), this gives the exact smoothability criterion for the stated smooth rank-two conic geometry.
