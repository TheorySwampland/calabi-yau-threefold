# The actual incidence map for an elliptic curve and a rational wall

Date: 2026-11-01. New exploratory deduction in the supplied smooth-curve setup; pending independent mathematical review. Generic separation is reduced to a specific holomorphic determinant and its cohomological differential. The argument does not prove that this determinant is nonzero for every source, and retains the possible rigid-source case.

## Setup and conclusion

Let $X$ be a smooth strict projective Calabi–Yau threefold with ample $H$ and finite reduced complete base. Let $C\subset X$ be a smooth elliptic degree-one witness with marked reduced base point $p$ and acyclic normal bundle

$$
HC=1,\qquad H|_C=\mathcal O_C(p),\qquad
N_{C/X}=P\oplus P^{-1},\qquad H^0(N_{C/X})=H^1(N_{C/X})=0.
$$

Let $D\simeq\mathbf P^1$ satisfy

$$
HD=1,\qquad N_{D/X}=\mathcal O_D(-1)^{\oplus2},
\qquad C\cap D=\{p\}
$$

with a reduced intersection and distinct tangent lines.

The adopted [Serre operation](elliptic-serre-operation.md) makes $C$ and its reduced base point persist under every sufficiently small smooth ambient deformation. The same normal-acyclicity argument gives a unique nearby embedded $D_t$. Write $(S,0)$ for the local smooth deformation base of $X$, and use these unique relative curves $\mathcal C,\mathcal D\subset\mathcal X$.

There is a holomorphic function germ $\delta\in\mathcal O_{S,0}$, defined up to a unit, such that

$$
\boxed{C_t\cap D_t\ne\varnothing\quad\Longleftrightarrow\quad\delta(t)=0.}
\tag{1}
$$

It is an actual incidence equation, not an expected-codimension count. Its differential is the canonical map

$$
\boxed{\tau:H^1(X,T_X)\longrightarrow
Q_p:=T_pX/(T_pC+T_pD).}
\tag{2}
$$

The target is one-dimensional. If $\tau\ne0$, the incidence locus is a smooth hypersurface and a general sufficiently small deformation separates the two curves. If $\tau=0$, first-order theory alone decides nothing: higher-order separation and persistent incidence both remain possible. If $\delta$ vanishes identically, the intersection persists on the whole local base. For a rigid $X$, the base has no nontrivial direction and this method supplies no separation.

## Why the unique curve lifts do not decide incidence

For either curve, its regular embedding gives local lifts over any small ambient extension. Their gluing obstruction is in $H^1(N)$ and their ambiguity is in $H^0(N)$. Both vanish here. Thus the relative Hilbert/Douady germ is étale over the ambient deformation germ, as already used for $C$ in the Serre note. This gives unique relative curves, but it says nothing about the relative positions of those two curves.

Straighten $\mathcal C$ analytically near $p$, and choose relative coordinates $(x,y,z)$ in which

$$
\mathcal C=(y=z=0),\qquad
\mathcal D:\ x=A(y,t),\quad z=B(y,t).
$$

At $t=0$, the tangent to $D$ is the $y$-axis. The intersection condition is exactly

$$
B(0,t)=0.
\tag{3}
$$

When it holds, the nearby intersection point has $x=A(0,t)$. Properness of the curve families and the assumption that their original intersection is only $p$ let us shrink $S$ so that no intersection appears outside this coordinate neighborhood. Thus (3) proves (1) at the level of the actual analytic germ, allowing $B(0,t)$ to vanish identically or to have higher-order vanishing.

## The cohomological incidence differential

Push the two normal bundles forward to $X$, and let

$$
J=\operatorname{im}\{T_X\to N_{C/X}\oplus N_{D/X}\},
\qquad
K=\ker\{T_X\to N_{C/X}\oplus N_{D/X}\}.
$$

At the intersection, take $C=(y,z)$ and $D=(x,z)$. A vector field maps to its two normal restrictions. The only compatibility is equality of the two $\partial_z$ values at $p$. Hence there are exact sequences

$$
0\to J\to N_{C/X}\oplus N_{D/X}\to(Q_p)_p\to0,
\qquad
0\to K\to T_X\to J\to0.
\tag{4}
$$

Normal acyclicity gives a canonical isomorphism $H^1(J)\simeq Q_p$. The first arrow in (2) is therefore concretely

$$
H^1(T_X)\longrightarrow H^1(J)\simeq Q_p.
$$

A Čech representative of a Kodaira–Spencer class restricts to the two normal cocycles. Solve them separately using $H^1(N_C)=H^1(N_D)=0$. The solutions are unique up to the zero global section spaces. Their difference at $p$, modulo the two tangent lines, is exactly the first-order normal separation in (3). Thus this cohomological map is $d\delta_0$, after choosing a nonzero identification of $Q_p$ with $\mathbf C$.

The long exact sequence also gives the concrete obstruction criterion

$$
0\to H^1(K)\to H^1(T_X)\xrightarrow{\tau}Q_p
\xrightarrow{\partial}H^2(K)\to H^2(T_X)\to0.
\tag{5}
$$

