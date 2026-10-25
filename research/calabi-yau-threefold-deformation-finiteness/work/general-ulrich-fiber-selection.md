# Linear fibers of the anti-invariant map

Date: 2026-10-25. Status: a global fiber theorem for every symplectic degree-two complete primitive map, with a uniform genus-one source consequence in the positive-genus fixed-locus branch. A secondary result controls a surface image of the determinant subsystem. These deductions await independent review. Primitive volume remains unbounded by the present argument.

Continuation: [anti-fiber Hilbert geometry](general-antifiber-hilbert-selection.md) decomposes the full fiber Hilbert scheme into isolated Artinian points and smooth projective curve components. Moving components give entire embedded \(\mathbb P^1\)-bundles and force \(d+c\le16\) in the persistent all-elliptic branch. Zero-dimensional scheme fibers have length at most four, while isolated Hilbert width is a separate uncontrolled quantity. Isolated count, global smoothing and the determinant subsystem's base locus remain unresolved; no primitive-volume bound follows.

## Scope and actual linear presentation

Let \(X\) be a smooth strict projective Calabi–Yau threefold of Picard number one, and let \(H\) generate its free numerical Picard group. Assume that \(H\) is ample and free and that its complete map has degree two with symplectic deck involution \(\sigma\). Write

\[
d=H^3=2a,\qquad
c=c_2(X)H,\qquad
s=h^0(X,H)=\frac d6+\frac c{12},
\qquad s\ge5.
\tag{1}
\]

Let

\[
f:X\longrightarrow Y=X/\sigma,\qquad
j:Y\longrightarrow V_H\subset\mathbb P^{s-1}
\tag{2}
\]

be the quotient and the normalization of the complete projective image. Thus \(j\) is finite, \(H=f^*A\), and \(A=j^*\mathcal O_{V_H}(1)\). The image \(V_H\) need not be normal.

Write

\[
f_*\mathcal O_X=\mathcal O_Y\oplus\mathcal M
\tag{3}
\]

