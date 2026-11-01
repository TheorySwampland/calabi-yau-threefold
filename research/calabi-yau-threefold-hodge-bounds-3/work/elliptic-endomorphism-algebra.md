# Global endomorphism multiplication and its spectral constraint

Date: 2026-11-01. Seventh-batch continuation from `83cd588`. Actual endomorphism algebra gives a rigid determinant fibre, a zero scheme with exact interpolation, and a Picard-one obstruction to split spectral covers. A pure normal quadratic remains compatible with a nonzero global determinant; the global nilpotent alternative instead forces an actual rigid surface. These deductions do not prove vanishing of the degree-one lifting defect or produce a different complete CY source polarization. Separate mathematical review remains pending.

## Actual algebra and trace map

Retain the strict smooth projective CY source $X$, nef-big selector $H$, smooth reduced elliptic witness $C$, and its Serre extension from [elliptic-serre-operation.md](elliptic-serre-operation.md):

$$
0\to\mathcal O_X\xrightarrow{s}\mathcal E\xrightarrow{q}I_C\to0,
\qquad\det\mathcal E=\mathcal O_X,\qquad HC=1.
$$

Use $I_C\hookrightarrow\mathcal O_X$ to define $J=sq$. Then $J^2=0$ and

$$
H^0(X,\mathcal End\mathcal E)=\mathbf C\,1\oplus\mathbf C\,J.
$$

Put $\mathcal A=\mathcal End_0\mathcal E\simeq\operatorname{Sym}^2\mathcal E$. Both $\mathcal E$ and $\mathcal A$ have vanishing first and second cohomology in all $H$-twists. For $n\ge1$, writing $r_n=h^0(nH)$,

$$
h^0(\mathcal A(nH))=3r_n-4n,\qquad H^{>0}(\mathcal A(nH))=0,
$$

while $h^0(\mathcal A)=h^3(\mathcal A)=1$.

For an actual trace-free twisted endomorphism $K\in H^0(\mathcal A(nH))$, set

$$
u_K=\operatorname{tr}(JK)=q(Ks)\in H^0(X,nH I_C^2),
\tag{1}
$$

with the harmless fixed scalar determined by the alternating identification. The actual symmetric Serre sequence and $H^1(\mathcal E(nH))=0$ make (1) surjective in every positive degree. Its kernel is the image of $H^0(\mathcal E(nH))$ under multiplication by $s$.

For degree one, $u_K$ is the actual second-curve-vanishing section, and its leading normal term is $K|_C$ under the same identification. Thus a pure normal quadratic means that the restriction of $K$ is nilpotent along $C$; it does not mean that $K$ is globally nilpotent.

## Exact identities for the original nilpotent

The rank-one matrix identity gives, as actual morphisms with the indicated twists,

$$
\boxed{JKJ=u_KJ,\qquad
[J,[J,K]]=-2u_KJ.}
\tag{2}
$$

Every automorphism of $\mathcal E$ has the form $a,1+bJ$ with $a\ne0$. Its effective conjugation action is the one-parameter unipotent group $\exp(tJ)=1+tJ$, and

$$
\exp(tJ)K\exp(-tJ)
=K+t[J,K]-t^2u_KJ.
\tag{3}
$$

Both $\det K$ and $u_K$ are unchanged by (3). In particular this actual automorphism action changes a lift of a source section without changing the source section, its quadratic normal image, or its determinant. It supplies no operation removing a central normal lifting defect.

## A regular endomorphism has a completely determined zero-scheme profile

Write $V=H^3$ and $r=r_1$. Assume the actual quadratic normal map $\mu_1$ is nonzero. Then a general $K\in H^0(\mathcal A(H))$ is a regular section with zero-dimensional zero scheme $Z_K$.

