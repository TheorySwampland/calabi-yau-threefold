# Smoothing a nodal blowup with a nonnormal conic divisor

Date: 2026-10-25. Status: new extension of the free-section argument to an actual nodal intermediate blowup, pending separate mathematical review. Standard vertical double curves with two pinch points do not obstruct the required differential vanishing on the conic model. When its cube is at most four, the original target has an actual full projective smoothing. The smooth crepant source need not itself be the reduced-centre blowup.

## Result

Let $Z$ be a projective Gorenstein canonical Calabi–Yau threefold whose reduced singular locus is a smooth rational curve $B$. Assume that $Z$ is locally a hypersurface along $B$, with generic transverse type $A_1$. Suppose the actual blowup of the reduced centre is

$$
g:W=\operatorname{Bl}_B Z\longrightarrow Z,
\tag{1}
$$

with the following properties.

* The threefold $W$ is normal, $g$ is crepant, and the only singularities of $W$ are finitely many ordinary double points on its exceptional divisor $F$.
* There is a projective small resolution $\pi:X\to W$ with $X$ a smooth strict projective Calabi–Yau threefold.
* The exceptional divisor $F$ is integral, and $p:F\to B$ is a flat plane-conic bundle. A resolution of its normalization is rational.
* Away from finitely many specified fibres, $F$ is normal with at worst Du Val singularities. At each specified fibre its analytic conic equation is

$$
x^2-t^2yz=0\quad\text{in }\mathbf P^2_{[x:y:z]}\times\Delta_t.
\tag{2}
$$

Thus each nonnormal fibre has a reduced double curve $D\simeq\mathbf P^1$ and exactly two pinch points. The hypothesis concerns the actual conic divisor in (1), not just the relative anticanonical image of a surface without a threefold model.

Put

$$
d=F^3=K_F^2.
\tag{3}
$$

Then the natural map to the free deformation quotient is surjective:

$$
\boxed{
T\operatorname{Def}(Z)\twoheadrightarrow
H^0\bigl(B,\mathcal O_B(4-d)\bigr).
}
\tag{4}
$$

If $d\le4$, the deformation base is smooth, and a general free section lifts and integrates to a full projective smoothing of $Z$.

When the configuration lies over the carried full-ring model with fibres of dimension at most one, the [one-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md) applies to the composite $X\to Z$. The constructed smoothing decreases the carried null-prime count. The established carried-polarization and actual-minimum transport conclusions apply under their usual nonfibred-source hypotheses.

The [cost calculation](nodal-conic-blowup-hodge-gain.md) gives a positive Hodge-sum change in the clean vertical-conductor scope: all nodes of $W$ are the three nodes forced on each of $m\ge1$ such fibres, and $W$ is smooth elsewhere. The smoothing statement (4) permits additional nodes on $F$; that additional scope is not assigned the same cost bound here.

## Differential torsion on the conic model

Let $\nu:N\to F$ be the normalization. Over a fibre (2), normalization replaces $x$ by $t u$ and gives the smooth conic

$$
u^2=yz.
\tag{5}
$$

Its special fibre $C\simeq\mathbf P^1$ maps with degree two onto $D=\{x=t=0\}$. The map has two simple branch points, and the conductor square gives

$$
\mathcal Q:=\nu_*\mathcal O_N/\mathcal O_F
\simeq\bigoplus_D\mathcal O_D(-1).
\tag{6}
$$

The sum is over the nonnormal fibres. The conic embedding $F\subset P$, where $P\to B$ is a smooth $\mathbf P^2$-bundle, has

$$
\mathcal O_P(F)|_D\simeq\mathcal O_D(2).
\tag{7}
$$

Let $\mathscr T$ be the torsion subsheaf of $\Omega_F^1$. The local hypersurface presentation and normalization give

$$
\mathscr T\simeq\mathcal Q\otimes\mathcal O_P(-F)|_F
\simeq\bigoplus_D\mathcal O_D(-3).
\tag{8}
$$

