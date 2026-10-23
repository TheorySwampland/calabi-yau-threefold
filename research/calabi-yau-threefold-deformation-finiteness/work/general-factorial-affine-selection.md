# Factorial affine geometry and the boundary order of volume

Date: 2026-10-23. Status: an explicit failure mechanism for the proposed algebraic tangent-bundle bridge, including a counterexample inside the strict Calabi–Yau class and an unbounded family of factorial affine threefolds outside it. Independent mathematical review remains pending. No upper bound for the primitive Calabi–Yau cube and no infinite family of strict Calabi–Yau deformation classes is obtained.

Subsequent update: [order-zero cover rigidity](general-zero-order-affine-selection.md) proves that a finite étale cover of the affine complement with another smooth Calabi–Yau ample-boundary completion must extend étale across the boundary. If the cover is factorial, a boundary \(S\sim mH\) forces \(m=1\), and the new degree is bounded by \(|\pi_1(X)|S^3\) for the fixed source. Unrelated primitive completions remain unbounded by this result.

## Result

The [smooth affine extension construction](general-smooth-affine-extension.md) reduces a primitive Picard-rank-one compactification to a smooth factorial affine threefold, while retaining a pole filtration and a volume form of order zero at infinity. The present calculation separates the force of these requirements.

* Factoriality and topological triviality of the tangent bundle do not imply algebraic stable triviality, even for an actual smooth strict Calabi–Yau complement. A smooth complete intersection of type $(1,1,3)$ in $\operatorname{Gr}(2,5)$ has primitive cube $15$ and $c_2H=66$. Its very general hyperplane complement has nonzero algebraic $c_2(TU)$.
* The same polarized Calabi–Yau admits a special smooth hyperplane complement with stably free tangent bundle. Thus this algebraic Chern class depends on the boundary's Noether–Lefschetz position, even when the compactification and polarization are fixed.
* There is an explicit unbounded family of smooth factorial affine threefolds with trivial canonical bundle, $b_2=0$, a nonexact nowhere-vanishing volume form, and finite automorphism group. No fixed positive integer annihilates their tangent second Chern classes in the Chow group. Their compactifications are canonically polarized rather than Calabi–Yau: the volume form has positive, unbounded zero order at infinity.

Consequently, a uniform affine tangent-Chern annihilator cannot be inferred from those qualitative affine conditions. Any remaining argument must use additional information, such as the prescribed zero boundary order and the compatible multiplication in the canonical-ring extension. The unbounded example below does not satisfy that extension condition.

## The Chow localization bridge

Let $X$ be a smooth projective threefold, $H$ a very ample divisor, and $S\in|H|$ a smooth member. Assume

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad
\operatorname{Pic}(S)=\mathbf Z[H|_S].
\tag{1}
\]

Put $U=X\setminus S$, $d=H^3$, and $c=c_2(X)\cdot H$. The localization sequence for Chow groups is

\[
\operatorname{CH}^1(S)\xrightarrow{i_*}
\operatorname{CH}^2(X)\longrightarrow
\operatorname{CH}^2(U)\longrightarrow0.
\tag{2}
\]

If $N c_2(TU)=0$ for a positive integer $N$, then (1) and (2) imply

\[
N c_2(TX)=aH^2\quad\text{in }\operatorname{CH}^2(X)
\quad\text{for some }a\in\mathbf Z.
\tag{3}
\]

Intersecting with $H$ gives the exact necessary divisibility

\[
\boxed{d\mid Nc.}
\tag{4}
\]

If additionally $c>0$, a uniform annihilator would imply $d\le Nc$. No annihilator assertion follows from (2); (4) is a consequence of one, not a proof of one.

The surface hypothesis in (1) is available for very general $S$ whenever $h^{2,0}(X)=0<h^{2,0}(S)$. Indeed, Moishezon's Noether–Lefschetz theorem applies to a very ample system with nonzero evanescent $H^{0,2}$; an explicit statement is given in [Lopez–Maclean, *Explicit Noether–Lefschetz for arbitrary threefolds*, introduction](https://arxiv.org/pdf/math/0507362#page=2). This is a very-general assertion and cannot be imposed on an arbitrary smooth boundary.

There is a separate topological point. A smooth affine complex threefold has the homotopy type of a CW complex of real dimension at most three. If its canonical bundle is trivial, its complex tangent bundle has an $\mathrm{SU}(3)$ structure and is topologically trivial, since $B\mathrm{SU}(3)$ is three-connected. This says nothing about the algebraic class in (2).

## A strict Calabi–Yau with nontrivial affine tangent class

Let $G=\operatorname{Gr}(2,5)\subset\mathbf P^9$, with Plücker class $H$ and rank-two tautological bundle $\mathcal S$. Set $P=c_2(\mathcal S^\vee)$. Choose a smooth complete intersection

