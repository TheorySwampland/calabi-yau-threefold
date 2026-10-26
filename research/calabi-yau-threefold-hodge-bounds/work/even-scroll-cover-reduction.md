# Double cover of an even residual scroll

Date: 2026-10-23. Status: new global geometric reduction, pending separate mathematical review. An actual square root of a normal residual degree-eight exceptional divisor produces a smooth strict Calabi–Yau cover with bounded carried second-Chern pairing. That divisor is the sole divisorial component of the original minimum-selector contraction, and the cover's continued ample-model morphism is small. No volume or Hodge bound for the remaining strict cover is proved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ be its actual minimum nef selector, and write

$$
f:X\longrightarrow Y,\quad H=f^*A,\quad
V=H^3\ge730,\quad c=c_2(X)H\le2V+24,\quad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

Suppose an exposed primitive contraction factors it as

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad f=h\circ g,
\tag{2}
$$

with normal rational exceptional divisor $E$, cube $E^3=8$, and centre $C\simeq\mathbf P^1$. Assume additionally an actual Picard-group square root

$$
\boxed{\mathcal O_X(E)\simeq\mathcal D^{\otimes2}.}
\tag{3}
$$

Write $D$ for the class of $\mathcal D$ and $H|_E=p^*\mathcal O_C(a)$. Then there is a connected smooth projective strict Calabi–Yau threefold $X^{\dagger}$, a finite double quotient $\nu:X^{\dagger}\to Z$, and a nef-big Cartier divisor $H^{\dagger}=\nu^*h^*A$, such that

$$
\boxed{
\begin{gathered}
(H^{\dagger})^3=2V,\qquad h^0(H^{\dagger})=r+\epsilon,\qquad
\epsilon\in\{0,1\},\qquad a=4(r-\epsilon),\\
c^{\dagger}:=c_2(X^{\dagger})H^{\dagger}
=2c-3a=c-2V+12\epsilon\in[0,36],\\
\#\operatorname{Exc}_{\mathrm{div}}(f)=1,\qquad
\text{the full-ring morphism of }H^{\dagger}\text{ is small}.
\end{gathered}}
\tag{4}
$$

In particular $4\mid a$ and $c\ge2V-12\epsilon$. Its involution $\iota$ gives

$$
\boxed{
h^{1,1}(X)=\dim H^{1,1}(X^{\dagger})^\iota+1,
\qquad h^{2,1}(X)=\dim H^{2,1}(X^{\dagger})^\iota.
}
\tag{5}
$$

Consequently $S(X)\le S(X^{\dagger})+1$, where $S=h^{1,1}+h^{2,1}$. The carried polarization is not asserted to attain the cover's own movable minimum.

## Actual cover and smooth blowdown

