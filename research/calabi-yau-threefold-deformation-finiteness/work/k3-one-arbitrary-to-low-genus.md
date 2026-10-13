# One arbitrary-genus center versus low-genus center

Date: 2026-10-14. Status: a derived finiteness theorem for the projective, normal-matched, smooth-total-space Picard-one Fano gluing format. It extends [the arbitrary-first-genus rational-center theorem](k3-one-arbitrary-to-rational.md) by allowing an elliptic second center. The general Calabi–Yau finiteness question remains outside this conclusion.

## Result

Suppose the first block has one smooth connected center of arbitrary genus and the second block has any number of disjoint smooth rational centers and at most one smooth elliptic center. In the [disjoint-center Fano format](k3-disjoint-center.md), there are only finitely many smooth projective deformation classes of Picard-one Calabi–Yau smoothings.

There is no imposed genus or Hodge-number bound. The proof bounds the second local numerical datum first, then bounds the first-center genus and the gluing graph degree. The resulting genus bound is uniform but is not evaluated numerically here.

The case without an elliptic second center is proved in [k3-one-arbitrary-to-rational.md](k3-one-arbitrary-to-rational.md). If the elliptic curve is the only second center, the [one-center-versus-one-center theorem](k3-fano-gluing.md) already applies. Thus assume the second centers are an elliptic curve \(E\) and \(m\ge1\) rational curves \(R_j\).

## Degree bound and normalization

Write \(X=-K_{V_1}|_S\), \(J=-K_{V_2}|_S\), and let \(C\) be the first center. Put

\[
h=X^2\le64,
\quad v=J^2\le64,
\quad q=JE>0,
\quad r_j=JR_j>0,
\quad R=\sum_jr_j,
\quad T=q+R,
\]

\[
s=J-E-\sum_jR_j=C-X,
\qquad k=s^2=v-2T-2m,
\qquad B=Xs.
\tag{1}
\]

The Picard-one restriction-rank formula gives rank \(m+2\). The classes \(J,E,R_1,\ldots,R_m\) form a nondegenerate basis of that image, and hence

\[
X=\alpha J-yE-\sum_jx_jR_j.
\tag{2}
\]

