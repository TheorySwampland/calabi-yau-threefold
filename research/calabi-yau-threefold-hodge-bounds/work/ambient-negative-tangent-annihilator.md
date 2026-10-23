# Ambient negative tangent annihilator

Date: 2026-10-23. Status: new deduction using the complete Harder–Narasimhan filtration, pending separate mathematical review. Every actual negative tangent class in the stated low-Chern range has an effective ambient annihilator of degree below the polarization volume. Combined with the ambient curve exclusion, this gives vanishing for every very ample polarization at twist at least three, and at twist two for the actual very ample minimum selector. This avoids the sectionless-line and determinant-lifting alternatives that arise when one starts with an arbitrary surface extension.

## Result

Let $X$ be a smooth complex projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be an ample integral divisor. Put

$$
V=H^3,\qquad c=c_2(X)H.
$$

Let $m\ge2$ be an integer, and suppose

$$
0\ne\xi\in H^1(X,T_X(-mH)),
\qquad 0\le c<\frac{m^2}{4}V.
\tag{1}
$$

Then there are a nonzero effective Cartier divisor $D$ and a section $d$ defining it such that

$$
\boxed{
d\xi=0\ \text{in }H^1(X,T_X(D-mH)),
\qquad
0<t:=\frac{H^2D}{V}
\le\frac{m-\sqrt{m^2-4c/V}}2<\frac m2.
}
\tag{2}
$$

There is also an actual morphism

$$
\boxed{\Omega_X^1\longrightarrow\mathcal O_D(D-mH)}
\tag{3}
$$

which is surjective at the generic point of every component of the divisor scheme $D$, including its multiplicity. No Picard-rank, very-ampleness, minimum-volume or strictness hypothesis is needed for (1)–(3).

In particular,

$$
\boxed{
c<(m-1)V
\quad\Longrightarrow\quad
0<H^2D<V,\qquad (m-1)H^2D<c.
}
\tag{4}
$$

Here $(m-1)\le m^2/4$, so this special range is covered by (1). The conclusion concerns classes that exist on the threefold itself. It does not assert that every nonzero class on a canonical surface section comes from one.

## Extension and every proper prefix

The class $\xi$ defines a nonsplit vector-bundle extension

$$
0\longrightarrow L:=\mathcal O_X(-mH)
\longrightarrow\mathcal E
\longrightarrow\Omega_X^1
\longrightarrow0.
\tag{5}
$$

Its rank is four, $c_1(\mathcal E)=-mH$, and $c_2(\mathcal E)=c_2(X)$. Thus

$$
\Delta(\mathcal E)H=8c-3m^2V<0.
\tag{6}
$$

