# Low tangent image and the remaining normal-degree budget

Date: 2026-10-28. Status: exploratory deduction, awaiting independent review. The quantitative source-curve input is [kernel-curve-quotient.md](kernel-curve-quotient.md), used here in its \(b\ge2\) range. No deformation persistence or unrestricted type-III bound is assumed.

## Scope and result

The [componentwise tangent theorem](source-excess-fiber.md) already bounds noncommon point objects when every reduced component of the full divisorial fiber has a two-dimensional tangent image, including multiplicities and arbitrary residual curves. This note treats a complementary case with explicit hypotheses: the full divisorial fiber \(S\subset Y\) is smooth and integral, the residual curve is empty, and \(b\ge2\).

At the actual source point \(x\), write

\[
0\longrightarrow T\longrightarrow M_x\longrightarrow Q\longrightarrow0,
\qquad Q=\mathcal O_Y(-S),
\qquad T=\omega_S\otimes\lambda^{-1},
\tag{L1}
\]

where \(\lambda=s_x^*\omega_{\mathcal Z/Y}\) is nef. Put \(\mathcal A=T^{-1}=\lambda\otimes\omega_S^{-1}\). The actual source gradients define \(V\subset H^0(S,\mathcal A)\), of dimension at most three.

**Result.** The space \(V\) is nonzero and its rational map has positive-dimensional image. Every nonzero directional section gives an actual flat-limit curve \(A\in|\mathcal A|\) with

\[
[A]=\gamma,
\qquad H A=d\le K,
\qquad\chi(\mathcal O_A)=-b,
\qquad\lambda A=2b.
\tag{L2}
\]

All the following cases have bounded support degree in the original \((Y,H)\) frame:

* \(A^2>0\), including a tangent pencil with positive total self-intersection;
* \(p_g(S)=0\), with no rigidity-under-deformation assumption;
* the two-dimensional extension-space case \(\dim\operatorname{Ext}^1_Y(Q,T)=2\);
* \(A^2=0\).

Any remaining unbounded sequence in this smooth residual-free sector must have

\[
\boxed{\quad
S\text{ movable},\quad
\dim\operatorname{Ext}^1_Y(Q,T)=1,\quad
A^2<0.
\quad}
\tag{L3}
\]

Its tangent system has a nonzero fixed curve divisor \(F\). The embedded schemes \(F\) and its moving complement are bounded, and \(\lambda^{\otimes2}|_F\simeq\mathcal O_F\), including the fixed multiplicities. The missing datum is the negative degree of the normal line \(\mathcal O_F(F)\) inside \(N_{F/Y}\).

## A movable divisor satisfies the shared-curve degree estimate

The multiplicity-propagation proof of [the curve-quotient theorem](kernel-curve-quotient.md) gives

\[
\operatorname{vol}(D)\le8(D\gamma)^3
\tag{L4}
\]

for every big rational divisor \(D\) with \(D\gamma\ge0\). Nefness is unnecessary in that part of the proof: the volume asymptotic supplies the required high-order point jet, and the propagation lemma only uses the degree of its line bundle on the smooth moving curves.

If a Cartier divisor \(S\) has a multiple with no fixed divisor, resolve its linear system as \(\pi^*(mS)=P+E\), where \(P\) is free and \(E\) is effective and exceptional over codimension at least two. For \(t>0\),

\[
\begin{aligned}
\operatorname{vol}(H+tS)
&\ge\left(\pi^*H+\frac{t}{m}P\right)^3\\
&\ge3tH^2S.
\end{aligned}
\tag{L5}
\]

The second inequality uses nefness of \(\pi^*H,P\) and \((\pi^*H)^2E=0\). Combining (L4)–(L5), then taking \(t=d/(2S\gamma)\), gives

\[
\boxed{\qquad H^2S\le18d^2(S\gamma).\qquad}
\tag{L6}
\]

The zero-degree case follows by letting \(t\to\infty\). This argument and its closed-movable-cone extension are recorded in [source-pencil-movability.md](source-pencil-movability.md). It uses neither a flop sequence nor a simultaneous deformation of the divisor.

## The actual tangent system cannot be constant

Since the residual curve is empty, the conormal sequence on \(S\) is

\[
0\to T\to E\xrightarrow{\gamma_S}\mathcal O_S(-S)\to0.
\tag{L7}
\]

The directional section is the restriction to \(T\) of a source gradient \(E\to\mathcal O_S\). If every directional section vanished, the entire gradient would factor through the rank-one quotient in (L7). Thus \(x\) would be a node of every original curve over \(S\). The nondegenerate node Hessian would give \(\lambda^{\otimes2}\simeq\mathcal O_S\).