Here \(\alpha=XE/q>0\). Comparing the coefficients of a common ample restriction, exactly as in [the rational-center proof](k3-one-arbitrary-to-rational.md#coordinate-and-degree-bound), gives

\[
\boxed{\ell=X-ts,
\qquad t>0,
\qquad \alpha-t>0,
\qquad y-t>0,
\qquad x_j-t>0.}
\tag{3}
\]

In particular \(y,x_j>0\), and

\[
B=\alpha(v-T)-qy-\sum_j(r_j+2)x_j,
\qquad C^2=h+2B+k\ge-2.
\tag{4}
\]

If \(T\ge v\), then \(B<0\), giving

\[
T<\frac{h+v+2}{2}-m\le64.
\]

If \(T<v\), the same integer bound follows directly. Thus

\[
\boxed{q+\sum_jr_j\le63.}
\tag{5}
\]

All second-block degrees, center counts, Fano types, and values of \(k\) therefore belong to a finite list. Fix one such datum and one value of \(h\). One has

\[
B\ge b_0:=\frac{-2-h-k}{2}.
\tag{6}
\]

The parameter \(t\) is uniformly bounded. For \(k<0\), this follows from \(0<\ell^2=h-2tB+kt^2\) and (6). For \(k\ge0\), the nonzero class \(s\) is future causal because

\[
Js=v-T=\frac{v+2m+k}{2}>0.
\]

Thus \(B\) is a positive integer, and \(0<X\ell=h-tB\) gives \(t<h/B\le h\).

Suppose \(\alpha\to\infty\). The positive intersection \(XJ\) bounds \(y/\alpha\) and all \(x_j/\alpha\). A subsequence has a nonzero future isotropic limit

\[
f=J-c_EE-\sum_jc_jR_j,
\qquad c_E,c_j\ge0,
\qquad f^2=0,
\qquad sf=\lim\frac B\alpha\ge0.
\tag{7}
\]

The actual second ample lift is

\[
L=(\alpha-t)\widetilde J-(y-t)\mathcal E
-\sum_j(x_j-t)\mathcal R_j.
\tag{8}
\]

Its normalized limit is \(D=\widetilde J-c_E\mathcal E-\sum_jc_j\mathcal R_j\), with \(D|_S=f\). The [limiting intersection-form argument](k3-nef-boundary-cube.md#intersection-form) gives

\[
D^3=0.
\tag{9}
\]

Only the fixed intersection tensor and limits of actual ample divisors are used; a nef lift of \(X\) is not assumed.

## Candidate boundary

If \(sf>0\), the same radical argument as in [the rational-center proof](k3-one-arbitrary-to-rational.md#boundary-classification) gives \(D^2=0\). The exceptional tests are

\[
q c_E(2-c_E)=0,
\qquad
c_j\bigl(2r_j-(r_j-2)c_j\bigr)=0.
\tag{10}
\]

Each nonzero exceptional coefficient gives a positive exceptional diagonal of \(Q_D\). Orthogonality of distinct exceptional divisors permits only one. Hence either the only nonzero coefficient is a rational coefficient, giving the earlier projective-space line or quadric conic pencil, or

\[
\boxed{c_E=2,
\quad c_j=0,
\quad v=4q,
\quad f_0:=J-2E.}
\tag{11}
\]

If \(sf=0\) and \(k<0\), the full intersection-form equations give the same list. For clarity, the extension to \(k=-2\), which is not covered by the earlier low-genus normal exclusion, is justified next.

If \(sf=0\) and \(k>0\), positivity of the future classes rules out the limit. If \(sf=k=0\), proportionality of future null classes and comparison of the \(J\)-coefficient give

\[
f=s,
\qquad c_E=c_j=1,
\qquad D=S.
\tag{12}
\]

This final case will be excluded by its cubic.

### Negative-square interior

For \(k=-K<0\), write \(p=1-c_E\) and \(u_j=1-c_j\). The full-form equations in [k3-one-to-many-low-genus.md](k3-one-to-many-low-genus.md#boundary-reduction-with-an-elliptic-center) apply with the even integer \(K>0\). The positive branch \(p>0\) reduces to the rational pencils, and the radical argument excludes \(p=0\); both local arguments require only \(K>0\). The endpoint \(p=-1\) is exactly (11).

For the remaining interior \(p=-a\), \(0<a<1\), the rational roots satisfy

\[
(r_j-2)u_j^2+2(1+a^2)u_j-(r_j+2)a^2=0,
\qquad a^2<u_j<a,
\]

\[
K=2\sum_ju_j^2<2m,
\qquad
\sum_j(r_j+2-2u_j)u_j=qa.
\tag{13}
\]

The [light-volume ratio](k3-elliptic-center-degree.md#negative-branch-application) gives \(v>4q\). At index one or two this contradicts the elliptic degree bound \(4q\ge v\).

For the higher indices write \(e=HE\), \(d_j=HR_j\), and \(N=e+\sum_jd_j\), where \(J=iH\). Since \(K=2iN+2m-v<2m\), projective space has \(N\le7\) and the quadric has \(N\le8\). Using \(m\le N-e\), \(e\ge3\) in projective space, and \(e\ge4\) on the quadric gives

\[
K\le6-2e\le0\quad(\mathbf P^3),
\qquad
K\le10-2e\le2\quad(Q^3).
\]

The only remaining positive even value is \(K=2\) on the quadric. Equality forces \(e=4\), \(N=8\), \(m=4\), and every \(d_j=1\). Thus \(q=12\), every \(r_j=3\), and the identical light root with \(\sum_ju_j^2=1\) is \(u_j=1/2\). The root equation gives \(a^2=5/16\), while the incidence equation gives \(12a=8\), a contradiction. This excludes the interior for every \(K>0\).

## Elliptic pencil geometry

To use (11), its numerical ray must be identified with an actual pencil. A strict degree bound first removes index one.

### Index-one section bound

Let \(V\) have \(\operatorname{Pic}(V)=\mathbf Z[H]\), \(-K_V=H\), \(v=H^3\), and a smooth elliptic curve \(E\) of degree \(e=HE\). The [Serre construction](k3-elliptic-center-degree.md#serre-construction) gives

\[
0\longrightarrow\mathcal O_V\longrightarrow\mathcal F
\longrightarrow\mathcal I_E(H)\longrightarrow0,
\qquad H^0(\mathcal F(-aH))=0\quad(a\ge1).
\tag{14}
\]

Put \(W=H^0(V,\mathcal F)\) and \(N=\dim W\). The wedge map

\[
\bigwedge^2W\longrightarrow H^0(V,H)
\]

has no nonzero decomposable element in its kernel. Otherwise two independent sections would lie in a rank-one subsheaf whose double dual is \(\mathcal O_V(aH)\). The inclusion extends to \(\mathcal F\), and two independent sections of that line bundle force \(a\ge1\), contrary to (14).

The projective dimension theorem applied to \(\operatorname{Gr}(2,W)\subset\mathbf P(\bigwedge^2W)\) therefore gives

\[
h^0(V,H)\ge2N-3.
\tag{15}
\]

Fano Riemann–Roch and Kodaira vanishing give \(h^0(V,H)=v/2+3\). Sequence (14) also gives \(H^2(V,\mathcal F)=H^3(V,\mathcal F)=0\), because \(H^1(E,\mathcal O_E(H))=0\). Consequently

\[
N\ge\chi(\mathcal F)=1+h^0(V,H)-e=\frac v2+4-e.
\]

Combining this with (15) proves the useful strict bound

\[
\boxed{4e\ge v+4.}
\tag{16}
\]

It applies without assuming that \(H\) is very ample, and excludes \(v=4q\) at index one.

### Complete-intersection pencil

At index two, write \(-K_V=2H\) and \(d=H^3\). Equation (11) gives \(HE=d\). On the K3 surface,

\[
(H-E)^2=0,
\qquad H(H-E)=d>0.
\]

K3 Riemann–Roch gives \(h^0(S,H-E)\ge2\). The sequence

\[
0\longrightarrow\mathcal O_V(-H)
\longrightarrow\mathcal I_E(H)
\longrightarrow\mathcal O_S(H-E)\longrightarrow0
\]

and Kodaira vanishing lift two independent sections to \(V\). Their divisors have no common component, since \(H\) generates the Picard group. Their intersection and \(E\) have the same \(H\)-degree \(d\), so their scheme-theoretic intersection is exactly the smooth curve \(E\). Thus \(E\) is a complete intersection of two \(H\)-divisors.

On \(\mathbf P^3\), equation (11) gives \(HE=4\). The same argument with \(2H-E\) gives two quadrics containing \(E\). They cannot have a common plane component: a smooth elliptic quartic is not a plane quartic, and otherwise it would be contained in the residual line. Their degree-four complete intersection is therefore exactly \(E\).

The quadric case is impossible because \(v=54\) is not divisible by four. Hence every surviving elliptic-heavy ray is twice the class of an actual pencil:

\[
\frac D2=H-\mathcal E\quad\text{at index two},
\qquad
\frac D2=2H-\mathcal E\quad\text{on }\mathbf P^3.
\tag{17}
\]

A general pencil member is smooth, including along \(E\), since the two defining sections form a regular sequence with smooth intersection. It is a del Pezzo surface at index two and a quadric surface in projective space.

## Elliptic-pencil rate

At the limit (11), use coordinates

\[
X=\alpha f_0+uE-\sum_jx_jR_j,
\qquad u=2\alpha-y,
\qquad z=f_0X=qu-\sum_jr_jx_j.
\]

The class \(f_0\) is integral and nef, so \(z\) is a positive integer. Also

\[
\frac z\alpha\longrightarrow0,
\qquad
h=2\alpha z-2\sum_jx_j^2,
\qquad
w:=sf_0=q-R\ge0.
\tag{18}
\]

If \(w>0\), restrict the actual ample lift (8) to a general fiber of (17). The elliptic exceptional divisor restricts to an ample class of square \(q/2\). Each rational center meets that fiber in \(r_j/2\) distinct points. With

\[
a=u-t>0,
\qquad \beta_j=x_j-t>0,
\]

the fiber's positive square gives

\[
q a^2>\sum_jr_j\beta_j^2.
\tag{19}
\]

Thus

\[
0<f_0\ell=z-tw
=qa-\sum_jr_j\beta_j
>(q-\sqrt{qR})a.
\]

Since \(q-\sqrt{qR}=w/(1+\sqrt{R/q})\ge w/2\), one obtains

\[
t<\frac zw,
\qquad a<\frac{2z}{w},
\qquad x_j=O(z).
\tag{20}
\]

The norm identity in (18) bounds \(\alpha/z\), contradicting \(z/\alpha\to0\). More explicitly, weighted Cauchy–Schwarz gives \(\sum_jr_jx_j^2<9qz^2/w^2\), so \(\alpha/z\le32+9q/w^2\).

If \(w=0\), then \(R=q\), \(k=-2m\), and

\[
B=Xs=z-2\sum_jx_j.
\tag{21}
\]

The lower bound (6) gives \(\sum_jx_j=O(z+1)=O(z)\). Equation (18) again bounds \(\alpha/z\), providing the same contradiction. Hence no elliptic-pencil limit remains.

## Rational pencil with an elliptic center

The two rational-heavy pencils are handled by the [fiber argument in the rational-center theorem](k3-one-arbitrary-to-rational.md#pencil-fiber), with one additional group of blown-up points. Here the limiting elliptic exceptional coefficient is zero.

Let \(R_0\) be the heavy line or conic, set \(F=H-R_0\), and write

\[
X=i\alpha F+uR_0-yE-\sum_{j\ne0}x_jR_j,
\quad d_E=HE,
\quad d_j=HR_j,
\quad z=FX.
\]

The center \(E\) maps to the pencil base with degree \(d_E>0\), so it contributes \(d_E\) distinct points to a general fiber. Thus the Cauchy–Schwarz proof for the subcritical case applies with

\[
M=d_E+\sum_{j\ne0}d_j.
\]

It bounds \(u,y,x_j\) by a constant times \(z\) when \(sF>0\). At the critical value \(sF=0\), the exact identity is

\[
B=2z-(i-2)d_Ey
-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)x_j.
\tag{22}
\]

Every subtracted coefficient is positive, since \(i=3\) or \(4\). The lower bound on \(B\) therefore gives the same bounds in the critical case. Finally,

\[
h=2i\alpha z-2u^2-2\sum_{j\ne0}x_j^2
\]

contradicts the endpoint requirement \(z/\alpha\to0\). The zero self-intersection of \(E\) causes no missing term that could weaken this contradiction.

## Isotropic anticanonical limit

In case (12), put

\[
u=\alpha-y,
\qquad u_j=\alpha-x_j,
\qquad a=\alpha-t.
\]

Then

\[
X=\alpha s+uE+\sum_ju_jR_j,
\qquad
B=qu+\sum_j(r_j+2)u_j\in\mathbf Z_{>0},
\]

\[
L=aS+u\mathcal E+\sum_ju_j\mathcal R_j,
\qquad
a\longrightarrow\infty,
\qquad
\frac{|u|+\max_j|u_j|}{a}\longrightarrow0,
\qquad \frac Ba\longrightarrow0.
\tag{23}
\]

With \(h_\ell=\ell^2\), the boundary square gives

\[
0<h_\ell=h-2tB\le h,
\qquad
\sum_ju_j^2=aB-\frac{h_\ell}{2}.
\tag{24}
\]

The elliptic exceptional terms satisfy \(S^2\mathcal E=q\), \(S\mathcal E^2=0\), and \(\mathcal E^3=-q\). Together with the rational exceptional intersections, this gives

\[
L^3=-3a^2B+3a h_\ell-qu^3-\sum_j(r_j-2)u_j^3.
\tag{25}
\]

The rational cubic sum is \(o(a^2B)\) by (23)–(24). To control the new elliptic term, put \(W_0=\sum_j(r_j+2)^2\). Then

\[
q^2u^2
\le2B^2+2W_0\sum_ju_j^2
\le2B^2+2W_0aB
=O(aB),
\tag{26}
\]

where the final estimate uses \(B/a\to0\). Thus \(q|u|^3=o(a^2B)\) as well. Since \(B\ge1\), equation (25) is negative for all sufficiently large terms, contradicting ampleness of \(L\).

## Finiteness

Every possible limit of an unbounded \(\alpha\)-sequence has been excluded. Therefore \(\alpha\), \(y\), and the \(x_j\) are bounded at each fixed second-block datum. Equation (5) leaves only finitely many such data, so \(B\) and \(XJ\) are uniformly bounded. The identities

\[
XC=h+B,
\qquad
2g(C)-2=h+2B+k
\]

bound the first-center degree and genus. The graph degree is \(XJ/(i_1i_2)\), so it is bounded too. The bounded graph and finite polarization-selection argument in [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) gives the stated finiteness of smoothing deformation classes.