Here is the actual existence argument. The bundle $\mathcal A(H)$ is generated outside the curve base of $H^0(HI_C^2)$ by [elliptic-second-threshold.md](elliptic-second-threshold.md). That base has only finitely many curve components by section atomicity. On any other curve, the sections $hJ$, $h\in H^0(H)$, are nonzero generically because $s$ is nonzero off $C$ and the complete base of $H$ is finite. On $C$ itself, $\mu_1\ne0$ supplies a section nonzero generically. Thus a general section has no positive-dimensional zero component, including on the finitely many base curves. On the generated open set the expected codimension is three. The positive top Chern number below excludes an empty zero scheme. On the smooth threefold, an isolated zero scheme of a rank-three bundle section is a regular local complete intersection.

Since $c_2(\mathcal A)=4[C]$ and $c_1(\mathcal A)=c_3(\mathcal A)=0$,

$$
\boxed{\ell(Z_K)=c_3(\mathcal A(H))=V+4.}
\tag{4}
$$

Reducedness of this finite scheme has not been asserted. It is reduced at every transverse zero of the actual section.

Regularity also implies $u_K\ne0$: if (1) were zero, $K$ would be in the image of multiplication by $s$, and hence vanish on the whole curve $C$.

**Theorem.** For any such regular $K$, the actual complete restriction to $Z_K$ has the profile

$$
\boxed{
\begin{aligned}
H^0(I_{Z_K}H)&=\mathbf C,u_K,\\
h^1(I_{Z_K}H)&=V-r+5,\\
h^1(I_{Z_K}(2H))&=r-1,\\
h^1(I_{Z_K}(3H))&=1,\\
H^1(I_{Z_K}(nH))&=0\qquad(n\ge4).
\end{aligned}}
\tag{5}
$$

In particular, the actual $H$-member $\operatorname{div}(u_K)$ is the unique complete degree-one member containing the full zero scheme.

**Proof.** The trace pairing and determinant orientation identify $\mathcal A^*=\mathcal A$ and $\bigwedge^2\mathcal A^*=\mathcal A$. The actual Koszul resolution of $Z_K$, twisted by $nH$, is

$$
0\to\mathcal O_X((n-3)H)
\to\mathcal A((n-2)H)
\to\mathcal A((n-1)H)
\to I_{Z_K}(nH)\to0.
\tag{6}
$$

At $n=1$, all negative-twist section spaces in its first two terms vanish, and intermediate cohomology vanishes. Thus $H^0(I_{Z_K}H)$ is the one-dimensional image of $H^0(\mathcal A)$, namely $u_K$ by the final trace pairing. Nef-big vanishing and (4) then give its first cohomology in (5).

At $n=2$, let $B$ be the cokernel of $\mathcal O(-H)\to\mathcal A$ in (6). Its only potentially relevant higher map is

$$
H^3(\mathcal O(-H))\longrightarrow H^3(\mathcal A).
$$

By Serre duality this is dual to $H^0(\mathcal A)\to H^0(H)$ sending $J$ to $u_K$. It has rank one. Hence $h^2(B)=r-1$ and $H^1(B)=H^3(B)=0$. The second short exact sequence in (6) gives $h^1(I_{Z_K}(2H))=r-1$ and

$$
h^0(I_{Z_K}(2H))=h^0(\mathcal A(H))-1=3r-5.
$$

At $n=3$, the corresponding first cokernel has second cohomology $H^3(\mathcal O_X)\simeq\mathbf C$, because the other two bundle twists are positive. This gives the defect one. For $n\ge4$, all the terms before the ideal in (6) are positive twists with no higher cohomology, proving the last assertion. $\square$

The restriction ranks in degrees $0,1,2,3,4,\ldots$ are therefore

$$
1,\quad r-1,\quad V-r+5,\quad V+3,\quad V+4,\ldots.
\tag{7}
$$

Its graded coordinate quotient over the complete source ring has Hilbert series

$$
\boxed{
\operatorname{Hilb}_{R/I_{Z_K}}(t)
=\frac{1+(r-2)t+(V-2r+6)t^2+(r-2)t^3+t^4}{1-t}.
}
\tag{8}
$$