But even before choosing a section of \(\mathcal A\), the Euler characteristic of (L1), surface duality, and \(K_Y=0\) give

\[
b=\chi(\lambda)-\chi(\mathcal O_S)
=\frac12(\lambda^2-K_S\lambda).
\tag{L8}
\]

A torsion \(\lambda\) contradicts \(b>0\). Therefore \(V\ne0\), and the actual tangent-limit construction supplies (L2).

If \(V\) had one-dimensional span, its full divisor \(A\) would be fixed. At every point of its full zero scheme the source gradient has rank one, because (L7) is a quotient by a line bundle. The node Hessian gives \(\lambda^{\otimes2}|_A\simeq\mathcal O_A\), contradicting \(\lambda A=2b\). Hence \(\dim V\ge2\), and the image is a curve or a surface. In particular there is no first-order-zero or constant-tangent alternative in this integral residual-free sector.

## The complete system has at least two sections

Write

\[
s=h^0(S,\mathcal O_S(A)),\qquad
r=\dim\operatorname{Ext}^1_Y(Q,T).
\tag{L9}
\]

The preceding argument already gives \(s\ge\dim V\ge2\). There is also a categorical interpretation useful for variants: the [extension-rigidity theorem](source-pencil-completion.md) gives \(1\le r\le2\), and the exact sequence (L1) gives

\[
\dim\operatorname{Ext}^i_Y(M_x,Q)
=(1,s,r-1,0),\qquad i=0,1,2,3.
\tag{L10}
\]

The map \(\operatorname{Ext}^2(T,Q)\to\operatorname{Ext}^3(Q,Q)\) is nonzero by the Serre pairing with the actual extension class, which gives the last two entries. For \(B=\Theta^{-1}(Q)\), a local minimal free complex near \(x\) therefore begins with \(\mathcal O\to\mathcal O^s\). Its column vanishes exactly where \(\operatorname{Hom}(A_z,Q)\ne0\). For ordinary points this Hom is \(H^0(Y,\mathcal O_Y(-S))=0\), so that zero locus is contained in \(\Sigma\), of dimension at most one. A single nonunit entry would instead cut out a divisor. This independently excludes \(s=1\).

Simplicity and nonsplitting also give \(h^2(\mathcal O_S(A))=0\) and \(h^1(\mathcal O_S(A))=r\). Surface Riemann–Roch and (L2) yield the exact identity

\[
\boxed{\qquad
\chi(\mathcal O_S)=b+s-r-A^2.
\qquad}
\tag{L11}
\]

## The closed branch

If \(A^2>0\), surface Hodge index immediately gives

\[
H^2S\le\frac{(HA)^2}{A^2}\le d^2.
\tag{L12}
\]

This does not require that the actual tangent image be a surface. The positive total square is sufficient even when the chosen tangent subsystem is composed with a pencil.

If \(p_g(S)=0\), then \(\chi(\mathcal O_S)=1-q(S)\le1\). Equation (L11), \(s\ge2\), and \(r\le2\) give

\[
A^2\ge b-1\ge1.
\tag{L13}
\]

Thus this case is already covered by (L12), with the sharper denominator \(b-1\). The argument uses an actual cohomology value of \(S\), not persistence of \(S\) in a deformation family.

Suppose \(r=2\). The extension-family theorem gives a rational source curve \(\Gamma\) whose points have the same torsion support \(S\), and \(\Gamma\subset C_y\) for every \(y\in S\). Move to a general point of this source curve. At a general parameter in \(S\), the original curve is smooth there and its tangent line is the fixed tangent line of \(\Gamma\). Hence all gradient minors on \(S\) are constant multiples of one section of \(\lambda\). Its zero divisor lies in the node-at-that-point locus, where \(\lambda\) has degree zero. Therefore

\[
\lambda^2=0,\qquad K_S\lambda=-\lambda A=-2b<0.
\tag{L14}
\]

The line \(\lambda\) is unchanged in the extension family because \(T\) and \(S\) are fixed. A nef class cannot pair negatively with a pseudo-effective canonical divisor. Thus the smooth projective surface \(S\) is ruled, by the surface classification, and in particular \(p_g(S)=0\). The \(r=2\) case is therefore also bounded by (L12)–(L13).

It remains to consider \(p_g(S)>0\), necessarily with \(r=1\). The divisor exact sequence and \(H^1(Y,\mathcal O_Y)=0\) give

\[
h^0(Y,\mathcal O_Y(S))=1+p_g(S)>1.
\tag{L15}
\]