Here is the local calculation, including the pinch points. Write

$$
R=\mathbf C[[v,z,w]]/(w^2-vz^2),
\qquad S=\mathbf C[[u,z]],
\qquad v=u^2,\quad w=uz.
\tag{9}
$$

The kernel of the map from the ambient free differential module $R^{\oplus3}$ to $\Omega_S^1$ is $S\,d(w^2-vz^2)$. Its coefficients lie in $R$. To verify that it is the whole kernel, a relation $a\,dv+b\,dz+c\,dw$ has

$$
2ua+zc=0,\qquad b+uc=0.
\tag{10}
$$

Over $S$ this gives $(a,b,c)=(zh,2u^2h,-2uh)$. Requiring all three coefficients to lie in $R$ forces $h\in zS$, giving the stated saturated relation module. Modulo the original relation module $R\,d(w^2-vz^2)$, the kernel is $S/R$, with the equation-conormal twist in (8). The ordinary double-crossing chart gives the same identity. At the remaining normal Du Val points, $\Omega_F^1$ is torsion-free by its hypersurface presentation and the depth lemma. This proves (8) globally.

Since a resolution of $N$ is rational, it has no holomorphic one-forms. Pullback of $\Omega_F^1/\mathscr T$ to that resolution is generically injective and has no torsion kernel. Equations (8) and the negativity of $\mathcal O_D(-3)$ therefore give

$$
H^0(F,\Omega_F^1)=0.
\tag{11}
$$

Every plane-conic fibre, including a double line, has $H^0(\mathcal O)=\mathbf C$ and $H^1(\mathcal O)=0$. Thus

$$
p_*\mathcal O_F=\mathcal O_B,
\qquad R^1p_*\mathcal O_F=0.
\tag{12}
$$

The relative cotangent sequence is left exact because $F$ is integral, $p$ is dominant in characteristic zero, and $p^*\Omega_B^1$ is invertible. Its cohomology gives

$$
0\longrightarrow H^0(F,\Omega_{F/B}^1)
\longrightarrow H^1(F,p^*\Omega_B^1)
\longrightarrow H^1(F,\Omega_F^1).
\tag{13}
$$

The middle space is one-dimensional by (12). Its generator maps to the fibre Chern class, which remains nonzero on a smooth resolution of the normalization: it has positive intersection with an ample divisor. Hence

$$
\boxed{H^0(F,\Omega_{F/B}^1)=0.}
\tag{14}
$$

This is the relevant vanishing on the intermediate conic model. On the divisor in the smooth small resolution, the same double curve can instead have torsion $\mathcal O_D$: its ambient normal degree is $-1$, rather than the conic degree $2$ in (7). There is no contradiction, and no vanishing on that latter divisor is being assumed.

## Cotangent comparison across the nodes

Let $A_j\simeq\mathbf P^1$ be the disjoint exceptional curves of $\pi:X\to W$. At an ordinary double point, choose the usual small-resolution chart

$$
(a,b,u)\longmapsto(x,y,z,w)=(a,bu,au,b),
\qquad xy-zw=0.
\tag{15}
$$

The pulled-back hypersurface relation has coefficients $(bu,a,-b,-au)$, whose common zero set is the exceptional curve, of codimension two. It has no divisorial common factor. Thus $\pi^*\Omega_W^1$ is torsion-free, and its map to $\Omega_X^1$ is injective. The relative differential quotient is generated by $du$, annihilated by $(a,b)$; its transition is that of $\Omega_{\mathbf P^1}^1$. Globally,

$$
0\longrightarrow\pi^*\Omega_W^1
\longrightarrow\Omega_X^1
\longrightarrow\bigoplus_j\Omega_{A_j}^1
\longrightarrow0.
\tag{16}
$$

The same hypersurface presentation shows that $L\pi^*\Omega_W^1=\pi^*\Omega_W^1$. Rationality and the derived projection formula then give

$$
R\pi_*\pi^*\Omega_W^1=\Omega_W^1.
\tag{17}
$$

