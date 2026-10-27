# Joint trace bound for a nef isotropic K3 cap

Date: 2026-10-27. Status: a complete joint trace criterion and whole-path bound under the stated generator hypothesis, with an unconditional Picard-rank-two Mori fibre-type application. An actual family of caps disproves the stronger one-cap comparison. The proposed extension to every nef isotropic cap still has the precise birational-target exception recorded below. New deductions await separate mathematical review.

## Result

Consider the established smooth-component semistable setting: a projective SNC path with trivial dualizing sheaf, K3 double surfaces, smooth projective components, normally matched boundaries, and a strict projective Calabi–Yau smoothing. Identify the double surfaces with a K3 surface \(S\) through the internal links. Assume that its actual endpoint caps \(W_-,W_+\) are rationally connected and have normal classes

\[
N_-=mF,\qquad N_+=nG,
\qquad m,n\in\mathbb Z_{>0},
\tag{1}
\]

where \(F,G\) are primitive nef isotropic classes. No boundary blowup of a cap with a different normal is implicit in this hypothesis. The total actual effective internal normal defect is denoted by \(E\); normal matching gives

\[
E\sim mF+nG.
\tag{2}
\]

The main criterion concerns the actual ample restriction cone of each cap. Suppose that every ample restriction from the left cap can be written

\[
H_-=xF+\sum_i y_iP_i,
\qquad x>0,\quad y_i\ge0,
\qquad 0<m(F\cdot P_i)\le C_-,
\tag{3}
\]

where the \(P_i\) are integral globally generated nef classes on \(S\). Require the corresponding statement on the right:

\[
H_+=x'G+\sum_j z_jQ_j,
\qquad x'>0,\quad z_j\ge0,
\qquad 0<n(G\cdot Q_j)\le C_+.
\tag{4}
\]

The finite decompositions may depend on the ample divisor. Then distinct endpoint rays satisfy

\[
\boxed{mn(F\cdot G)<2C_-C_+,\qquad E^2<4C_-C_+.}
\tag{5}
\]

This bounds the complete internal fixed-point and fixed-curve contribution, including arbitrary multiplicities on null \((-2)\)-curves. Consequently it bounds the Hodge sum of the smoothing once the endpoint Betti numbers are bounded. Those cap Betti numbers, as well as \(m,n\), are already uniformly bounded by [the nef isotropic cap theorem](nef-isotropic-k3-cap-bound.md).

In particular, (3)–(4) hold with \(C_-=C_+=12\) if both actual caps have Picard number two and admit a Mori contraction of fibre type. In the distinct-ray case,

\[
\boxed{E^2<576.}
\tag{6}
\]

The common-ray case is already bounded by [the common-ray theorem](k3-isotropic-common-ray-bound.md). Thus this gives a bound for that entire endpoint branch, with any number of smooth internal links.

For arbitrary Picard number, a uniform generator bound is obtained below for every positive-normal-degree extremal nef ray whose contraction has a curve or surface target, or has a Q-Gorenstein birational target. The remaining case is a non-Q-Gorenstein Picard-one birational target. Neither the criterion nor the one-cap counterexample resolves that case.

## Anticanonical image

For one cap put

\[
L=-K_W,\qquad S\in|L|,\qquad L|_S=mF.
\tag{7}
\]

Rational connectedness gives \(H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0\). The restriction sequence lifts all sections of \(mF\), and the defining section of \(S\) generates away from \(S\). Therefore \(L\) is globally generated, and

\[
h^0(W,L)=m+2,\qquad L^3=0,\qquad \nu(L)=2.
\tag{8}
\]

These are the actual morphism and section calculation of [the nef isotropic cap theorem](nef-isotropic-k3-cap-bound.md), not an assumed semiample model.

There is a little more structure in the complete anticanonical image. Let \(Z\subset\mathbb P^{m+1}\) be the image of \(|L|\). A general member \(S'\in|L|\) is a smooth K3 surface. Its normal is nef and square zero, and the same restriction sequence shows that it is \(mF'\), with \(F'\) a primitive elliptic fibre class. The restricted complete system maps \(S'\) to a rational normal curve of degree \(m\). Consequently

