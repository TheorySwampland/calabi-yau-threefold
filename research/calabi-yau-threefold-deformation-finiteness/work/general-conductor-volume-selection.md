# Conductor and primitive-section volume

Date: 2026-10-23. Status: a derived volume theorem from a pencil on the resolution of a general primitive section, valid for every generically finite complete primitive map. The argument permits a nonnormal section and a pencil that does not descend through its conductor. Existence of a uniformly bounded-genus pencil remains unproved, and unrestricted deformation finiteness remains unresolved.

Subsequent update: retaining the moving degree in the mixed-intersection proof gives the [image-pencil bound](general-low-degree-pencil.md) \(a<8b\). Combined with a surface contraction argument it yields \(a\ge2s-28\), bounds map degree at least four, and gives a total base defect at most 84 in degree three. The [nonfree involution theorem](general-primitive-section-pencil.md) gives the sharper defect bound 20 in degree two. The ambient identities below apply to both newly controlled budgets.

Let \(X\) belong to the strict smooth projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X)=1\). Let \(H\) generate its integral numerical divisor lattice and be ample. Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=h^0(X,H).
\tag{1}
\]

Assume that the complete map \(\varphi_H\) has three-dimensional image. Resolve its base ideal on a smooth \(W\):

\[
p:W\longrightarrow X,
\qquad P=p^*H=M+F,
\qquad K_W=E_p\ge0,
\tag{2}
\]