Since $H^0(A_j,\Omega_{A_j}^1)=0$, (16)–(17) identify

$$
H^1(W,\Omega_W^1)
\hookrightarrow H^1(X,\Omega_X^1)
\tag{18}
$$

with the kernel of the degree maps to $H^1(A_j,\Omega_{A_j}^1)\simeq\mathbf C$. On the smooth strict Calabi–Yau $X$, $H^1(\Omega_X^1)$ is spanned by divisor Chern classes. The kernel of these integral degree equations is spanned over $\mathbf C$ by rational divisor classes. Relative numerical descent makes those classes pullbacks from $W$ after taking multiples. Thus (18) gives precisely the divisor-class interpretation needed in the global lifting argument, despite the singular source $W$.

## The actual blowup cotangent sequence

Let $j:F\hookrightarrow W$, and put

$$
M=g^*\Omega_Z^1,
\quad B_F=j_*\Omega_{F/B}^1,
\quad A=\ker(\Omega_W^1\to B_F).
\tag{19}
$$

The actual reduced-centre blowup has exact sequences

$$
0\longrightarrow A\longrightarrow\Omega_W^1
\longrightarrow B_F\longrightarrow0,
\tag{20}
$$

$$
0\longrightarrow G\longrightarrow M\longrightarrow A\longrightarrow0,
\qquad
G=j_*\bigl(\omega_F\otimes p^*\mathscr L^{-1}\bigr).
\tag{21}
$$

Here $\mathscr L$ is the pure quotient of $\mathcal T_Z^1$ on $B$.

The local argument also establishes (21) at the nodes of $W$. In a hypersurface chart for $Z$, its relation pulls back to a vector $s h$, where $s$ is a local equation for $F$ and $h$ has no divisorial common factor. Normality of $W$ makes $\mathcal O_Wh$ saturated in the ambient free module. Thus the torsion in $M$ is exactly $\mathcal O_Wh/\mathcal O_Wsh$, an invertible sheaf on $F$. The sheaf $\Omega_W^1$ is torsion-free, since its only singular points are three-dimensional ordinary hypersurface points. Hence this torsion is exactly the kernel of $M\to\Omega_W^1$. The local blowup presentation gives the cokernel $\Omega_{F/B}^1$, as for a smooth blowup source.

For the transition bundle in $G$, let $R$ be the line of hypersurface equations restricted to $B$. Dividing the pulled relation by $s$ tensors its relation line with $\mathcal O_W(F)$. Its quotient on $F$ is therefore

$$
p^*R\otimes\mathcal O_F(F)
=p^*R\otimes\omega_F.
\tag{22}
$$