It is unstable. We use the discriminant convention $\Delta(G)=2r\,c_2(G)-(r-1)c_1(G)^2$. The characteristic-zero Bogomolov–Gieseker inequality for semistable torsion-free sheaves is stated in [Langer, *Bogomolov's inequality for Higgs sheaves in positive characteristic*, introduction, and Theorem 7 with zero Higgs field](https://link.springer.com/article/10.1007/s00222-014-0534-z). The cotangent bundle $\Omega_X^1$ is polystable of slope zero with respect to $H$: a Ricci-flat Kähler metric in the polarization class gives its Hermitian–Einstein connection, as in the holonomy input used in [minimum-selector-finite-surface-projection.md](minimum-selector-finite-surface-projection.md#differential-inequality).

Take the complete Harder–Narasimhan filtration

$$
0=\mathcal E_0\subset\mathcal E_1\subset\cdots
\subset\mathcal E_\ell=\mathcal E,
\qquad G_i=\mathcal E_i/\mathcal E_{i-1}.
\tag{7}
$$

Every proper prefix $\mathcal E_i$, $i<\ell$, maps generically injectively to $\Omega_X^1$. Indeed, if the kernel had rank one, it would be a subsheaf of $L$ and have $H^2$-degree at most $-mV$. Its image is a subsheaf of the slope-zero semistable $\Omega_X^1$ and has degree at most zero. If the prefix has rank $k<4$, this would give

$$
\mu_H(\mathcal E_i)\le-\frac{mV}{k}
<-\frac{mV}{4}=\mu_H(\mathcal E).
\tag{8}
$$

Every proper HN prefix has slope strictly greater than the whole sheaf, contradicting (8). The kernel is torsion free of generic rank zero otherwise, so the map is in fact injective as a sheaf map.

In particular the first HN factor maps into $\Omega_X^1$ and has nonpositive slope. As HN slopes strictly decrease, every factor has nonpositive slope.

## A scalar discriminant budget

Write

$$
r_i=\operatorname{rk}G_i,\qquad
x_i=-\frac{\mu_H(G_i)}V\ge0.
$$

The $x_i$ strictly increase, and

$$
\sum_i r_i=4,\qquad \sum_i r_ix_i=m.
\tag{9}
$$

For $B_i=c_1(G_i)$, define

$$
\delta_i=\frac{(H^2B_i)^2}{V}-HB_i^2\ge0.
$$

The nonnegativity is the Hodge-index inequality for the ample class $H$. Additivity of the Chern character along (7) gives the exact identity

$$
\boxed{
\frac cV
=\frac12\left(m^2-\sum_i r_ix_i^2\right)
+\frac1{2V}\sum_i\frac{\delta_i+\Delta(G_i)H}{r_i}.
}
\tag{10}
$$

Every term in the last sum is nonnegative, since each $G_i$ is slope semistable. This retains the possible nonproportional divisor classes rather than replacing them by scalar multiples of $H$.

If the last factor had rank at least two, (9) would give $x_\ell\le m/2$. Hence

$$
\sum_i r_ix_i^2
\le x_\ell\sum_i r_ix_i
\le\frac{m^2}{2},
$$

and (10) would imply $c/V\ge m^2/4$, contradicting (1). Therefore

$$
\boxed{\operatorname{rk}G_\ell=1,\qquad
\operatorname{rk}\mathcal E_{\ell-1}=3.}
\tag{11}
$$

The conclusion uses the last factor of the complete filtration. No claim that its rank-three prefix is semistable is needed.

## The effective determinant

Put $\mathcal F=\mathcal E_{\ell-1}$. It is saturated in the vector bundle $\mathcal E$, hence reflexive, and its injection into $\Omega_X^1$ has full generic rank. Its determinant gives

$$
\det\mathcal F=\mathcal O_X(-D),
\qquad D\ge0.
\tag{12}
$$

If $D=0$, the injection is an isomorphism outside codimension two. Both sheaves are reflexive, so it is an isomorphism everywhere. Its inverse followed by $\mathcal F\hookrightarrow\mathcal E$ would split (5), contrary to $\xi\ne0$. Thus $D>0$.

Set $t=H^2D/V>0$. The degree of the rank-one last quotient gives

$$
\sum_{i<\ell}r_ix_i=t,\qquad x_\ell=m-t.
\tag{13}
$$

If $t\ge m/2$, then $x_\ell\le m/2$, and the same estimate as above again contradicts (1). Consequently $0<t<m/2$. Viewing each $x_i$ as repeated $r_i$ times and using nonnegativity gives

$$
\sum_{i<\ell}r_ix_i^2
\le\left(\sum_{i<\ell}r_ix_i\right)^2=t^2.
$$

Equation (10) therefore yields

$$
\boxed{\frac cV\ge mt-t^2.}
\tag{14}
$$

The function on the right is strictly increasing for $0<t<m/2$. Solving (14) proves the degree bound in (2). If $c<(m-1)V$, its value at $t=1$ is $m-1$, so $t<1$. Then $mt-t^2>(m-1)t$, proving both inequalities in (4).

## The annihilator and the divisor quotient

The rank-one torsion-free quotient has the form

$$
Q=\mathcal E/\mathcal F
=\mathcal I_Z\otimes\mathcal O_X(D-mH),
\qquad \operatorname{codim}Z\ge2.
\tag{15}
$$

Compose $\mathcal E\to Q$ with $Q\hookrightarrow Q^{**}$. Its restriction to $L$ is nonzero: the generic injection of $\mathcal F$ into $\Omega_X^1$ means $\mathcal F\cap L=0$. This restriction is multiplication by a nonzero section $d\in H^0(X,D)$. At every codimension-one point, the determinant of (5) and the rank-three injection identify its zero order with the determinant divisor in (12), so its divisor is exactly $D$.

Applying $\operatorname{Hom}(-,\mathcal O_X(D-mH))$ to (5), the obstruction to extending this multiplication from $L$ to $\mathcal E$ is the pushout class $d\xi$. The displayed quotient morphism already extends it. Therefore $d\xi=0$, proving the first statement of (2).

Reducing the morphism $\mathcal E\to\mathcal O_X(D-mH)$ modulo the image of $L$ produces (3). Its generic surjectivity retains the full divisor scheme: at the generic point of a component of multiplicity $a$, the local ring is a DVR $R$ with parameter $z$, the sheaf $Q$ is free, and $d$ is a unit times $z^a$. The quotient map from the free $\mathcal E$ to $Q$ is surjective, so after reducing modulo $z^a$ the induced map from $\Omega_X^1$ to $R/(z^a)$ is surjective. The codimension-two set $Z$ does not meet these generic points.

There is an equivalent local-support description. Since $t<m$, semistability of $T_X$ gives $H^0(X,T_X(D-mH))=0$. The divisor exact sequence consequently identifies

$$
\ker\!\left(
d:H^1(X,T_X(-mH))\to H^1(X,T_X(D-mH))
\right)
\simeq H^0\!\left(D,T_X(D-mH)|_D\right).
\tag{16}
$$

Thus the actual class also gives a nonzero negatively twisted tangent section along $D$. The generically surjective cotangent morphism (3) is the stronger form supplied by its HN construction.

## Vanishing consequence and scope

Suppose now that $H$ is very ample. The [ambient determinant curve exclusion](ambient-determinant-curve-exclusion.md#result) rules out (3) whenever $0<H^2D<V$ and $m\ge3$. Consequently

$$
\boxed{
H\text{ very ample},\quad m\ge3,\quad c<(m-1)V
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))=0.
}
\tag{17}
$$