In particular $\tau$ is nonzero exactly when the image under $\partial$ of a nonzero element of $Q_p$ vanishes. The sheaf $K$ consists of vector fields preserving both curve ideals; no local-freeness assumption on $K$ at the intersection is needed.

By Serre duality and the trivial volume form, the dual of (2) is a specific line in $H^2(X,\Omega_X^1)$, possibly zero. Its value is not determined by the numerical classes of $C$ and $D$. The normal acyclicity hypotheses determine the target and the unique lifting procedure, not whether this global incidence class vanishes.

## An equivalent Ext Bockstein

There is a second concrete description useful for calculation with global sheaves. Since the curves meet only at $p$, their cross-Ext groups are supported there. The local Koszul resolution gives

$$
\operatorname{Ext}^1_X(\mathcal O_C,\mathcal O_D)\simeq\mathbf C,
\qquad
\operatorname{Ext}^2_X(\mathcal O_C,\mathcal O_D)\simeq\mathbf C,
\tag{6}
$$

with other cross-Ext groups zero.

Let $\kappa$ be an ambient first-order deformation and use the unique curve lifts. The base-change Bockstein of their deformed derived Hom complex is

$$
\beta_\kappa:\operatorname{Ext}^1_X(\mathcal O_C,\mathcal O_D)
\longrightarrow\operatorname{Ext}^2_X(\mathcal O_C,\mathcal O_D).
\tag{7}
$$

In the above coordinates, straighten $C$ and write the first-order $D$ as

$$
x=\epsilon a(y),\qquad z=\epsilon b(y),\qquad\epsilon^2=0.
$$

Restricting the Koszul resolution of $(y,z)$ to $D_\epsilon$ gives the pair of functions $(y,\epsilon b(y))$. The degree-one generator at $\epsilon=0$ has differential $\pm\epsilon b(y)$, so

$$
\boxed{\beta_\kappa(1)=\pm b(0).}
\tag{8}
$$

This is exactly $\tau(\kappa)$. Intrinsically, the volume form identifies the resulting map from $T_pD$ to $T_pC^*$ with the excess normal line $Q_p$ through

$$
(v_C,v_D,\tau(\kappa))\longmapsto\Omega_X(v_C,v_D,\tau(\kappa)).
$$