Because \(S\) itself is prime, a fixed divisorial component of \(|S|\) would have to be all of \(S\), leaving only one section. Hence \(|S|\) has no fixed divisor: \(S\) is movable on the original \(Y\).

For any \(A\) in (L2),

\[
S\gamma=K_SA=\lambda A-A^2=2b-A^2.
\tag{L16}
\]

If \(A^2=0\), applying (L6) gives

\[
\boxed{\qquad H^2S\le36bd^2\le36bK^2.\qquad}
\tag{L17}
\]

No base-point-freeness or absence of fixed curves is needed in this square-zero case. These arguments prove (L3). Once \(H^2S\) is bounded, [the support-degree criterion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) bounds the complete point sheaf.

## The fixed curve is bounded; its normal direction is not yet bounded

Assume the remaining case (L3). Write the full fixed divisor of the actual tangent system as \(F\), with every multiplicity retained, and write a general member as

\[
A=M+F,
\tag{L18}
\]

where \(|M|\) has no fixed curve component. Since \(A^2<0\), the divisor \(F\) is nonzero: a linear system without fixed curves has nonnegative self-intersection.

On the full scheme \(F\), every directional section vanishes. The source gradient consequently factors through (L7)'s line quotient and has rank exactly one there. The node Hessian is nondegenerate after reduction and hence over this nilpotent scheme as well. It gives

\[
\lambda^{\otimes2}|_F\simeq\mathcal O_F,
\qquad \lambda F=0.
\tag{L19}
\]

The surface has \(p_g>0\), so it is not ruled and \(K_S\) is pseudo-effective. Therefore

\[
\lambda^2=\lambda K_S+\lambda A\ge2b>0.
\tag{L20}
\]

Hodge index now gives \(F^2<0\). Adjunction on the full Cartier curve \(F\) also gives

\[
\boxed{\qquad
M F=2-2p_a(F)=2\chi(\mathcal O_F).
\qquad}
\tag{L21}
\]

The curves \(M,F\) have no common component, and their scheme intersection in the smooth \(S\) is finite. The projective Bézout inequality gives

\[
0\le MF\le(HM)(HF)\le d^2.
\tag{L22}
\]

One may see this directly by choosing a general linear projection to \(\mathbf P^2\) that is étale on \(S\) at the finitely many intersection points. The local intersection lengths are preserved and are bounded by the degree product of the two plane-image curves. The same argument includes their prescribed Cartier multiplicities.

Equations (L21)–(L22) bound the Hilbert polynomial of \(F\). Since the union sequence gives

\[
\chi(\mathcal O_M)=-b+\frac12MF,
\tag{L23}
\]

the moving curves are bounded as embedded schemes as well. Also \(0\le M^2\le(HM)^2\le d^2\), by applying Bézout to two general moving members. Thus

\[
A^2=M^2+2MF+F^2
\tag{L24}
\]

can escape to negative infinity only through \(F^2\).

The missing quantity has a concrete normal-bundle meaning. Since \(F\) is Cartier on the smooth \(S\),

\[
0\longrightarrow\mathcal O_F(F)
\longrightarrow N_{F/Y}
\longrightarrow\mathcal O_F(S)\longrightarrow0.
\tag{L25}
\]

The embedded curves \(F\), hence their rank-two normal bundles, belong to bounded families. Nevertheless an unbounded negative-degree subline can have a compensating positive-degree quotient in a fixed rank-two bundle. The retained identities are

\[
\deg\mathcal O_F(F)=F^2,
\qquad S F=-MF-F^2,
\qquad
\mathcal O_F(S+A)=\lambda|_F
\text{ is two-torsion}.
\tag{L26}
\]

Thus a bounded embedded curve alone does not finish the argument. A uniform lower bound \(F^2\ge-B\), using the actual normal sequence and node Hessian, would give

\[
S\gamma\le2b+B,
\qquad H^2S\le18K^2(2b+B),
\tag{L27}
\]

and close this smooth residual-free remainder. Whether higher-order source arcs supply that lower bound remains open.

## Boundary of the conclusion

The result closes the smooth square-zero branch and the actual two-dimensional extension-space branch, and turns the remaining negative-square branch into a bounded-curve normal-degree problem. It does not assert that the original source-variable node Hessian is automatically a nondegenerate Hessian of the discriminant in parameter-normal directions; identifying those two quadratic forms without proof would remove precisely the remaining issue.

Low-image components of singular, reducible, nonreduced, or residual-bearing divisorial fibers still require their own general normal-sequence mechanism. Their two-dimensional-image components remain covered by the full excess-fiber theorem. The common-point objects are bounded by the shared-curve theorem in the present \(b\ge2\) range. No unrestricted kernel-existence or universal deformation-finiteness result follows.