This is a complete-source-ring statement, not a claim that the possibly based $H$ embeds $Z_K$ into an ordinary projective space.

If $H$ is ample, the same actual Koszul resolution gives an additional algebraic statement. The complete section modules of $\mathcal A$ are maximal Cohen–Macaulay over the Gorenstein section ring $R$. Taking sections of (6) in all twists gives a length-three resolution by such modules. Depth gives that $R/I_{Z_K}$ is Cohen–Macaulay of dimension one, and dualizing that self-dual resolution gives

$$
\operatorname{Ext}^3_R(R/I_{Z_K},R)\simeq(R/I_{Z_K})(3).
$$

Thus this coordinate quotient is Gorenstein. The assertion uses the full module resolution, not only the symmetric numerator in (8).

## Determinant fibres are precisely the local unipotent orbit

Consider the actual polynomial map

$$
\mathfrak d:H^0(\mathcal A(H))\longrightarrow H^0(2H),\qquad
K\longmapsto-\det K.
$$

Its differential at a regular $K$ is the trace pairing with $K$, up to a fixed nonzero scalar. The degree-two Koszul sequence above identifies its image and kernel exactly:

$$
\boxed{
\operatorname{im}(d\mathfrak d_K)=H^0(I_{Z_K}(2H)),\qquad
\ker(d\mathfrak d_K)=\mathbf C[J,K].}
\tag{9}
$$

Indeed the middle Koszul map is the cross product on the rank-three adjoint representation, equivalently the commutator. Its only degree-zero global input is $J$, and $H^1(B)=0$ makes the following trace map surjective onto the displayed ideal section space. Since $u_K\ne0$, the commutator is nonzero.

Regular sections form an open set, and the rank in (9) is constant there. The local analytic determinant fibre is consequently a smooth curve. The actual unipotent conjugation orbit (3) lies in that fibre and has its full tangent line, so it is the whole fibre germ through $K$. Thus keeping the spectral determinant fixed supplies only this gauge orbit locally; by (3), it also keeps the source section $u_K$ fixed.

This is an exact global restriction on a proposed isospectral repair of the normal pencil. It is not a first integral defining a new fibration of $X$.

## A split spectral polynomial is excluded off the trace kernel in Picard rank one

Assume $\rho(X)=1$ and that $H$ is the actual positive integral minimum. Its numerical class is primitive, as explained in [elliptic-nilpotent-eigenline.md](elliptic-nilpotent-eigenline.md).

**Theorem.** For an actual $K\in H^0(\mathcal A(H))$,

$$
\boxed{-\det K\text{ is a square rational section of }2H
\quad\Longleftrightarrow\quad u_K=0.}
\tag{10}
$$

A square rational root is automatically a global section of $H$, by normality of $X$.

**Proof.** First suppose $-\det K=h^2$ with $h\ne0$. Saturate the two generic eigenlines in $\mathcal E$ to line bundles $L_+,L_-$. Semistability of $\mathcal E$ gives numerical classes $-aH,-bH$ with integers $a,b\ge0$.

Their wedge has an effective zero divisor $D$ of numerical class $(a+b)H$, and

$$
D\le\operatorname{div}(h).
\tag{11}
$$

To prove this coefficientwise, work over a codimension-one DVR after trivializing $H$. Both eigenvectors are primitive because the eigenlines are saturated. The quotient of the rank-two lattice by their sum is therefore cyclic. It is killed by $2h$: for every vector $v$, $(K+h)v$ belongs to the positive eigenline and $(K-h)v$ to the negative one. Its length is at most the valuation of $h$, proving (11).

Primitivity now gives $a+b\le1$, so one eigenline is numerically trivial. A nontrivial numerically trivial line bundle cannot map into $\mathcal E$: twisting the Serre sequence would give a section of a nontrivial numerically trivial line bundle, which is impossible. Hence this eigenline is the original copy of $\mathcal O_X$, generated by the unique section $s$. It follows that $Ks=\pm hs$ and $u_K=q(Ks)=0$.