for the invariant and anti-invariant summands. The established [quasi-étale anti-module calculation](general-quasietale-deficit.md#ulrich-sheaf-from-the-cover) gives the Ulrich sheaf

\[
\mathcal F=j_*(\mathcal M(2A))
\quad\text{on }\mathbb P^{s-1},\qquad
U=H^0(\mathcal F)=H^0(X,2H)^-,
\qquad \dim U=a.
\tag{4}
\]

In particular, with \(r=s-4\), it has a linear presentation

\[
\mathcal O_{\mathbb P^{s-1}}(-1)^{\oplus ar}
\longrightarrow
\mathcal O_{\mathbb P^{s-1}}^{\oplus a}
\longrightarrow\mathcal F
\longrightarrow0.
\tag{5}
\]

The new argument uses this actual multiplication presentation and the primitivity of \(H\).

The fixed locus consists of disjoint smooth curves \(C_i\). Let

\[
b:\widetilde X=\operatorname{Bl}_{\coprod C_i}X\longrightarrow X,
\qquad
p:\widetilde X\longrightarrow Z,
\qquad
q:Z\longrightarrow Y
\tag{6}
\]

be the blow-up, its finite double quotient and the crepant resolution of the transversal \(A_1\)-curve singularities. If \(E_i\subset Z\) are the exceptional ruled surfaces and \(F_i\subset\widetilde X\) their reduced inverse images, then

\[
2B=\sum_iE_i,\qquad
L=q^*A,\qquad
p^*L=b^*H,\qquad
p^*B=\sum_iF_i.
\tag{7}
\]

The anti-invariant system on \(Z\) has line bundle

\[
N=2L-B.
\tag{8}
\]

The fiber theorem below does not require an initially selected elliptic source curve, semistability of its normal bundle, or any restriction on the genera of the fixed curves.

## The complete image contains no plane

**Lemma.** The complete image \(V_H\) contains no projective plane.

**Proof.** Suppose \(\Pi\simeq\mathbb P^2\subset V_H\). Since the complete map \(X\to V_H\) is finite, its inverse image has a prime divisor \(D\) dominating \(\Pi\). The space of ambient hyperplanes containing \(\Pi\) has dimension \(s-3\ge2\). Their pullbacks give at least two independent sections of \(H\) whose divisors contain \(D\).

Every divisor in \(|H|\) is integral. Indeed, each of its prime components has a positive integral multiple of the primitive numerical class \(H\), and the total multiple is one. Thus both pulled-back divisors equal \(D\). Their sections are proportional, a contradiction. \(\square\)

This argument uses actual prime divisors on the smooth source. It is unaffected by nonnormality of \(V_H\).

## Projectivization across a finite map

We use projectivization in the convention parametrizing one-dimensional quotients.

**Lemma.** For a finite morphism \(g:T\to S\) and a coherent sheaf \(\mathcal G\) on \(T\), the natural morphism

\[
\mathbb P_T(\mathcal G)
\longrightarrow
\mathbb P_S(g_*\mathcal G)
\tag{9}
\]

is a closed immersion.

**Proof.** Work over a finite ring map \(R\to A\), with an \(A\)-module \(M\). The map is induced by

\[
\operatorname{Sym}_R M\longrightarrow\operatorname{Sym}_A M.
\]

On a projective chart \(m\ne0\), every element \(a\in A\) in the target degree-zero ring is the image of the ratio

\[
a=\frac{am}{m},
\tag{10}
\]

and all the remaining generators are ratios \(m'/m\). Thus the chart ring map is surjective. These charts cover the projectivization, proving (9). \(\square\)

The assertion includes the full coherent projectivization. No choice of a principal component or passage to its normalization is required.

## The anti-module projectivizes to the crepant resolution

**Lemma.** There is an isomorphism

\[
\mathbb P_Y(\mathcal M)\simeq Z.
\tag{11}
\]

After twisting by \(2A\), its tautological line bundle is \(N\).

**Proof.** Away from the fixed curves, \(\mathcal M\) is an invertible sheaf, so its projectivization is \(Y\). Near a fixed curve, the local quotient is

\[
Y_{\mathrm{loc}}
=\{uv=w^2\}\times C_i.
\tag{12}
\]

The anti-invariant module has generators \(p_0,p_1\) and relations

\[
u p_1=w p_0,\qquad
w p_1=v p_0.
\tag{13}
\]

On the chart \(p_0\ne0\), set \(t=p_1/p_0\). Equations (13) become

\[
w=ut,\qquad v=ut^2.
\tag{14}
\]

This is the smooth standard chart of the minimal \(A_1\)-resolution, with the analogous chart covering the other half of the exceptional \(\mathbb P^1\). It proves (11), including its scheme structure.

Pulling back the tautological quotient to \(\widetilde X\) removes the first-order vanishing of anti-invariant functions along the fixed exceptional divisors. Thus

\[
p^*\mathcal O_{\mathbb P_Y(\mathcal M)}(1)
=\mathcal O_{\widetilde X}\Bigl(-\sum_iF_i\Bigr)
=p^*\mathcal O_Z(-B).
\]

After twisting by \(2A\), this gives \(N=2L-B\), with the half-branch line bundle fixed by the double cover. \(\square\)

Combining (9) and (11) gives the actual closed immersion

\[
\boxed{
Z=\mathbb P_Y(\mathcal M(2A))
\hookrightarrow
\mathbb P_{V_H}(\mathcal F).
}
\tag{15}
\]

## Every positive-dimensional fiber is a reduced line

The presentation (5) realizes \(\mathbb P(\mathcal F)\) as a closed subscheme of

\[
\mathbb P^{s-1}\times\mathbb P(U^*).
\tag{16}
\]

Its equations are bilinear: linear in the complete-\(H\) coordinates and linear in the anti-section coordinates.

Fix \([\alpha]\in\mathbb P(U^*)\). Substituting \(\alpha\) makes the equations linear in the first factor. Thus every nonempty scheme fiber of

\[
\mathbb P(\mathcal F)\longrightarrow\mathbb P(U^*)
\tag{17}
\]

is a reduced projective linear space contained in \(V_H\). The no-plane lemma makes it a point or a line.

**Theorem.** Every positive-dimensional scheme fiber of the morphism defined by the full anti-invariant system,

\[
\varphi_N:Z\longrightarrow\mathbb P(U^*),
\]

is one reduced \(\mathbb P^1\). For that curve \(C\),

\[
\boxed{
C\simeq\mathbb P^1,\qquad L.C=1.
}
\tag{18}
\]

**Proof.** The closed immersion (15) identifies each scheme fiber of \(\varphi_N\) with a closed subscheme of the corresponding point or line in (17). A positive-dimensional closed subscheme of an integral reduced line must be the whole line: its ideal sheaf vanishes generically, hence vanishes everywhere as a subsheaf of the torsion-free sheaf \(\mathcal O_{\mathbb P^1}\).

Consequently the fiber contains neither multiple components, an additional isolated component, nor a thickening. Its first projection is an isomorphism to the actual complete-\(H\) line. Since \(L\) is the pullback of the first-factor hyperplane class, \(L.C=1\). \(\square\)

This controls every positive fiber of one concrete global map. It does not merely select one curve class on a nef boundary.

The theorem by itself does not identify the target singularity as an ordinary double point. For example, the local small resolution of

\[
xy=z^2-t^{2k},\qquad k\ge2,
\tag{19}
\]

given by \(xv=(z-t^k)u\), \((z+t^k)v=yu\), has a reduced exceptional \(\mathbb P^1\). On the chart \(u=1\), with \(\tau=v/u\), it is smooth with coordinates \(x,t,\tau\) and

\[
z=x\tau+t^k,\qquad
y=x\tau^2+2t^k\tau.
\]

The scheme fiber over the singular point has ideal \((x,t)\), hence is reduced. The target is not an ordinary double point when \(k\ge2\). No realization of this local example by the global Ulrich system is being asserted.

## A uniform source curve for every positive fiber

Assume now that every fixed curve \(C_i\) has positive genus. Let \(C\) be any positive-dimensional fiber in (18).

It cannot be contained in an exceptional surface \(E_i\). Indeed, every morphism \(\mathbb P^1\to C_i\) is constant, whereas a curve in a ruling fiber would have \(L.C=0\). Moreover \(N.C=0\), so

\[
B.C=2.
\tag{20}
\]

The inverse image \(D=p^{-1}(C)\) is a finite flat quadratic cover of \(C\), with

\[
p_*\mathcal O_D
=\mathcal O_C\oplus\mathcal O_C(-2).
\tag{21}
\]

In particular,

\[
p_a(D)=1,\qquad b^*H.D=2.
\tag{22}
\]

Because \(C\) is not contained in the branch divisor, the quartic branch section is not identically zero. Thus \(D\) is generically reduced. It is CM, hence reduced everywhere. It may be singular or reducible.

No component of \(D\) is exceptional for \(b\). The restriction \(b|_D\) is therefore proper and quasi-finite, hence finite, and it is generically an isomorphism on each component. Let \(\Gamma\subset X\) be its scheme image. This is a reduced pure curve, hence CM, with \(H.\Gamma=2\). There is an exact sequence

\[
0\longrightarrow\mathcal O_\Gamma
\longrightarrow b_*\mathcal O_D
\longrightarrow Q
\longrightarrow0,
\tag{23}
\]

where \(Q\) has finite support. Consequently

\[
p_a(\Gamma)=1+\operatorname{length}Q.
\tag{24}
\]

The accepted [degree-two source theorem](general-degree-two-source-selection.md) makes \(\Gamma\) lci and gives \(d\le48\) if its genus exceeds one. Thus:

**Corollary.** If all fixed curves have positive genus and \(d>48\), then every positive-dimensional anti-invariant fiber has an actual source lift satisfying

\[
\boxed{
D\xrightarrow{\ \sim\ }\Gamma\subset X,\qquad
H.\Gamma=2,\qquad p_a(\Gamma)=1.
}
\tag{25}
\]

The conclusion includes reduced singular and reducible genus-one curves. Smooth ellipticity is not asserted.

For rational fixed centers, the main fiber theorem remains valid. The source argument needs an additional case if the fiber is contained in a branch exceptional surface.

## A separate bound for a surface determinant image

Return to an actual smooth elliptic curve \(\Gamma\) and the determinant subsystem from [global pencil variation](general-elliptic-pencil-variation.md):

\[
\lambda:\bigwedge^2V\longrightarrow U,\qquad
\dim V=s-2,\qquad
W=\operatorname{im}\lambda,\qquad
w=\dim W\ge2s-7.
\tag{26}
\]

The full anti-invariant map above and the rational map defined by \(W\) are different maps. The following argument concerns the latter.

**Lemma.** If \(s\ge8\), the system \(W\subset H^0(X,2H)\) has no fixed divisor.

**Proof.** A fixed divisor has numerical class \(kH\), with \(k\ge1\). Its removal leaves a system with at most \(s\) sections when \(k=1\): the remaining line bundle is a numerically trivial twist of \(H\), so Kodaira vanishing and Riemann–Roch give \(h^0=s\). When \(k=2\), at most one section remains; \(k>2\) is impossible. But \(w\ge2s-7>s\). \(\square\)

Let

\[
\psi_W:X\dashrightarrow\Sigma\subset\mathbb P(W^*)
\tag{27}
\]

be the resulting rational map. Its image cannot be a curve. Indeed, a general hyperplane of a nondegenerate curve \(\Sigma\) has at least \(\deg\Sigma\ge w-1\) points. Pulling back produces at least that many effective fiber divisors on \(X\), each of positive integral numerical \(H\)-class. Their total class is \(2H\), so \(\deg\Sigma\le2\), contradicting \(w\ge4\).

If \(\dim\Sigma=2\), intersect two general wedge divisors. Their moving intersection contains the fiber cycles over the \(\deg\Sigma\) general points cut on \(\Sigma\), and their fixed intersection contributes an effective curve cycle. For an integral component \(C\) of a general fiber, this gives

\[
(\deg\Sigma)\,H.C\le(2H)^2H=4d.
\]

A nondegenerate surface in \(\mathbb P^{w-1}\) has degree at least \(w-2\). Consequently

\[
\boxed{
H.C\le\frac{4d}{\deg\Sigma}
\le\frac{4d}{w-2}
\le\frac{4d}{2s-9}.
}
\tag{28}
\]

One may pass to the Stein factorization on a resolution to obtain a covering family of integral fiber closures. The same estimate applies to each general component before that passage.

Since \(c\ge0\), equation (1) gives \(2s-9\ge d/3-9\). For \(d>351\), the final quotient in (28) is strictly smaller than thirteen. The degree is integral, so \(H.C\le12\).

If \(p_a(C)>H.C+1\), curve duality and Riemann–Roch give \(H^0(\omega_C(-H))\ne0\). The accepted stable-reflexive source criterion would imply \(d\le4H.C\le48\), a contradiction. Hence

\[
\boxed{
d>351,\ \dim\Sigma=2
\quad\Longrightarrow\quad
H.C\le12,\qquad p_a(C)\le13
}
\tag{29}
\]

for the covering general fiber curve.

This is a rational fibration by curves of bounded degree and arithmetic genus. Its base locus has not been removed. It therefore does not yet give a genus-one morphism, a fibration on a smooth minimal model, or a deformation to a fibered threefold.

## Remaining requirement

The actual Ulrich presentation now controls all positive fibers of the full anti-invariant map, including their scheme structure and \(L\)-degree. In the positive-genus fixed-locus branch at large volume, every such fiber comes from a degree-two genus-one curve on the original source.

The number and deformation behavior of these fibers remain uncontrolled. Reduced irreducible fibers do not supply a full-support relation for smoothing, nor a uniform singularity-width bound. For the determinant subsystem, the surface-image alternative supplies bounded covering curves but retains a rational-map base locus; its three-dimensional image remains possible.

The deck involution here is symplectic, so it has no divisorial fixed locus. A boundedness theorem obtained from a divisorial fixed-locus quotient and a Fano target does not apply to this quasi-étale branch. The new fiber theorem does not close that remaining volume problem.