The same conclusion holds at $m=2$ if every prime divisor $E\subset X$ satisfies $H^2E\ge2$. These statements retain the smooth projective and $K_X\simeq\mathcal O_X$ hypotheses above. They need neither strictness nor a minimum-volume hypothesis.

In the strict Calabi–Yau setting outside the fibred smooth-birational class, assume additionally that $H$ attains the minimum positive integral movable volume and is very ample. The [prime-span bound](chern-poor-determinant-restriction.md#a-uniform-support-count-in-the-lifting-branch) gives $H^2E\ge h^0(X,H)-3\ge2$ for every prime $E$: an embedding of the threefold into $\mathbf P^3$ would force $X\simeq\mathbf P^3$, contradicting $K_X\simeq\mathcal O_X$. Thus this actual minimum selector satisfies

$$
\boxed{
m\ge2,\quad c<(m-1)V
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))=0.
}
\tag{18}
$$

Indeed a hypothetical nonzero class supplies (3) and (4), and the degree-at-least-two version of the curve exclusion gives the contradiction. There is no separate obstruction to lifting a surface determinant: this divisor and its quotient are already defined on $X$.

The ample-only HN construction (1)–(4) remains valid without very ampleness or minimality. The vanishing statements use the separate curve exclusion and its stated embedding hypotheses. They do not control arbitrary surface extension classes, establish vanishing for a merely nef-big selector, force a nonzero negative tangent class, or prove an absolute Hodge-number bound.

For the very ample minimum selector, $c<2V$ now leaves only the possible negative tangent weights $-1,-2$, while $c<V$ leaves only $-1$. This does not supply the [negative-weight integration criterion](negative-weight-extension-integration.md#result). Serre duality identifies the groups just killed with $H^2(X,\Omega_X^1(mH))^*$, whereas integration requires the vanishing of $H^1(X,\Omega_X^1(kH))$ for $k=2,3,4$ after the [jet cutoff](jet-bundle-obstruction-cutoff.md#result), together with a nonzero weight-minus-one class. Neither those obstruction groups nor existence of the initial class is proved here. The stronger Picard-rank-one weight-two threshold in [weight-two-extension-chern-threshold.md](weight-two-extension-chern-threshold.md#result) remains a separate result; (18) extends the lower threshold to arbitrary Picard rank rather than improving that rank-one bound.

## Nef and integration follow-up

The [nef-big HN theorem](nef-big-negative-tangent-annihilator.md) now proves the actual annihilator and divisor quotient for a nef-big polarization. The divisor may have zero polarization degree. For an actual minimum with $V\ge137$ and $c\le2V+24$, the [uniform cutoff](nef-big-locally-trivial-weight-cutoff.md) puts every weight $-m$, $m\ge7$, on exceptional divisors and kills the locally trivial tangent group on the ample model. The whole group vanishes in this range when the contraction is small. The minimum also excludes every point-contracted divisor, which kills the eventual [local tail](nef-big-negative-weight-local-tail.md); a uniform cutoff for the remaining classes on curve-centred exceptional divisors is still missing.

In the very ample setting, [Picard marking](picard-marked-negative-obstruction.md) and [generic-moduli primary obstruction](generic-moduli-primary-obstruction.md) replace the integration targets by smaller explicit multiplication quotients. They improve sufficient integration inequalities but force neither a negative tangent direction nor vanishing of all remaining obstructions.