The free deformation line is $R^{-1}$, proving the expression in (21). This is the coordinate argument underlying [Gross's conic-blowup sequence (1.4.4)](https://arxiv.org/pdf/alg-geom/9512002#page=8); the preceding checks supply the extension across the nodal intermediate source.

Put $V=I_B/I_B^2$. The conic embedding gives $V=p_*\omega_F^{-1}$. Fibre cohomology and Gorenstein Riemann–Roch give $\deg V=d-2$, since $\chi(\mathcal O_F)=1$. Adjunction for the target hypersurface gives $R=K_B\otimes\det V$. Consequently

$$
\mathscr L=R^{-1}\simeq\mathcal O_B(4-d).
\tag{23}
$$

This computation uses the flat conic model and its Cartier adjunction, not normality of $F$.

## Global lifting

Dualize (21) globally on the projective Gorenstein Calabi–Yau $W$:

$$
\operatorname{Ext}^1_W(M,\mathcal O_W)
\longrightarrow\operatorname{Ext}^1_W(G,\mathcal O_W)
\xrightarrow{\delta}\operatorname{Ext}^2_W(A,\mathcal O_W).
\tag{24}
$$

The first group is $T\operatorname{Def}(Z)$. Indeed the hypersurface presentation of $\Omega_Z^1$ remains left exact on the integral birational model $W$, so $Lg^*\Omega_Z^1=M$. Rational singularities give $Rg_*\mathcal O_W=\mathcal O_Z$, and derived adjunction proves the comparison. Cartier-divisor duality identifies the second group with $H^0(B,\mathscr L)$.

Serre duality identifies $\delta$ with the dual of the boundary

$$
H^1(W,A)\longrightarrow H^2(W,G).
\tag{25}
$$

This boundary vanishes. By (14) and (20), $H^1(W,A)$ injects into $H^1(W,\Omega_W^1)$. By (18) its image is represented by divisor classes on $X$ with zero degree on the small-resolution curves. Its restriction to $F$ maps to zero in $H^1(F,\Omega_{F/B}^1)$. The relative cotangent sequence therefore makes its pullback to a resolution of the normalization of $F$ a multiple of the fibre class. It has zero degree on every curve of $F$ contracted by $g$. This also tests the double curves: their finite degree-two preimages have degree zero, so the original curve degrees are zero.

Thus the corresponding ambient divisor classes on $X$ have zero degree on every curve contracted by $g\pi$. Relative numerical descent makes them pullbacks of rational Cartier divisor classes on $Z$. Their $d\log$ classes lift through $H^1(W,M)$, so their images under (25) vanish. Rational kernel generation allows this argument for every complex class in $H^1(W,A)$.

It follows that

$$
\delta=0.
\tag{26}
$$

The Ext map in (24) is the genuine free-coefficient map. In the local presentation $s h$, the inclusion of the residual relation defining $G$ has identity map in relation degree. A perturbing equation is therefore sent to its restriction to $F$, and after pushforward to its restriction to $B$. This agrees with the canonical quotient by finite-support torsion in $\mathcal T_Z^1$, as in [the unit-section lemma](unit-free-section-smoothing.md#the-free-quotient-is-the-coefficient-on-the-curve). Equations (23)–(26) prove (4).

## Integration and prime removal

The reduced singular locus is $B$, and the generic transverse type is $A_1$. Thus the kernel of $\mathcal T_Z^1\to\mathscr L$ has finite support. For $d\le4$,

$$
H^1(Z,\mathcal T_Z^1)=H^1(B,\mathscr L)=0.
\tag{27}
$$

Canonical Calabi–Yau unobstructedness for the locally hypersurface target, [Gross, *Deforming Calabi–Yau Threefolds*, Theorem 2.2 and Remark 2.17](https://arxiv.org/pdf/alg-geom/9506022#page=15), makes the entire deformation base smooth.

Choose a section of $\mathscr L$ which is nonzero at every dissident point and has simple zeros on the remaining transverse-$A_1$ locus. It exists because $\deg\mathscr L=4-d\ge0$. Lift it by (4) and integrate. The [unit-section theorem](unit-free-section-smoothing.md) proves that every integration of this tangent smooths the dissident points and the rest of the singular curve. Properness gives a full smoothing. Extension of an ample Cartier line bundle, using $H^2(Z,\mathcal O_Z)=0$, makes it projective.

The composite $X\to Z$ has exactly one exceptional prime, namely the strict transform of $F$, with smooth rational centre $B$. Its additional small exceptional curves are already allowed in the one-divisor specialization theorem. Thus the constructed smoothing removes at least one carried null prime in that theorem's full-ring scope, without any normality assumption on the exceptional divisor of $X\to Z$.

The independent [simple-zero theorem](vertical-conductor-simple-zero-smoothing.md) also smooths the standard $D_4$ dissident germs when the first-order free coefficient has a simple zero there. It is not needed to force such a zero in the construction above, because (4) supplies the full free-section space.

The remaining production problem is explicit. An arbitrary nonnormal divisor reached by directed flops has not been shown to admit the actual nodal reduced-centre blowup (1), the standard vertical conic form (2), or degree at most four. Curves in its conductor can lead to more complicated partial models. The theorem supplies an actual transition once these geometric conditions hold; it does not replace them with a surface graph or a numerical surrogate.