\[
X=G\cap H_1\cap H_2\cap C_3,
\tag{5}
\]

where the two $H_i$ are hyperplanes and $C_3$ is a cubic hypersurface. Adjunction and $K_G=-5H$ give $K_X=0$. Integral Lefschetz gives $\pi_1(X)=0$ and $H^2(X,\mathbf Z)=\mathbf Z[H]$, hence $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ and $\operatorname{Pic}(X)=\mathbf Z[H]$. This is in the strict smooth projective Calabi–Yau class.

The degree and Chern calculation is short:

\[
\deg G=5,\qquad \int_G PH^4=2,\qquad
c_2(TG)=11H^2+P.
\tag{6}
\]

The normal bundle in (5) is $\mathcal O(H)^{\oplus2}\oplus\mathcal O(3H)$. Therefore

\[
c_2(TX)=4H^2+P|_X,
\qquad d=15,
\qquad c=4\cdot15+3\cdot2=66.
\tag{7}
\]

For a very general $S\in|H|_X$, the surface has $p_g(S)>0$ by adjunction, so the preceding Noether–Lefschetz statement gives $\operatorname{Pic}(S)=\mathbf Z[H|_S]$. Its complement $U$ is smooth affine and factorial, because

\[
\operatorname{Pic}(U)=\operatorname{Pic}(X)/\mathbf Z[S]=0.
\tag{8}
\]

Equation (4) now yields

\[
N c_2(TU)=0\quad\Longrightarrow\quad 15\mid66N
\quad\Longrightarrow\quad5\mid N.
\tag{9}
\]

In particular $c_2(TU)\ne0$, and $TU$ is not algebraically stably free. Nevertheless, $K_U=0$, $b_2(U)=0$, and its tangent bundle is topologically trivial. The usual Calabi–Yau volume form is nonexact on $U$ by the Gysin injection $H^3(X)\hookrightarrow H^3(U)$. Thus the proposed stable-freeness shortcut fails inside the target class, without weakening the compactification hypotheses.

## Boundary dependence on the same Calabi–Yau

The preceding obstruction is not a numerical invariant of $(X,H)$. Fix a decomposable Plücker coordinate $p_{12}$. The complement

\[
G\cap\{p_{12}\ne0\}=\mathbf A^6
\tag{10}
\]

is the standard Grassmannian big cell. Its boundary $D=G\cap\{p_{12}=0\}$ has singular locus $\operatorname{Gr}(2,3)\simeq\mathbf P^2$. A general complete intersection (5) avoids this singular locus: its two hyperplanes cut it to a point, and the cubic avoids that point. General transversality on the smooth locus of $D$ then makes

\[
S_0=X\cap D
\tag{11}
\]

a smooth hyperplane surface.

The complement $U_0=X\setminus S_0$ is a smooth affine complete intersection of three equations in the $\mathbf A^6$ of (10). The conormal sequence and affineness split the exact sequence of vector bundles

\[
0\longrightarrow TU_0\longrightarrow\mathcal O_{U_0}^{\oplus6}
\longrightarrow\mathcal O_{U_0}^{\oplus3}\longrightarrow0.
\tag{12}
\]

Hence $TU_0\oplus\mathcal O^{\oplus3}\simeq\mathcal O^{\oplus6}$ and $c_2(TU_0)=0$. This complement remains factorial by (8).

For this same $X$, a very general smooth member of $|H|$ has the nonvanishing conclusion (9). In particular the special surface $S_0$ necessarily has a Picard class not induced by $X$. All smooth members lie in the same connected smooth locus of $|H|$; isotopy of the smooth divisors in the fixed compact manifold $X$ identifies the ordinary topological types of their complements. Algebraic stable triviality changes despite that topological identification.

## An unbounded factorial affine family

For every integer $n\ge8$, take a general smooth threefold linear section

\[
X_n\subset G_n=\operatorname{Gr}(2,n)
\tag{13}
\]

of codimension $2n-7$. Let $H$ denote its Plücker class and choose a very general smooth $S_n\in|H|$. Adjunction and Lefschetz give

\[
K_{X_n}=(n-7)H,\qquad
\operatorname{Pic}(X_n)=\mathbf Z[H],\qquad
h^{2,0}(X_n)=0.
\tag{14}
\]

Since $K_{S_n}=(n-6)H|_{S_n}$ has nonzero sections, Noether–Lefschetz gives $\operatorname{Pic}(S_n)=\mathbf Z[H|_{S_n}]$. The smooth affine complements $U_n=X_n\setminus S_n$ therefore satisfy

\[
\operatorname{Pic}(U_n)=0,\qquad K_{U_n}\simeq\mathcal O_{U_n},
\qquad H^1(U_n,\mathbf Q)=H^2(U_n,\mathbf Q)=0.
\tag{15}
\]