If the square is zero, the actual nilpotent factorization in [elliptic-nilpotent-eigenline.md](elliptic-nilpotent-eigenline.md) gives $K\in H^0(H)J$ in this Picard-one sector, again with $u_K=0$.

Conversely, if $u_K=0$, the Serre sequence makes $Ks=hs$ for an actual $h\in H^0(H)$. On the generic rank-two fibre, trace-freeness makes the other eigenvalue $-h$. Thus $-\det K=h^2$ globally. $\square$

Consequently every lift of a nonzero actual second-vanishing section $u\in H^0(HI_C^2)$ has a nonsplit quadratic spectral field extension in this sector. This remains true when its quadratic normal term is pure, or even when that term vanishes. It is stronger than excluding globally nilpotent lifts, but does not make the normal lifting map surjective.

## The actual spectral companion

Let $K$ be regular and satisfy the Picard-one hypotheses of (10). In the quotient convention on $\mathbf P(\mathcal E)$, let $\xi=\mathcal O(1)$. The eigenline equation of $K$ is an actual divisor

$$
\mathscr Y_K\in|2\xi+H|.
\tag{12}
$$

Its projection has the integral quadratic spectral cover

$$
Y_K=\operatorname{Spec}_X\bigl(\mathcal O_X\oplus\mathcal O_X(-H)\bigr),
\qquad w^2=-\det K,
$$

as its finite model. Nonsquareness gives the integral generic field, and regularity prevents a vertical prime component in (12), so $\mathscr Y_K$ is integral. It is a Cartier hypersurface in the smooth projective bundle. Adjunction gives

$$
\omega_{\mathscr Y_K}=\pi^*\mathcal O_X(H)|_{\mathscr Y_K},
\qquad K_{\mathscr Y_K}^3=2V.
\tag{13}
$$

Over a scalar-zero point of $K$, the projection has a whole projective-line fibre; elsewhere it agrees with the finite spectral cover. At a transverse zero, local coordinates for the three trace-free matrix entries make the spectral equation an ordinary double point, and (12) is its projective small resolution. Equation (4) counts the zero scheme with multiplicity; it does not assert that every zero is transverse or that no other spectral singularity occurs.

The original Serre section cuts out $\operatorname{Bl}_C X$ as the divisor $\xi$ in $\mathbf P(\mathcal E)$, with $\xi|_{\operatorname{Bl}_C X}=-E_C$. Its intersection with (12) is exactly the actual second-subtraction member determined by $u_K$:

$$
\mathscr Y_K\cap\operatorname{Bl}_C X
\in|\pi^*H-2E_C|.
\tag{14}
$$

This supplies a global spectral setting for that surface, retaining its actual section and its determinant. The companion has positive canonical class (13), rather than trivial canonical class. Neither its existence nor its nodal fibres provide a new CY source or remove the original polarization parameter.

## The global nilpotent alternative and the remaining defect

Outside Picard rank one, [elliptic-nilpotent-eigenline.md](elliptic-nilpotent-eigenline.md) gives a concrete alternative if a nonoriginal globally nilpotent lift exists:

$$
H\sim2A+B,\qquad A>0,\ B\ge0,\qquad AC=0,\ BC=1,
$$

with $A$ rigid. If the restriction of the lift to $C$ is nonzero, its actual divisor is smooth along $C$, with $C_A^2=0$ and the specified torsion normal lines. Such a surface could be the input to a separate global surface operation, but its global smoothness, fibration, or contractibility has not been proved.

The determinant and nilpotent calculations distinguish three genuinely different conditions: a pure normal quadratic, a globally nilpotent endomorphism, and a split global spectral polynomial. The first does not imply either of the latter two. In particular, the remaining central $\mu_1$ defect and the degenerate pure-generator possibility from [elliptic-positive-lifting.md](elliptic-positive-lifting.md) are not eliminated by the identities above. The new data constrain actual global sections and their deformation, while the required new source trace remains open.