\[
\deg Z=m=\operatorname{codim}_{\mathbb P^{m+1}}Z+1.
\tag{9}
\]

The classical classification of irreducible varieties of minimal degree makes \(Z\) normal. It is a plane with its linear embedding, a Veronese plane, or a rational normal scroll, allowing a cone scroll. See [De Concini–Eisenbud–Procesi, *Hodge algebras*, Theorem 13.1, page 54](https://smf.emath.fr/system/files/filepdf/AST_1982__91__1_0.pdf#page=55). In the surface notation these are \((\mathbb P^2,\mathcal O(1))\), \((\mathbb P^2,\mathcal O(2))\), and \(S(a,b)\), with \(a+b=m\).

The map \(W\to Z\) already has connected fibres. Indeed, its restriction over a general hyperplane section is the primitive elliptic pencil on \(S'\), followed by a Veronese embedding; its general fibre is connected. The finite map in Stein factorization thus has degree one and is an isomorphism because \(Z\) is normal. This describes the actual anticanonical base. It does not yet control other extremal rays of the ambient nef cone.

## Joint trace criterion

Write \(J=F\cdot G>0\). Let \(H_-,H_+\) be the actual restrictions of one ample line bundle on the central fibre. The [exact polarization transport through smooth K3 links](k3-link-polarization-transport.md) gives

\[
F\cdot H_+\le F\cdot H_-,
\qquad G\cdot H_-\le G\cdot H_+.
\tag{10}
\]

These inequalities retain different endpoint polarizations. Their proof only intersects effective corrections with nef classes, so internal roots do not require nefness of the corrections.

Use the finite decompositions (3)–(4), and put

\[
f_i=F\cdot P_i,\quad a_i=G\cdot P_i,
\qquad g_j=G\cdot Q_j,\quad b_j=F\cdot Q_j.
\tag{11}
\]

Because \(x,x',J>0\), equation (10) implies the strict inequalities

\[
\sum_i y_i a_i<\sum_jz_jg_j,
\qquad \sum_jz_jb_j<\sum_i y_if_i.
\tag{12}
\]

The sums on the right are positive, since the endpoint restrictions are ample. Multiplying (12) shows that some pair of terms with positive coefficients satisfies

\[
ab<fg,
\tag{13}
\]

where \(P=P_i,Q=Q_j,f=F\cdot P,a=G\cdot P,g=G\cdot Q,b=F\cdot Q\).

The span of \(F,G\) has signature \((1,1)\), so its orthogonal complement in \(\operatorname{NS}(S)_{\mathbb R}\) is negative definite. Write

\[
P=\frac aJ F+\frac fJ G+u,
\qquad Q=\frac gJ F+\frac bJ G+v,
\qquad u,v\perp F,G.
\tag{14}
\]

Nefness gives \(P^2,Q^2\ge0\). Negative-definite Cauchy–Schwarz therefore yields

\[
\begin{aligned}
J(P\cdot Q)
&\le ab+fg+
 J\sqrt{\left(\frac{2af}{J}-P^2\right)
 \left(\frac{2bg}{J}-Q^2\right)}\\
&\le ab+fg+2\sqrt{abfg}<4fg.
\end{aligned}
\tag{15}
\]

Here \(P\cdot Q>0\): otherwise nonzero nef classes of zero mutual intersection are proportional isotropic classes, which would force \(ab=fg\), contrary to (13). In fact global generation and integrality give

\[
P\cdot Q\ge2.
\tag{16}
\]

If both squares are positive, this follows from Hodge index and the even K3 intersection form. If one square is zero, write that class as a positive integer multiple of a primitive elliptic fibre. Restrict the other globally generated line bundle to a general smooth fibre. A positive-degree globally generated line bundle on an elliptic curve has degree at least two.

Now \(mf\le C_-\), \(ng\le C_+\), so (15)–(16) prove (5). The argument also applies when the boundary generators are big. It requires a bound on their normal degree, rather than a classification of their K3 squares.

## Defect budget

The passage from (5) to a whole-path bound needs a bound on the coefficients of the actual effective divisor \(E\), including its null-root part. The following uniform estimate supplies it.

Let \(E\) be any effective integral divisor on a K3 surface whose class is nef and big, and put

\[
s=E^2\ge2.
\tag{17}
\]

Use \(H=E\) as a nef big class, and write the actual divisor as \(E=D+B\), where the components of \(D\) have positive \(H\)-degree and the components of \(B\) have degree zero. If \(D=\sum_C b_CC\) and \(a_C=H\cdot C\), then

\[
\sum_C b_Ca_C=s,\qquad a_C\in\mathbb Z_{>0},
\qquad \sum_Cb_C\le s.
\tag{18}
\]

All \(H\)-null curves form a finite ADE configuration of smooth rational \((-2)\)-curves, of total rank at most \(19\). Take \(Z_0=2\rho\), the sum of the positive roots of the full null configuration, as an effective integral combination of its simple curves. The Cartan calculation recorded in [the product-cap path bound](k3-product-cap-polarized-path-bound.md) gives

\[
Z_0\cdot R=-2\text{ for each simple null curve }R,
\qquad H\cdot Z_0=0,
\qquad -Z_0^2\le8436.
\tag{19}
\]

Take \(Z_0=0\) when the configuration is empty. Since \(Z_0\cdot E=0\), the total coefficient of \(B\) is \(Z_0\cdot D/2\). For a component \(C\) of \(D\), adjunction gives \(C^2\ge-2\). Cauchy–Schwarz on \(H^\perp\) gives

\[
Z_0\cdot C
\le\sqrt{8436\left(\frac{a_C^2}{s}+2\right)}
\le\sqrt{8436\left(\frac1s+2\right)}a_C.
\tag{20}
\]

Thus the coefficient sum of the entire actual divisor satisfies

\[
\boxed{\sum_{C\subset E}b_C
\le s+\sqrt{2109s(1+2s)}<74s.}
\tag{21}
\]

Null curves have genus zero. For the remaining curves,

\[
g(\widetilde C)\le1+\frac{C^2}{2}
\le1+\frac{a_C^2}{2s}.
\tag{22}
\]

Using (18) and \(\sum b_Ca_C^2\le(\sum b_Ca_C)^2\), one obtains

\[
\boxed{\sum_Cb_Cg(\widetilde C)\le\frac32s.}
\tag{23}
\]

Let \(A\) be the total number of internal fixed curves plus isolated-point pairs in the Białynicki–Birula calculation, and let \(G_{\mathrm{fix}}\) be the sum of the fixed-curve genera. The [link divisor budget](link-divisor-budget.md) applies to the actual defect and gives

\[
A<74s,\qquad G_{\mathrm{fix}}\le\frac32s.
\tag{24}
\]

For completeness, write \(\beta=b_2(W_-)+b_2(W_+)\) and \(\gamma=b_3(W_-)+b_3(W_+)\). Eliminating the \(22\)-dimensional source restrictions of the internal links in the semistable spectral sequence leaves an actual residual restriction rank \(r\ge0\). This rank includes possible images of internal defect classes. The same calculation used in [the product-cap note](k3-product-cap-polarized-path-bound.md) gives

\[
\begin{aligned}
h^{1,1}&=\beta+A-1-r,\\
h^{2,1}&=\frac\gamma2+G_{\mathrm{fix}}+21-r,\\
h^{1,1}+h^{2,1}
&\le\beta+\frac\gamma2+20+A+G_{\mathrm{fix}}.
\end{aligned}
\tag{25}
\]

One can also check the second equality using Euler additivity: each internal link has Euler number \(48+2(c_i+p_i-g_i)\), and smoothing subtracts twice the Euler number of each K3 edge. Thus no internal path length remains in (25).

If (3)–(4) hold with a common constant \(C\), and \(B_2,B_3\) bound the individual cap Betti numbers, (5) and (24) give the convenient qualitative estimate

\[
h^{1,1}+h^{2,1}
\le2B_2+B_3+20+302C^2
\quad\text{when }F\ne G.
\tag{26}
\]

The common-ray bound uses the already bounded multiplicities \(m,n\) instead. A zero endpoint normal is covered by the stronger [whole-path fibration theorem](zero-normal-k3-path-fibration.md).

## Mori fibre-type branch

Assume \(\rho(W)=2\) and that \(W\) admits a Mori contraction \(\varphi:W\to Y\) of fibre type. The nef non-big class \(L\) spans one boundary ray of the two-dimensional nef cone; the pullback of an ample generator on \(Y\) spans the other. These rays are distinct because \(L\) has positive degree on a Mori fibre. Therefore every actual ample restriction has the form required in (3), with a positive coefficient of \(F\) and one other globally generated generator \(P\).

If \(\dim Y=1\), rational connectedness gives \(Y=\mathbb P^1\). The restriction of a general del Pezzo fibre \(T\) is a primitive elliptic fibre class \(P=T|_S\), and

\[
P^2=0,\qquad m(F\cdot P)=L^2\cdot T=(-K_T)^2\le9.
\tag{27}
\]

Primitivity follows because the anticanonical curve on a smooth del Pezzo surface is connected. The sharper classification applicable here is [Bauer–Peternell, *Nef reduction and anticanonical bundles*, Theorem 6.2](https://arxiv.org/pdf/math/0310484#page=23): the anticanonical base is \(\mathbb P^2\), \(L\) is the pullback of \(\mathcal O(a)\) for \(a\in\{1,2\}\), and the del Pezzo degree is at most eight. In particular,

\[
m\in\{1,4\},\qquad m(F\cdot P)\le8.
\tag{28}
\]

If \(\dim Y=2\), the smooth threefold Mori contraction is a conic bundle over a smooth rational surface. Since \(\rho(Y)=1\), that surface is \(\mathbb P^2\). Put \(P=(\varphi^*\mathcal O_{\mathbb P^2}(1))|_S\). The degree of \(S\) on a general conic fibre is two, and the conic-bundle identity gives

\[
P^2=2,\qquad
m(F\cdot P)=L^2\varphi^*\mathcal O(1)
=12-\deg\Delta\le12,
\tag{29}
\]

where \(\Delta\) is the reduced discriminant. The identity \(\varphi_*(K_W^2)=-4K_Y-\Delta\) is used in [Bauer–Peternell, Section 6, conic-bundle calculation](https://arxiv.org/pdf/math/0310484#page=27). The map \(S\to Y\) need only be generically finite; contracted boundary roots are allowed.

Equations (28)–(29) prove (6). Since \(s=E^2\) is even, the distinct-ray branch has \(s\le574\), and the safe integral consequences of (24) are

\[
A\le42476,\qquad G_{\mathrm{fix}}\le861.
\tag{30}
\]

Here \(\beta=4\). If \(B_3\) is the uniform individual cap third-Betti bound from the nef isotropic cap theorem, (25) gives

\[
\boxed{h^{1,1}+h^{2,1}\le B_3+43361}
\quad\text{for distinct rank-two fibre-type endpoint rays.}
\tag{31}
\]

Together with the common-ray theorem this is a bound for the whole stated endpoint branch. It does not require the two caps to have the same Mori fibre type.

## Failure of one-cap comparison

The desired inequality \(G\cdot H>F\cdot H\) for all actual ample restrictions \(H\) and all sufficiently remote elliptic rays \(G\) is false for general caps. The following construction makes both the cap and the ample divisors actual. It is a family-level obstruction to that proposed mechanism, not a sequence of smoothable Calabi–Yau examples.

Take a projective K3 surface with exact Néron–Severi lattice

\[
\operatorname{NS}(S)=\mathbb ZP\oplus\mathbb ZG\oplus\mathbb Zw,
\qquad P^2=G^2=0,\quad P\cdot G=2,\quad w^2=-12,
\quad P\cdot w=G\cdot w=0.
\tag{32}
\]

It admits a primitive embedding in the K3 lattice: in \(U^3\), take \(P=e_1+e_2\), \(G=f_1+f_2\), \(w=e_3-6f_3\). A compatible generic period realizes the exact lattice. Every square in (32) is divisible by four, so there are no \((-2)\)-classes; the nef cone is the closure of the chosen positive cone. These standard K3 lattice and linear-system statements are in [Huybrechts, *Lectures on K3 Surfaces*, Chapter 14, Corollary 3.1, and Chapter 2, Sections 2–3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

Set

\[
H=2P+2G+w,\qquad H^2=4,
\qquad F=2H-P=3P+4G+2w.
\tag{33}
\]

The primitive positive class \(H\) is very ample. Indeed, there are no roots, every \(H\)-degree is divisible by four, and \(H\) is not twice another class; these exclude the exceptional K3 degree-four cases. Thus \(S\subset\mathbb P^3\) is a smooth quartic. The classes \(P,F\) are primitive nef isotropic classes and

\[
F\cdot P=8,\qquad H\cdot F=H\cdot P=4.
\tag{34}
\]

Here is an actual quadric cap realizing the normal \(F\). Choose bases of \(H^0(P)\) and \(H^0(F)\). Their four products are independent in \(H^0(2H)\): the base point free pencil trick reduces the kernel to \(H^0(F-P)=0\), since \((F-P)^2=-16\) and the root-free lattice has no negative-square effective divisor. Restriction identifies quadrics in \(\mathbb P^3\) with \(H^0(S,2H)\), so lift the four products to a matrix of quadrics \((q_{ij})\).

Its determinant is a nonzero equation of the quartic \(S\). To exclude an identically zero determinant, use unique factorization: a rank-one matrix of homogeneous quadratic polynomials with four independent entries must be an outer product of two pairs of linear forms. The line where one pair vanishes meets \(S\), producing a common zero of all four product sections on \(S\), impossible for two base point free pencils. Also the matrix has no rank-zero point in \(\mathbb P^3\), since such a point would lie on \(S\) and give the same contradiction.

The graph of the pencil \(|P|\) is therefore the smooth complete intersection of two equations \(Q_1,Q_2\) of bidegree \((2,1)\) in \(\mathbb P^3\times\mathbb P^1\). Choose general quadratic polynomials \(a,b\) on \(\mathbb P^1\) with no common zero, and put

\[
W=\{aQ_1+bQ_2=0\}\subset\mathbb P^3\times\mathbb P^1.
\tag{35}
\]

This is smooth: Bertini applies outside the graph, and on the graph the two independent differentials \(dQ_1,dQ_2\) occur with coefficients which do not vanish simultaneously. If \(h,p\) denote the two ambient hyperplane classes, the ratios \(Q_1/b=-Q_2/a\) cut out the graph as a divisor of class \(2h-p\) on \(W\). Adjunction thus gives

\[
-K_W=2h-p,\qquad S\in|-K_W|,
\qquad N_{S/W}=2H-P=F.
\tag{36}
\]

Projection to \(\mathbb P^1\) is a quadric fibration, so \(W\) is rationally connected. Lefschetz gives \(b_2(W)=\rho(W)=2\). The lifting argument makes \(L=2h-p\) nef and generated; together with \(p\), it spans the nef cone. Consequently \(h=(L+p)/2\) is ample. The hypersurface Chern calculation gives

\[
c_3(W)=-2h^2p|_W,
\qquad e(W)=-4,
\qquad b_3(W)=10.
\tag{37}
\]

For \(k\ge1\), set

\[
G_k=G+2kw+12k^2P.
\tag{38}
\]

These are primitive nef elliptic fibre classes. Direct intersection gives

\[
P\cdot G_k=2,\quad
F\cdot G_k=6(4k-1)^2,\quad
H\cdot G_k=48k^2-24k+4.
\tag{39}
\]

For every \(\varepsilon>0\), the divisor \(p+\varepsilon h\) is actually ample on \(W\), and its restriction is \(H_\varepsilon=P+\varepsilon H\). Take \(\varepsilon_k=[24k^2(2k-1)]^{-1}\). Then

\[
G_k\cdot H_{\varepsilon_k}=2+\frac1k+4\varepsilon_k,
\qquad F\cdot H_{\varepsilon_k}=8+4\varepsilon_k,
\tag{40}
\]

while \(F\cdot G_k\to\infty\). The ratio of these actual ample degrees tends to \(1/4\). In particular, the comparison with coefficient one fails for arbitrarily large \(F\cdot G_k\); any proposed uniform coefficient greater than \(1/4\) fails in this example as well.

The opposite normals can also be realized individually by actual caps. Put

\[
w_k=w+12kP,\qquad
H_k=2P+2G_k+w_k,
\qquad Q_k=2H_k-G_k.
\tag{41}
\]

The basis \((P,G_k,w_k)\) has the same Gram matrix as (32). Hence \(H_k\) is another very ample quartic class, and \(Q_k\) is primitive nef isotropic, with \(G_k\cdot Q_k=8\). Applying (35)–(36) with quartic class \(H_k\) and pencil \(Q_k\) gives a smooth quadric cap whose normal is \(G_k\).

Nevertheless, joint matching excludes all these pairs for \(k\ge2\). Each cap has a trace generator of normal degree eight, so (5) forces \(F\cdot G_k<128\), whereas (39) is already \(294\) at \(k=2\). Thus individual realizability and favourable one-sided ample degrees do not imply projective compatibility through any collection of internal links. No compatibility assertion is made for \(k=1\).

For two such quadric caps in any compatible distinct-ray path, \(s<256\), hence \(s\le254\). Equations (24)–(25), \(\beta=4\), and \(\gamma=20\) give the explicit whole-path estimate

\[
h^{1,1}+h^{2,1}\le19211.
\tag{42}
\]

## Conic correspondence

There is also a uniform boundary correspondence for a Mori conic cap of arbitrary Picard number. Let \(\varphi:W\to Y\) be such a contraction, with smooth rational base \(Y\), and write \(q=\varphi|_S\). Put

\[
D=\varphi_*(L^2)=-4K_Y-\Delta=mq_*F.
\tag{43}
\]

The divisor \(D\) is effective and nef: effectivity follows by intersecting general members of the generated system \(|L|\), and \(D\cdot C=L^2\varphi^*C\ge0\) for every curve \(C\subset Y\).

In fact \(-K_Y\) is nef. If \((-K_Y)\cdot C<0\), then \(\Delta\cdot C<0\), so the reduced discriminant contains \(C\) and \(C^2<0\). Writing \(\Delta=C+\Delta'\) and using adjunction,

\[
D\cdot C
\le -4K_Y\cdot C-C^2
=3C^2+8-8p_a(C)<0.
\tag{44}
\]

The last inequality holds immediately for \(p_a(C)\ge1\); for \(p_a(C)=0\), the assumed negative anticanonical degree gives \(C^2\le-3\). This contradicts nefness of \(D\). Since \(Y\) is rational and \((-4K_Y)-D=\Delta\) is effective,

\[
D^2\le16K_Y^2\le144.
\tag{45}
\]

The Stein factorization of \(q\) contracts a finite ADE configuration on \(S\) and then gives a finite double cover of \(Y\). Its deck involution lifts to an involution \(\iota\) of the minimal K3 resolution. For a general fibre curve of \(|F|\), the total pullback of its pushforward is its sum with its involute, plus an effective exceptional-root divisor. Thus

\[
q^*D=m(F+\iota F)+E_0,
\qquad E_0\ge0\text{ exceptional},
\qquad q^*D\cdot E_0=0.
\tag{46}
\]

Squaring this exact numerical identity gives

\[
2D^2=2m^2(F\cdot\iota F)-E_0^2,
\qquad
\boxed{F\cdot\iota F\le\frac{144}{m^2}.}
\tag{47}
\]

The exceptional correction is retained; omitting it would assert an unwarranted equality. Every actual ample class on \(W\) has numerical form \(tL+\varphi^*B\), with \(t>0\), so its boundary restriction satisfies

\[
H-\iota H=tm(F-\iota F).
\tag{48}
\]

The class \(B\) need not be nef. Therefore (47)–(48) do not imply the invariant-restriction hypothesis of the product-cap theorem, or the generator bound for all other rays of \(\operatorname{Nef}(W)\).

## Bounded generator reduction

The following argument gives a qualitative extension of (3) beyond Picard number two. It uses boundedness of an actual polarized morphism, so it does not infer a degree bound merely from bounded cap Betti numbers.

Let \(R\) be an extremal ray of \(\operatorname{Nef}(W)\), represented by a nonzero real nef class \(D\), and suppose \(L^2D>0\). Then

\[
(D-K_W)^3=(D+L)^3\ge3L^2D>0.
\tag{49}
\]

The real base point free theorem expresses \(D\) as a positive real combination of semiample rational classes; see [Birkar–Cascini–Hacon–McKernan, Theorem 3.9.1](https://www.ams.org/journals/jams/2010-23-02/S0894-0347-09-00649-3/S0894-0347-09-00649-3.pdf#page=35). Extremality makes these classes proportional. Thus \(R\) is rational and semiample, with an associated connected contraction \(f:W\to Y\). Its target has Picard number one: otherwise the pullbacks of two nonproportional nearby ample classes on \(Y\) would decompose the extremal ray.

Choose a smooth divisor \(B\in|2L|\). Then

\[
\left(W,\tfrac12B\right)
\text{ is }\tfrac12\text{-lc},
\qquad K_W+\tfrac12B\sim_{\mathbb Q}0.
\tag{50}
\]

There is an absolute constant \(C\) with the following property: if \(\dim Y\le2\), or if \(\dim Y=3\) and \(K_Y\) is Q-Cartier, then the ray \(R\) has an integral globally generated representative \(D'\) satisfying

\[
\boxed{L^2D'\le C.}
\tag{51}
\]

Here is the argument for each target type.

### Curve target

The [isotropic restriction-cone theorem](k3-isotropic-cap-nef-restriction.md) applies to a general fibre divisor \(T\): it is a smooth weak del Pezzo surface, and \(T|_S\) is a primitive elliptic fibre. Taking \(D'=T\) gives \(L^2D'\le9\).

### Surface target

First \(LD^2>0\). Otherwise \(L\) has degree zero on the general \(f\)-fibre, so the anticanonical morphism is constant on that fibre. The combined map to the two bases then has surface image, and both \(L\) and \(D\) are pulled back from that image, forcing \(L^2D=0\), a contradiction. The general \(f\)-fibre is therefore a rational curve, and \(-K_W\) is big over \(Y\).

Apply the canonical bundle formula to (50). [Birkar–Chen, *Singularities on vertical epsilon-log canonical Fano fibrations*, Corollary 1.5](https://arxiv.org/html/2412.09382#S1) gives an absolute \(\delta>0\) such that the resulting generalized pair

\[
(Y,B_Y+M_Y)\text{ is generalized }\delta\text{-lc},
\qquad K_Y+B_Y+M_Y\sim_{\mathbb Q}0.
\tag{52}
\]

The surface \(Y\) is rational. A generalized klt surface is Q-factorial: a small Q-factorialization is an isomorphism in dimension two. On a model \(\mu:Y'\to Y\) carrying the nef moduli divisor \(M'\), its trace \(M_Y\) is nef, since \(M_Y\cdot C=M'\cdot\mu^*C\ge0\). The exceptional divisor \(A=M'-\mu^*M_Y\) is \(\mu\)-nef, so negativity gives \(A\le0\). Comparing the ordinary and generalized boundary pullbacks,

\[
B'_{\mathrm{ord}}=B'_{\mathrm{gen}}+A
\le B'_{\mathrm{gen}}.
\tag{53}
\]

Consequently \((Y,B_Y)\) is an ordinary \(\delta\)-lc pair and \(-(K_Y+B_Y)=M_Y\) is nef. [Alexeev, *Boundedness and \(K^2\) for log surfaces*, Theorem 6.9](https://arxiv.org/pdf/alg-geom/9402007#page=16), applied with a smaller positive threshold if needed, bounds these surfaces. Its exceptional case \(K_Y\equiv0\), \(B_Y=0\), with Du Val singularities cannot occur for a rational surface: its minimal resolution would be a smooth rational surface with numerically trivial canonical class.

Thus one can choose a very ample divisor \(A_Y\) on every such \(Y\) with a uniform bound on \(A_Y^2\).

### Q-Gorenstein birational target

Suppose \(\dim Y=3\) and \(K_Y\) is Q-Cartier. Write \(B_Y=f_*B\). Choose canonical divisors compatibly. Pushing forward and then pulling back the principal relation \(2K_W+B\sim0\) gives the exact crepant relation

\[
K_W+\tfrac12B=f^*(K_Y+\tfrac12B_Y).
\tag{54}
\]

Hence \((Y,\tfrac12B_Y)\) is \(\tfrac12\)-lc. The divisor \(B_Y\) is nonzero: a general member of the generated system \(|2L|\) contains no exceptional prime of \(f\). Since \(K_Y\) is Q-Cartier, \(B_Y\sim_{\mathbb Q}-2K_Y\) is Q-Cartier. Picard number one and effectivity then make it ample. Boundedness of klt log Calabi–Yau pairs with big boundary and fixed coefficients applies; for a precise statement see [Hacon–Xu, *Boundedness of log Calabi–Yau pairs of Fano type*, Theorem 1.3](https://arxiv.org/html/1410.8187). In particular the targets \(Y\) are bounded, and have very ample divisors \(A_Y\) of uniformly bounded cube. Equivalently, one may use boundedness of uniformly lc Fano threefolds here.

### Polarized morphism

For either the surface or the Q-Gorenstein birational target, apply [Han–Jiang, *Birational boundedness of rationally connected log Calabi–Yau pairs with fixed index*, Theorem 3.1](https://arxiv.org/html/2204.04946#S3.SS1), the base-polarized reformulation of Birkar's Fano-type fibration theorem. The data are

\[
\dim W=3,\quad \varepsilon=\tfrac12,\quad
K_W+\tfrac12B\sim_{\mathbb Q}f^*0,
\quad -K_W\text{ big over }Y,
\quad A_Y^{\dim Y}\le r,
\tag{55}
\]

with \(r\) uniform. The ample-difference condition is simply that \(A_Y-0\) is ample. Bigness over \(Y\) holds above for a surface target and is automatic for a birational contraction.

The theorem bounds the actual morphisms \(W\to(Y,A_Y)\), including the pullback polarizations. After finite stratification into smooth source families, the relative canonical class and the pullback of the family polarization have only finitely many intersection numbers. Therefore \(L^2f^*A_Y\) is uniformly bounded. Taking \(D'=f^*A_Y\) proves (51). The use of a bounded family of morphisms is essential; boundedness of the unpolarized source alone would not prove this assertion.

## Remaining case

Suppose every positive-\(L^2\)-degree extremal ray of each endpoint nef cone has one of the target types just treated. Then (3)–(4) follow with the same absolute \(C\). Indeed, subtract a small positive multiple of \(L\) from any ample ambient class. In a compact affine slice of the closed nef cone, finite-dimensional convexity expresses the remaining nef class as a finite nonnegative combination of extremal rays. A ray of zero \(L^2\)-degree restricts to a nonnegative multiple of \(F\), by Hodge index on \(S\), and is absorbed into the first term of (3). Each positive-degree ray has the integral generated representative (51). The initially subtracted multiple ensures \(x>0\).

The joint criterion, the ADE budget, the uniform cap Betti bound, and the common-ray theorem now give a qualitative uniform Hodge bound for this whole class of paths, with arbitrary internal links and arbitrary endpoint Picard number.

The argument does not cover an extremal nef ray whose associated contraction is birational onto a non-Q-Gorenstein Picard-one threefold. The pushed boundary \(B_Y\) is then a Weil divisor; nonzero effectivity and Picard number one do not make it a big Q-Cartier divisor. Thus neither the Fano conclusion nor the cited big-boundary boundedness theorem follows. The fixed uniformly lc crepant pair \((Y,\tfrac12B_Y)\) by itself does not supply the missing polarized-target bound.

The actual anticanonical minimal-degree base, the conic correspondence (47), and the one-cap example do not eliminate this remaining target type. A complete proof for all nef isotropic K3 endpoint paths therefore still needs a bounded generator or a separate compatibility argument for those birational rays. The present note supplies no unrestricted Calabi–Yau Hodge bound and no unbounded projective smoothable sequence.