The cohomological assertion follows from the Gysin sequence, since $H^1(X_n)=H^1(S_n)=0$ and $H^2(X_n,\mathbf Q)=\mathbf Q[H]$. The boundary is primitive and irreducible.

Write $C_j=\frac1{j+1}\binom{2j}{j}$ for the Catalan number. Schubert calculus gives

\[
d_n=H^3=C_{n-2}\longrightarrow\infty.
\tag{16}
\]

Thus these are actual smooth factorial affine charts with unbounded primitive boundary cube; no singular or merely formal algebra is used.

### Tangent Chern denominator

On $G_n$ put $P=c_2(\mathcal S^\vee)$. The tautological sequence and $TG_n=\mathcal S^\vee\otimes Q$ give

\[
c_2(TG_n)=\frac{n^2-n+2}{2}H^2+(n-4)P.
\tag{17}
\]

Dividing the total Chern class by $(1+H)^{2n-7}$ yields

\[
c_2(TX_n)=A_nH^2+(n-4)P|_{X_n},
\qquad A_n=\frac{n^2-13n+44}{2}\in\mathbf Z.
\tag{18}
\]

The cycle $P$ is represented by $\operatorname{Gr}(2,n-1)\subset G_n$, so

\[
\frac{PH|_{X_n}}{H^3}
=\frac{C_{n-3}}{C_{n-2}}
=\frac{n-1}{2(2n-5)}.
\tag{19}
\]

With $c_n=c_2(X_n)\cdot H$ and $q=2n-5$, equations (18)–(19) give

\[
\frac{c_n}{d_n}
=A_n+\frac{(n-4)(n-1)}{2(2n-5)}
=A_n+\frac{q^2-9}{8q}.
\tag{20}
\]

Since $q$ is odd, the exact reduced denominator in (20) is

\[
q_n=\frac{q}{\gcd(q,9)}\ge\frac{2n-5}{9}\longrightarrow\infty.
\tag{21}
\]

By (4),

\[
N c_2(TU_n)=0\quad\Longrightarrow\quad q_n\mid N.
\tag{22}
\]

There is consequently no fixed positive integer $N$ annihilating $c_2(TU)$ for all smooth factorial affine complex threefolds with trivial canonical bundle, even with the further properties below. This conclusion does not assert that any individual class $c_2(TU_n)$ is torsion.

### Nonexact volume and finite automorphism group

Let $s_n$ cut out $S_n$. Under (14), the section $s_n^{n-7}$ defines a nonzero holomorphic three-form $\Omega_n$ with

\[
\operatorname{div}_{X_n}(\Omega_n)=(n-7)S_n.
\tag{23}
\]

It is nowhere vanishing on $U_n$. The Gysin map $H^3(X_n,\mathbf C)\to H^3(U_n,\mathbf C)$ is injective because $H^1(S_n,\mathbf C)=0$. Hodge theory gives $[\Omega_n]\ne0$ on $X_n$, so its restriction is nonexact in algebraic de Rham cohomology.

Every automorphism of $U_n$ induces a birational automorphism of $X_n$. Since $K_{X_n}$ is ample, this birational automorphism group is finite; general-type finiteness is also a consequence of [Hacon–McKernan–Xu, *On the birational automorphisms of varieties of general type*](https://annals.math.princeton.edu/2013/177-3/p06). In fact every such birational automorphism extends to the canonical model $X_n$ and preserves $S_n$. Filtration-preserving algebraic derivations therefore vanish as well, by the same extension-to-the-pair argument as in the preceding affine note.

Finally $\mathcal O(U_n)^\times=\mathbf C^\times$: the divisor of any unit on $X_n$ is supported on the single ample boundary, and a principal divisor cannot be a nonzero multiple of that boundary. Every algebraic volume generator on $U_n$ is thus a scalar multiple of $\Omega_n|_{U_n}$.

## The condition that remains unused

The unbounded family (13) passes smoothness, factoriality, trivial affine canonical bundle, primitive ample boundary, vanishing $b_2$, nonexact volume, finite automorphism group, and the absence of filtration-preserving vector fields. Its failure to be a strict Calabi–Yau compactification is measured by the precise integer in (23): every volume generator has boundary order $n-7>0$. The required Calabi–Yau extension has order zero. Within the displayed linear-section family that equality occurs only at $n=7$, where $H^3=C_5=42$.

The family therefore cannot serve as an infinite Calabi–Yau counterexample. It does show that discarding the zero-order volume extension, or replacing it by nonexactness of the affine volume, loses decisive information. The actual Calabi–Yau example (5) separately rules out recovering that missing information through unconditional algebraic stable triviality of $TU$.

The unresolved step remains quantitative: derive an upper bound from the multiplication and smoothness of the canonical-ring extension with its prescribed order-zero volume, or construct unbounded smooth factorial solutions satisfying that exact condition. No such step is supplied here.