where \(M\) is free, nef and big, while \(F\) and \(E_p\) are effective exceptional divisors. Let \(D'\in|M|\) be a smooth general member, mapping to the general integral slc member \(D\in|H|\). Write \(S\to D\) for its normalization.

## Main volume theorem

**Theorem.** Suppose a smooth resolution of \(S\) admits a connected fibration whose general fiber has genus \(g\). Then its base is \(\mathbb P^1\), \(g\ge2\), and

\[
M^3\le16(g-1)-1.
\tag{3}
\]

Consequently

\[
d\le96(g-1)+12-\frac c2.
\tag{4}
\]

Using the [complete-image degree inequality](general-small-degree-image.md) improves this to

\[
\boxed{d\le72(g-1)+21-\frac c2.}
\tag{5}
\]

The pencil may have base points on \(S\), and its values on the two conductor branches may differ. Neither a smooth member of \(|H|\) nor a bounded absolute base-volume defect is assumed.

The proof combines the ambient intersection identities below with the [stable-kernel inequality](general-primitive-pencil-bound.md#normalization-of-a-singular-section). That inequality is where rank one and numerical primitivity enter.

## Regularity of the resolved section

The resolution preserves the geometric genus of the general section, and has irregularity zero:

\[
p_g(D')=p_g(S)=p_g(D)=s-1,
\qquad q(D')=q(S)=0.
\tag{6}
\]

First, completeness gives

\[
h^0(W,K_W+M)=s.
\tag{7}
\]

Indeed, \(K_W+M=P+E_p-F\). Its sections push forward to sections of \(H\), since a rational section with no pole at any prime divisor of the smooth \(X\) is regular. Conversely, every section of \(H\) vanishes to at least the base order \(F\), so it defines a section of \(P+E_p-F\). This proves (7).

Birational invariance gives \(h^0(K_W)=1\) and \(H^1(K_W)=H^2(\mathcal O_W)^*=0\). Adjunction then proves

\[
p_g(D')=s-1,
\qquad
|K_{D'}|=E_p|_{D'}+|M|_{D'}.
\tag{8}
\]

The moving system in (8) is complete and free: restriction of sections of \(M\) is surjective because \(H^1(\mathcal O_W)=0\). In particular, the complete canonical map on the smooth \(D'\) has the same generic degree as the restriction of \(\varphi_H\) to a general section.

Kawamata–Viehweg vanishing for \(K_W+M\), followed by Serre duality, gives

\[
H^1(W,\mathcal O_W(-M))=
H^2(W,\mathcal O_W(-M))=0.
\]

The divisor sequence therefore identifies \(H^1(D',\mathcal O_{D'})\) with \(H^1(W,\mathcal O_W)=0\). All smooth resolutions of \(S\) have this irregularity, so any connected fibration over a smooth curve has rational base.

There is also a direct normalization argument for geometric genus. Let \(C\subset D\) be the conductor downstairs and \(B\subset S\) its inverse-image conductor. These schemes are reduced; see [Franciosi–Pardini–Rollenske, §3.1.1](https://arxiv.org/html/1403.2159#S3.SS1.SSS1). Bertini puts \(C\) inside the base locus of \(|H|\). The map

\[
H^0(X,H)\longrightarrow H^0(D,\omega_D)
\]

is surjective, and every restricted section vanishes along \(C\). Finite duality for the Gorenstein \(D\) gives

\[
\nu_*\omega_S
=\mathcal H om_D(\nu_*\mathcal O_S,\omega_D)
=\mathcal I_C\otimes\omega_D.
\tag{9}
\]

Thus \(p_g(S)=p_g(D)=s-1\). Pullback under a resolution injects \(H^1(S,\mathcal O_S)\) into \(H^1(D',\mathcal O_{D'})\), so \(q(S)=0\).

In fact, \(S\) has rational singularities. Both \(S\) and its smooth resolution have Euler characteristic \(s\). For a resolution \(r:D'\to S\), the sheaf \(R^1r_*\mathcal O_{D'}\) has finite support, and the Euler-characteristic identity makes its length zero. Hence it vanishes.

The fixed divisor \(E_p|_{D'}\) in (8) can remain nonzero. In particular, (6) does not assert that a general member of the full canonical system is smooth.

## Arithmetic conductor

Put \(A_S=\nu^*(H|_D)=K_S+B\) and \(e=A_S B\). The reduced conductor satisfies

\[
\nu_*B=2C,
\qquad e=2H C.
\tag{10}
\]

Its actual dualizing sheaf is

\[
\omega_B\simeq A_S|_B.
\tag{11}
\]

This needs no separate Cartier assumption on \(B\). On the normal Cohen–Macaulay surface \(S\), \(\mathcal I_B=\mathcal O_S(-B)\) is reflexive and maximal Cohen–Macaulay, while \(\omega_S=A_S\otimes\mathcal I_B\). Dualizing its divisor sequence gives

\[
0\longrightarrow\omega_S\longrightarrow A_S
\longrightarrow\operatorname{Ext}^1_S(\mathcal O_B,\omega_S)
\longrightarrow0.
\]

Codimension-one duality identifies the last term with \(\omega_B\), proving (11). Consequently

\[
\chi(\mathcal O_B)=-\frac e2,
\qquad p_a(B)=1+\frac e2.
\tag{12}
\]

Moreover, \(B\) is a stable nodal curve. The general conductor statements in [Franciosi–Pardini–Rollenske, Theorem 3.2 and Lemma 3.5](https://arxiv.org/html/1403.2159#S3.SS2) apply without their later \(K^2=1\) specialization. They give at most \(3e/2\) nodes.

The normalization pushout and (6) imply

\[
\chi(\mathcal O_C)=\chi(\mathcal O_B)=-e/2.
\tag{13}
\]

If \(n\) is the number of nodes of \(B\), \(\rho\) is the number of branch points of \(B^\nu\to C^\nu\), and \(\mu\) is the number of degenerate cusps of \(D\), the same gluing formula gives

\[
n=\frac e2+\frac\rho2+2\mu,
\qquad \rho+4\mu\le2e.
\tag{14}
\]

Thus a nonempty conductor of a general section must have nodes. The normalization and resolution calculations supply a stronger restriction than arbitrary stable-surface adjunction alone.

For degree six, the [base-curve budget](general-rational-base-volume.md#conductor-support) gives \(e\le8\). In that case the arithmetic conductor has \(p_a(B)\le5\), at most 12 nodes, and \(\rho+4\mu\le16\). These conclusions permit singular support and pinch points. The separate [complete-image theorem](general-small-degree-image.md) already bounds the degree-six source cube; this sector illustrates the conductor constants rather than remaining an unbounded branch.

## The ambient fixed part

On \(D'\), set

\[
A=P|_{D'},\qquad L=M|_{D'},\qquad Z=F|_{D'},
\qquad A=L+Z.
\]

Both \(A,L\) are nef and big, while \(Z\) is effective. Define

\[
m=M^3,\qquad \ell=d-m,\qquad u=PFM.
\tag{15}
\]

The [Segre calculation](general-rational-base-volume.md#exact-base-curve-contribution) gives

\[
u=\sum_{C_\alpha}e(\mathfrak b_{\eta_{C_\alpha}})\,H C_\alpha,
\qquad \ell=u+FM^2.
\tag{16}
\]

The exact surface intersections are

\[
A^2=d,\qquad L^2=m=d-\ell,
\qquad A L=d-u,
\]

\[
A Z=u,\qquad Z^2=2u-\ell.
\tag{17}
\]

For example, \(P^2F=0\) gives \(A^2=P^2M=d\). Also \(PF^2=-u\), so expansion gives \(F^3=\ell-3u\) and \(Z^2=F^2M=2u-\ell\).

Adjunction retains an effective ambient discrepancy:

\[
K_{D'}=L+E_p|_{D'}=A+E_p|_{D'}-Z.
\tag{18}
\]

These identities remain available after further blowups resolving a pencil: pull back \(A,L,Z\), and add the effective relative canonical divisor to the last term of (18).

Every nonnormal base curve has generic transverse multiplicity at least four. Comparing (10) with (16) therefore gives the key inequality

\[
2e\le u.
\tag{19}
\]

This holds without a degree-six assumption. When the system is free, \(u=e=0\).

One consequence of (17) alone is a relative-defect estimate. For a connected pencil fiber \(Q\), put \(x=AQ\) and \(z=ZQ\). Hodge index gives

\[
\frac zx\le\frac ud+
\sqrt{\left(\frac ud\right)^2-\frac{2u}{d}+\frac\ell d}
\le\sqrt{\frac\ell d}.
\]

The second inequality follows by squaring, using \(0\le u\le\ell<d\). Equation (18) then gives

\[
\left(1-\sqrt{\ell/d}\right)x\le2g-2.
\tag{20}
\]

The full mixed-intersection calculation below yields a stronger volume conclusion.

## Mixed intersection and proof of the theorem

Resolve the fibration on a common smooth model of \(D'\), and retain the pullback notation \(A,L\). Let \(Q\) be its smooth connected general fiber. Put

\[
x=AQ>0,\qquad y=LQ>0,\qquad p=AL=d-u.
\tag{21}
\]

Here \(Q^2=0\). Positivity of \(x,y\) follows from bigness and nefness of \(A,L\); an effective moving fiber cannot be numerically trivial or orthogonal to a nef big class. Equation (18) implies

\[
y\le KQ=2g-2.
\tag{22}
\]

Thus \(g\ge2\).

Push the pencil to \(S\), writing \(P_S\) for its moving Weil divisor. Exceptional curves have zero intersection with the pullback of \(A_S\), so

\[
A_S P_S=AQ=x.
\]

The [normalization stable-kernel inequality](general-primitive-pencil-bound.md#normalization-of-a-singular-section) applies to its two sections even when their branch values differ. It gives

\[
d\le4x+2e.
\]

Together with (19), this implies

\[
p=d-u\le4x.
\tag{23}
\]

Hodge index gives signature \((1,*)\) on the numerical span of \(A,L,Q\). Its Gram determinant is nonnegative:

\[
\det\begin{pmatrix}
d&p&x\\ p&m&y\\ x&y&0
\end{pmatrix}
=2pxy-mx^2-dy^2\ge0.
\tag{24}
\]

Using (23),

\[
mx^2+dy^2\le2pxy\le8x^2y.
\]

Since \(d,y>0\),

\[
m<8y\le16(g-1).
\tag{25}
\]

Integrality proves (3). If the primitive map has degree \(\delta\) and image degree \(a\), then \(m=\delta a\ge a\ge s-3\). Riemann–Roch, \(d=6s-c/2\), now proves (4).

Finally, the complete-image inequality \(3a\ge4s-17\) gives

\[
2d+c-51\le9a\le9m.
\]

Substitution of \(m\le16(g-1)-1\) proves (5). This completes the theorem.

## Scope of the remaining selection

The theorem reduces the volume problem to constructing a bounded-genus pencil on a resolution of the general primitive section. It does not construct that pencil. Its proof controls the whole ambient fixed part and includes all conductor corrections through (19) and the stable kernel, so it requires no lower bound on the self-intersection of the conductor alone.

For comparison, the proposed conductor-normal-bundle mechanism does give a conditional bound in the globally ordinary case. Suppose an entire smooth conductor component \(C\), of \(H\)-degree \(h\), has only ordinary double crossings and no pinch point or other conductor intersection. Adjunction gives \(h=2g(C)-2\). If its cover splits, the two branch self-intersections sum to \(h\), giving \(d\le2h\) by Hodge index. For a connected étale double cover, the conductor square is \(h\), giving \(d\le4h\). If simple pinch points are allowed in the connected case, their number \(r\) instead gives

\[
B_C^2=h-r=4g(C)-4-h.
\tag{26}
\]

These formulas follow from the two branch-normal line bundles in \(N_{C/X}\); at a pinch point their determinant vanishes once. Singular support and further normalization singularities would require additional terms. The mixed-intersection proof (21)–(25) makes no such local restriction.

The complete-image theorem already bounds primitive map degrees at least five. The general theorem here remains applicable to the birational, double, triple and quartic maps left by that reduction. A universal bounded-genus pencil, or another uniform divisor selection for those sources, is still needed to settle the original deformation-finiteness question.