Thus separation to first order is equivalent to failure of the unique nonzero cross-extension class to lift along the actual individual curve lifts. The general derived deformation framework is [Huybrechts–Thomas, *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*, arXiv:0805.3527v2, Introduction and §3](https://arxiv.org/pdf/0805.3527v2). Equation (8) is the direct local calculation needed here. It is a secondary lifting/Bockstein operation, not an unspecified direct cup product with the extension class.

## The Serre splitting determinant is the incidence equation

Let $\mathcal E$ be the rank-two Serre bundle and $s$ its regular section cutting out $C$:

$$
0\to\mathcal O_X\xrightarrow{s}\mathcal E\to I_C\to0,
\qquad\det\mathcal E=\mathcal O_X.
$$

The adopted Serre note gives its deformation with the ambient source and section. Restrict to $D$. Saturating the section, whose zero has length one, gives

$$
0\to\mathcal O_D(1)\to\mathcal E|_D\to\mathcal O_D(-1)\to0.
$$

The extension splits because $H^1(\mathbf P^1,\mathcal O(2))=0$. Hence

$$
\mathcal E|_D\simeq\mathcal O_D(1)\oplus\mathcal O_D(-1),
\qquad h^0(\mathcal E|_D)=2,\quad h^1(\mathcal E|_D)=0.
\tag{9}
$$

After shrinking $S$, the restrictions $E_t=\mathcal E_t|_{D_t}$ have trivial determinant, $h^0=2$, and $h^1=0$. The splitting theorem on $\mathbf P^1$ leaves precisely two possibilities:

$$
\boxed{
E_t\simeq\mathcal O^{\oplus2}
\quad\text{or}\quad
E_t\simeq\mathcal O(1)\oplus\mathcal O(-1).
}
\tag{10}
$$

The primary splitting source is [Grothendieck, *Sur la classification des fibrés holomorphes sur la sphère de Riemann*, Theorem 2.1](https://math.berkeley.edu/~nadler/grothendieck.classification.pdf). The dimension computation excludes every splitting with positive summand of degree at least two.

Let $g:\mathcal D\to S$. Cohomology and base change make $g_*(\mathcal E|_{\mathcal D})$ a rank-two bundle. The determinant of its evaluation map

$$
g^*g_*(\mathcal E|_{\mathcal D})\longrightarrow\mathcal E|_{\mathcal D}
\tag{11}
$$

is pulled back from a line bundle on $S$, since the target determinant is trivial along the rational fibres. Choose local frames and denote the resulting function by $\delta$.

**Theorem.** This determinant is an actual defining equation for the nearby incidence germ, and

$$
\boxed{
\delta(t)\ne0\Longleftrightarrow E_t\simeq\mathcal O^{\oplus2}
\Longleftrightarrow C_t\cap D_t=\varnothing.
}
\tag{12}
$$

**Proof.** In the trivial splitting every nonzero section is nowhere zero. In the other splitting every section lies in the positive summand and a nonzero section has exactly one zero. The restricted Serre section is nonzero, and its zero scheme is exactly $C_t\cap D_t$. This proves the equivalences.

To identify the scheme equation rather than only its support, take the restricted Serre section as one member of a local basis of the rank-two direct image, and take a second section $v$ nonzero at the original intersection. It remains nonzero nearby. In a local bundle frame containing $v$, the Serre section has components $(A(y,t),u(y,t)\delta(t))$ with $u$ a unit. At $t=0$, $A$ has a simple zero along $D$. The implicit function theorem eliminates $y$, leaving precisely the equation $\delta(t)=0$ on $S$. This agrees with (3), so its differential is (2). $\square$

Equivalently, after trivializing the rational curve family, the restriction family can be expressed as an extension of $\mathcal O(1)$ by $\mathcal O(-1)$. Its single extension parameter lies in $H^1(\mathcal O(-2))\simeq\mathbf C$; the nonzero Euler extension has middle term $\mathcal O^{\oplus2}$. The determinant above is that parameter up to a unit. This gives a bundle-theoretic calculation of the same actual incidence map, rather than a dimension-based prediction of separation.

There is also a global restriction-map realization. Let $\operatorname{At}(\mathcal E,D)$ be the Atiyah algebroid of first-order differential operators on $\mathcal E$ whose symbol is tangent to $D$. The adopted vanishings $H^1(\operatorname{End}\mathcal E)=H^2(\operatorname{End}\mathcal E)=0$, together with the acyclicity of $N_{D/X}$, give

$$
H^1(\operatorname{At}(\mathcal E,D))\simeq H^1(T_X).
$$

Restriction induces a map to $H^1(\operatorname{At}(\mathcal E|_D))$. On $D\simeq\mathbf P^1$, all infinitesimal automorphisms of $D$ lift to $\mathcal O(1)\oplus\mathcal O(-1)$, and $H^1(T_D)=0$. Its Atiyah sequence therefore identifies the target with

$$
H^1(D,\operatorname{End}(\mathcal E|_D))
=H^1(D,\mathcal O_D(-2))\simeq\mathbf C.
$$

The resulting restriction map is $\tau$ up to the nonzero choice of identification of its target. The algebroid formulation incorporates both the unique ambient bundle deformation and the unique curve lift; it does not hold the embedding of $D$ artificially fixed.

## Avoiding the base point does not remove the wall

The persistent marked point can be made the relative origin on $\mathcal C$. In the local coordinates of (3),

$$
p_t\in D_t\Longleftrightarrow A(0,t)=B(0,t)=0,
\qquad
C_t\cap D_t\ne\varnothing\Longleftrightarrow B(0,t)=0.
\tag{13}
$$

The marked-incidence locus has two local equations, while curve incidence has one. Leaving the marked-incidence locus need not separate the curves: the intersection may move to a point $q_t\ne p_t$ on the elliptic curve.

Near the given configuration, $D_t$ cannot meet another original base point, and reducedness gives a unique nearby base point near $p$. Since $H_tD_t=1$, the complete restriction to $D_t$ has rank one exactly when $p_t\in D_t$, and rank two when $D_t$ avoids that base point. Rank two therefore does not by itself remove the contact wall.

On the blowup of $C_t$, an intersection of length one gives

$$
(\pi_t^*H_t-E_{C_t})D_t'=1-1=0
$$

wherever this divisor is nef in the retained positivity scope. A wall-free conclusion for this curve requires the genuine disjointness in (12). No projective flop or contraction is inferred merely from $N_{D/X}=\mathcal O(-1)^{\oplus2}$; that normal type alone supplies only local contraction geometry.

## Why the reduced union is not the separation family

There is a useful caution for union-normal or stable-map arguments. The central reduced union has

$$
\chi(\mathcal O_{C\cup D})=\chi(\mathcal O_C)+\chi(\mathcal O_D)-1=0,
$$

whereas a disjoint nearby union has Euler characteristic one. Therefore the reduced unions of independently lifted curves do not form a flat family across separation. A flat limit of disjoint unions carries an additional length-one contribution at the original intersection. Deformations of the reduced nodal union with its fixed Hilbert polynomial study a different functor; they cannot be substituted for the independent-curve incidence calculation above.

## The unresolved global question

The actual question is now whether the determinant (11) is nonconstant, or at least whether the cohomological map (2), equivalently the Bockstein (7), is nonzero. The supplied normal bundles and Calabi–Yau volume form identify this test but do not evaluate it. No semiregularity theorem used here forces either answer. Global rigidity of the Serre bundle on a fixed source does not make its restrictions isotrivial when the ambient complex structure changes.

If a geometric argument proves $\tau\ne0$, generic smooth deformation removes this particular rational contact wall while preserving the elliptic witness and its base point. If only a higher jet of $\delta$ is nonzero, generic separation still follows, but not from first-order theory. If $\delta\equiv0$, or if $X$ is rigid, a different wall operation is necessary. This note establishes the criterion and the exact incidence equation, not universal wall removal or a Hodge bound.