The degree-eight classification gives $E\simeq\mathbf F_n$ with a smooth conic ruling and no degenerate fibres. The target has ordinary transverse $A_1$ singularities everywhere along $C$ and is smooth away from $C$. This is the zero-discriminant case of [Gross, Theorems 1.1 and 1.4](https://arxiv.org/pdf/alg-geom/9512002#page=5), with the corrected singular-fibre formula in [Wilson, §3](https://arxiv.org/pdf/alg-geom/9707008#page=7).

Use the section defining $E$ to form the cyclic cover

$$
\pi:W=\operatorname{Spec}_X(\mathcal O_X\oplus\mathcal D^{-1})\longrightarrow X,
\tag{6}
$$

where multiplication uses $\mathcal D^{-2}\simeq\mathcal O_X(-E)\hookrightarrow\mathcal O_X$. Its smooth reduced branch divisor makes $W$ smooth. It is projective because $\pi$ is finite, and connected because a disconnected degree-two cover of a connected normal variety would consist of two degree-one components and could not have a branch divisor. The ramification divisor $R$ maps isomorphically to $E$.

Take the global Stein factorization

$$
W\xrightarrow{b}X^{\dagger}\xrightarrow{\nu}Z
\tag{7}
$$

of $g\circ\pi$. The middle variety is projective, being finite over $Z$. Locally along $C$, the original resolution is the minimal $A_1$ resolution times a disc. That surface resolution is $\operatorname{Tot}\mathcal O_{\mathbf P^1}(-2)$ near the zero section. Its double cover branched along the zero section is $\operatorname{Tot}\mathcal O_{\mathbf P^1}(-1)$, which blows down to the smooth plane. Thus $X^{\dagger}$ is smooth along a curve $C^{\dagger}\simeq C$, and $b$ is its blowup. Away from $C$, the cover is étale over the smooth locus of $Z$, so $X^{\dagger}$ is smooth everywhere.

The involution on $X^{\dagger}$ has fixed locus exactly $C^{\dagger}$, and $\nu$ is étale in codimension one. The Cartier trivial canonical bundle of $Z$ therefore pulls back to

$$
K_{X^{\dagger}}\sim0.
\tag{8}
$$

Restriction of (3) to $E$ makes $K_E=-2s-(n+2)f$ twice an integral class, so $n$ is even. This does not assert evenness for a scroll without the global square root (3).

## The other eigenspace has at most one section

Put $L=h^*A$, so $g^*L=H$, and $H^{\dagger}=\nu^*L$. It is Cartier, nef and big, and $b^*H^{\dagger}=\pi^*H$. The smooth curve blowup has $Rb_*\mathcal O_W=\mathcal O_{X^{\dagger}}$. Projection formula and (6) yield

$$
H^i(X^{\dagger},H^{\dagger})
\simeq H^i(X,H)\oplus H^i(X,H-D)
\tag{9}
$$

in every degree, with the invariant and anti-invariant summands displayed. Nef-big vanishing on the smooth $K$-trivial cover makes $H-D$ acyclic in every positive degree.

Set $\epsilon=h^0(X,H-D)$. If $\epsilon\ge2$, the integral moving part $M$ of $|H-D|$ is nonzero and is big in the nonfibred branch. The difference $H-M$ is $\mathbf Q$-linearly equivalent to the nonzero effective rational divisor $E/2$ plus the fixed part. The [strict rational movable-volume decrement](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume) gives $\operatorname{vol}(M)<V$, contradicting the actual minimum. Hence $\epsilon\le1$. This argument needs no section of $\mathcal D$.

Ruled adjunction gives $H^2E=0$, $HE^2=-2a$, $E^3=8$ and $c_2(X)E=-4$. Since $2D=E$, Riemann–Roch and (9) give

$$
\epsilon=\chi(X,H-D)=r-\frac a4.
\tag{10}
$$

Thus $a=4(r-\epsilon)$. Finite degree gives $(H^{\dagger})^3=2V$, and (9) gives $h^0(H^{\dagger})=r+\epsilon$. Riemann–Roch on $X^{\dagger}$, with $\chi(\mathcal O_{X^{\dagger}})=0$ by Serre duality, gives

$$
c^{\dagger}=12(r+\epsilon)-4V
=c-2V+12\epsilon=2c-3a.
\tag{11}
$$

Miyaoka nonnegativity and the source ceiling imply $0\le c^{\dagger}\le36$. The actual cover supplies the vanishing in (10); no vanishing is inferred just from a formal fractional divisor.

## No second null prime

Normalize $Y$ in the function field of $X^{\dagger}$. Stein factorization gives

$$
X^{\dagger}\xrightarrow{f^{\dagger}}T\xrightarrow{\tau}Y,
\qquad H^{\dagger}=(f^{\dagger})^*\tau^*A.
\tag{12}
$$

Here $\tau$ is finite and $f^{\dagger}$ is birational with connected fibres, so it is the full-ring morphism of $H^{\dagger}$. Its fibres have dimension at most one: fibres of $X^{\dagger}\to Y$ are finite over fibres of $Z\to Y$, and the latter have this bound because the original $f$ does. As a nef-big ample model of smooth $K$-trivial $X^{\dagger}$, the target $T$ is canonical Gorenstein with trivial canonical class.

Suppose $F\ne E$ is another $f$-exceptional prime. Its image $g(F)$ remains a prime on $Z$. A prime component $F^{\dagger}$ of its finite inverse image under $\nu$ is exceptional for $f^{\dagger}$. Its centre $\Gamma^{\dagger}$ maps finitely onto $\Gamma=f(F)$, whence

$$
(\tau^*A)\Gamma^{\dagger}
=\deg(\Gamma^{\dagger}\to\Gamma)\,A\Gamma
\ge A\Gamma\ge r-2.
\tag{13}
$$

The final inequality uses the original source's [centre-degree theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension), not a minimum hypothesis on the cover. Apply [orbifold Chern localization](minimum-selector-exceptional-curve-rank.md#localization-in-the-required-generality) to $f^{\dagger}$. Its positivity input holds for every projective $K$-trivial threefold. A nontrivial transverse ADE singularity has charge at least $3/2$, so

$$
c^{\dagger}\ge\frac32(r-2)\ge180,
\tag{14}
$$

contrary to $c^{\dagger}\le36$. Therefore $E$ is the only divisorial component of $f$.

Conversely, an exceptional prime of $f^{\dagger}$ would map under finite $\nu$ to an $h$-exceptional prime of $Z$, hence to the image of an original $F\ne E$. There are none. Thus $f^{\dagger}$ is small. Isolated small exceptional curves may remain.

## Euler parity and Hodge transfer

Euler additivity for the branched cover and the curve blowup gives

$$
e(W)=2e(X)-4=e(X^{\dagger})+2,
\qquad
\boxed{e(X^{\dagger})=2e(X)-6\equiv2\pmod4.}
\tag{15}
$$

If $X^{\dagger}$ were irregular, [Beauville's decomposition theorem](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf), already used in the [surface-projection bound](minimum-selector-surface-projection-bound.md), would give a finite étale cover by an abelian threefold or a K3 surface times an elliptic curve. Both have Euler characteristic zero. This contradicts (15). Hence $h^1(\mathcal O_{X^{\dagger}})=0$, and Serre duality also gives $h^2(\mathcal O_{X^{\dagger}})=0$: the cover is strict.

The finite quotient identifies the invariant summand of $\nu_*\mathbf Q_{X^{\dagger}}[3]$ with $\mathrm{IC}_Z$, so $IH^*(Z,\mathbf Q)$ is the invariant Hodge summand of $H^*(X^{\dagger},\mathbf Q)$. The primitive semismall resolution $g$ adds exactly $H^{*-2}(C,\mathbf Q)(-1)$. Since $C\simeq\mathbf P^1$, it adds one $(1,1)$ class and no degree-three cohomology. This is the [semismall Hodge transfer](minimum-selector-semismall-hodge-transfer.md), and proves (5).

## Remaining scope

The square root (3) is essential. A normal degree-seven prime cannot have one, since its cube is seven; an arbitrary degree-eight prime need not have one. The [restriction-index calculation](residual-ruled-restriction-index.md) does not supply global divisibility.

The strict cover in (4) has a carried nef-big polarization of Chern degree at most thirty-six and a small ample-model morphism. Its volume is still $2V$, and no assertion identifies this polarization with its actual minimum. Its small exceptional curves and global Picard number remain uncontrolled. Even with a very ample polarization, the existing [fixed-Chern result](fixed-chern.md) does not itself bound the Hodge sum. Thus this is a geometric reduction of the even-scroll branch, not a resolution of the unrestricted Hodge-bound problem.

The subsequent [birational-polarization theorem](even-cover-birational-polarization.md) proves that $|H^{\dagger}|$ is birational and hence $\epsilon=1$, with no minimum hypothesis on the cover. Its inherited polarization-degree floor also gives [vanishing of every negative full-cone tangent weight](even-scroll-cover-negative-tangent-vanishing.md) directly for the carried polarization throughout $V\ge730$. This avoids minimum transport for that particular vanishing application, but still needs an independent tangent-existence mechanism to yield a contradiction. The separate [bounded-Chern selector analysis](bounded-chern-volume-selector-fixed-prime.md) excludes a sole fixed prime with either specified triple $(E^3,c_2E,\chi(\mathcal O_E))=(7,-2,1)$ or $(8,-4,1)$ without primitive exposure. Its exhaustive negative-prime alternatives require the corrected endpoint hypothesis and do not yet produce an unrestricted minimum with bounded Chern pairing.

The next continuation [excludes zero carried Chern degree](even-cover-positive-chern.md), so $c^{\dagger}\in\{4,8,\ldots,36\}$. The [small-polarization negative-prime bound](small-polarization-negative-prime-degree-bound.md) gives $(H^{\dagger})^2F\le9(c^{\dagger})^2/4$ for each negative-Chern prime satisfying its primitive-endpoint condition. If that condition covers every negative prime on the carried model, $V>8751$ makes the Chern functional nonnegative on the entire pseudoeffective divisor cone. Without such coverage, the vertical-nonnormal branch remains outside that conclusion. The degree argument uses smallness, the cover's nonzero Euler characteristic and the stated endpoint data, not minimum transport. The [anti-divisor fibration](even-cover-anti-divisor-surface-fibration.md) and [exact conductor algebra](even-cover-conductor-algebra.md) further constrain the actual involution geometry, while leaving the unrestricted Hodge bound open.

## Subsequent source-volume closure

The [canonical moving-volume theorem](canonical-moving-volume-bound.md) now bounds the original minimum-selector source by $H^3\le254016$ throughout $c_2(X)H\ge2H^3-8$. Every actual cover here lies in that range: the later positive-Chern and birationality results give $m=c_2(X^{\dagger})H^{\dagger}\in\{4,8,\ldots,36\}$ and $c_2(X)H=2H^3+m-12$. Hence this entire cover-source branch is Hodge bounded by the accepted source-volume transfer, pending separate review. No minimum property of $H^{\dagger}$ is required. The later conductor, normalization and quartic results remain independent structural refinements rather than missing steps in this branch.
