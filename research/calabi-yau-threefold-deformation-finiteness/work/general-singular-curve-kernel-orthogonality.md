# Orthogonality and incidence for a nodal curve kernel

Date: 2026-10-27. Status: new deductions from an actual curve-ideal Fourier–Mukai equivalence. The exact \(K\)-theory identity, its determinant interpretation, and the nodal Chern calculation have complete derivations below; they await independent mathematical review. These give necessary conditions and identify a geometric boundedness problem. They do not prove fixed-category partner finiteness.

## Setting

Let \(X\) and \(Y\) be smooth projective strict Calabi–Yau threefolds over \(\mathbf C\). Let

\[
i:\mathcal Z\hookrightarrow X\times Y,\qquad
q:X\times Y\to X,\qquad p:X\times Y\to Y,\qquad
f=p|_{\mathcal Z},
\tag{1}
\]

where \(f\) is flat with connected reduced nodal curve fibers \(C_y\), of arithmetic genus \(g\), and with smooth general fiber. Assume that the ideal kernel gives an equivalence

\[
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X),
\qquad \mathcal O_y\longmapsto I_{C_y}.
\tag{2}
\]

Put

\[
V=R^1f_*\mathcal O_{\mathcal Z},\qquad
W=V^\vee=f_*\omega_f,\qquad
\Lambda=\det W,\qquad \lambda=c_1(\Lambda).
\tag{3}
\]

Cohomology and base change and relative duality make \(V\) and \(W\) vector bundles of rank \(g\). All tensor products and duals of complexes below are derived. Trivializations of the Calabi–Yau canonical bundles may be fixed to suppress harmless one-dimensional constant factors.

The [preceding curve-ideal argument](general-curve-ideal-partner.md) extracted constraints from the inverse image of \(\mathcal O_X\). This note also uses the full orthogonality

\[
\operatorname{RHom}_X(I_{C_y},I_{C_z})=0
\quad (y\ne z).
\tag{4}
\]

Stability is not needed for the exact identities in this note. Where a positivity assertion uses stability of the original fibers, that extra hypothesis is stated. The [boundary argument](general-fixed-category-singular-kernel.md) separately uses abstract stabilization over the same \(Y\); it preserves \(V,W,\lambda\), without replacing (2) by a new ideal kernel.

## The exact incidence identity

Fix \(y_0\in Y\), write \(C=C_{y_0}\), and define

\[
\begin{aligned}
Q_C&=Rp_*(q^*I_C^\vee\otimes I_{\mathcal Z}),\\
B_C&=Rp_*(q^*I_C^\vee\otimes\mathcal O_{\mathcal Z}),\\
K_C&=Rp_*(q^*\mathcal O_C^\vee\otimes\mathcal O_{\mathcal Z}).
\end{aligned}
\tag{5}
\]

Then

\[
\boxed{\quad
[K_C]=g[\mathcal O_Y]-[V]-[\mathcal O_{y_0}]
\quad\text{in }K_0(Y).
\quad}
\tag{6}
\]

In particular,

\[
\boxed{\qquad
\lambda=p_*\bigl(q^*[C]\cdot[\mathcal Z]\bigr)
\quad\text{in }\operatorname{CH}^1(Y)_{\mathbf Q}.
\qquad}
\tag{7}
\]

The product in (7) is the intersection product in the smooth ambient \(X\times Y\); it remains defined when the geometric intersection is improper. Its determinant version is

\[
\det K_C\simeq\Lambda.
\tag{8}
\]

Thus the Hodge determinant is the determinant of the actual incidence complex attached to a fixed curve in the source.

To prove (6), relative duality and the adjoint of (2) give

\[
Q_C^\vee
\simeq Rp_*(q^*I_C\otimes I_{\mathcal Z}^\vee)[3]
\simeq\Phi_{I_{\mathcal Z}}^{-1}(I_C)
\simeq\mathcal O_{y_0}.
\tag{9}
\]

Consequently \(Q_C\simeq\mathcal O_{y_0}[-3]\). This derived identity contains the off-diagonal vanishing (4) and its diagonal deformation information.

Because \(C\) is a local complete intersection curve in \(X\), adjunction gives \(\mathcal O_C^\vee\simeq\omega_C[-2]\). Dualize the ideal sequence and take global sections. The map

\[
H^1(C,\omega_C)\longrightarrow H^3(X,\mathcal O_X)
\tag{10}
\]

is the trace map, dual to the isomorphism \(H^0(X,\mathcal O_X)\to H^0(C,\mathcal O_C)\). It is therefore an isomorphism. With \(A_C=\operatorname{RHom}_X(I_C,\mathcal O_X)\), this gives

\[
H^0(A_C)=\mathbf C,\qquad
H^1(A_C)=H^0(C,\omega_C),\qquad
H^j(A_C)=0\quad(j\ne0,1).
\tag{11}
\]

The ideal sequence of \(\mathcal Z\) gives the triangle

\[
Q_C\longrightarrow A_C\otimes\mathcal O_Y
\longrightarrow B_C.
\tag{12}
\]

Hence

\[
[B_C]=(1-g)[\mathcal O_Y]+[\mathcal O_{y_0}].
\tag{13}
\]

Dualizing the ideal sequence of \(C\), then tensoring with \(\mathcal O_{\mathcal Z}\) and pushing forward, gives

\[
K_C\longrightarrow Rf_*\mathcal O_{\mathcal Z}
\longrightarrow B_C.
\tag{14}
\]

As \([Rf_*\mathcal O_{\mathcal Z}]=[\mathcal O_Y]-[V]\), equations (13)–(14) prove (6).

For (7), the first nonzero Chern characters of \(\mathcal O_C^\vee\) and \(\mathcal O_{\mathcal Z}\) have codimension two and equal \([C]\) and \([\mathcal Z]\). Grothendieck–Riemann–Roch for \(p\), whose relative dimension is three, therefore gives

\[
\operatorname{ch}_1(K_C)
=p_*\bigl(q^*[C]\cdot[\mathcal Z]\bigr).
\tag{15}
\]

No Todd correction enters this degree. Equation (6) identifies the left side with \(-c_1(V)=\lambda\). Taking determinants directly in (6) proves (8), since a skyscraper sheaf on a smooth threefold has trivial determinant.

The exact identities (6)–(8) extend beyond nodal or local complete intersection fibers. It suffices that \(\mathcal Z\to Y\) is a flat family of one-dimensional subschemes, \(h^0(C_y,\mathcal O_{C_y})=1\) for every \(y\), and (2) holds. In this scope take \(W=V^\vee\), without assuming a description by an invertible relative dualizing sheaf. Indeed, the ideal sequence gives

\[
H^2(X,I_C)=H^1(C,\mathcal O_C),\qquad
H^3(X,I_C)=\mathbf C,\qquad
H^0(X,I_C)=H^1(X,I_C)=0.
\]

Global Serre duality on the smooth Calabi–Yau \(X\) proves (11) with \(H^0(C,\omega_C)\) replaced by \(H^1(C,\mathcal O_C)^\vee\). The two triangles then prove (6), and the leading Chern character still proves (7). Thus the refined incidence equality itself does not depend on a node or normal-bundle calculation.

## A determinant presentation of the incidence divisor

The same triangles give more than the equality of classes. Their cohomology produces a bundle map

\[
u_C:V\longrightarrow H^0(C,\omega_C)\otimes\mathcal O_Y
\tag{16}
\]

with

\[
\mathcal H^1(K_C)=\ker u_C,\qquad
\mathcal H^2(K_C)=\operatorname{coker}u_C,\qquad
\mathcal H^3(K_C)=\mathcal O_{y_0},
\tag{17}
\]

and all other cohomology sheaves zero.

Here the degree-zero map in (14) is an isomorphism \(\mathcal O_Y\to\mathcal O_Y\). One way to check its nonvanishing is to observe that \(q(\mathcal Z)=X\), as proved below: the map \(\mathcal O_X\to I_C^\vee\) is the identity off \(C\), and \(\mathcal Z\) is not supported over \(C\). A nonzero endomorphism of \(\mathcal O_Y\) is a nonzero constant. The cohomology of (12) is \(\mathcal O_Y\) in degree zero, \(H^0(C,\omega_C)\otimes\mathcal O_Y\) in degree one, and \(\mathcal O_{y_0}\) in degree two. The long exact sequence of (14) now gives (17).

Suppose in addition that \(C\) is smooth and that

\[
U_C=\{y\in Y:C_y\cap C=\varnothing\}
\tag{18}
\]

is nonempty. Then \(K_C|_{U_C}=0\), so \(u_C\) is generically an isomorphism. Since \(V\) is locally free on the integral \(Y\), it is injective. In particular,

\[
V|_{U_C}\simeq H^0(C,\omega_C)\otimes\mathcal O_{U_C}.
\tag{19}
\]

There is an actual nonzero determinant section

\[
\det u_C\in H^0(Y,\Lambda)
\tag{20}
\]

up to a constant one-dimensional factor.

The divisor of this section has a direct geometric description. Let

\[
T_C=(C\times Y)\cap\mathcal Z,\qquad
L_C=q^*\omega_C|_{T_C},\qquad h=p|_{T_C}.
\tag{21}
\]

For \(y\ne y_0\), the curve \(C_y\) cannot contain \(C\): such an inclusion would give a nonzero map \(I_{C_y}\to I_C\), contradicting (4). Since \(C\) is integral, every \(C_y\cap C\) with \(y\ne y_0\) is therefore finite.

The incidence image is proper by (18). Thus \(T_C\) has dimension at most two; every component has dimension at least two because it is cut out by two equations in the four-dimensional local complete intersection \(\mathcal Z\). It is a pure two-dimensional complete intersection. The two equations form a regular sequence on the Cohen–Macaulay \(\mathcal Z\), so the intersection is Tor-independent. Consequently

\[
K_C\simeq Rh_*L_C[-2].
\tag{22}
\]

Equations (16)–(17) become

\[
\boxed{\quad
0\longrightarrow V
\xrightarrow{u_C}H^0(C,\omega_C)\otimes\mathcal O_Y
\longrightarrow h_*L_C\longrightarrow0,
\qquad
R^1h_*L_C\simeq\mathcal O_{y_0}.
\quad}
\tag{23}
\]

The determinant divisor is precisely

\[
D_C=h_*[T_C],\qquad \mathcal O_Y(D_C)\simeq\Lambda.
\tag{24}
\]

Its multiplicities are the generic lengths of the finite incidence schemes. Indeed, \(h\) is finite away from \(y_0\); at the generic point of a component of its image, the length of \(h_*L_C\) equals the length of the incidence scheme. This is the vanishing multiplicity of the determinant of a presentation by equally ranked bundles. The fiber over \(y_0\) is \(C\), and purity of \(T_C\) ensures that it lies in the closure of the divisorial incidence. Thus no isolated self-incidence component has been discarded in (24).

In particular, this is an effective divisor obtained from the actual orthogonal point family. It is not an arbitrarily selected polarization.

## The common-point alternative

The condition \(U_C\ne\varnothing\) holds for a general member unless all members have a common point in \(X\).

First, \(q|_{\mathcal Z}:\mathcal Z\to X\) is surjective. Otherwise, for \(x\notin q(\mathcal Z)\), the inverse transform of \(\mathcal O_x\) would be \(\mathcal O_Y[3]\). This contradicts

\[
\dim\operatorname{Ext}^1_X(\mathcal O_x,\mathcal O_x)=3,
\qquad
\operatorname{Ext}^1_Y(\mathcal O_Y,\mathcal O_Y)=H^1(Y,\mathcal O_Y)=0.
\tag{25}
\]

The total space \(\mathcal Z\) is integral: it is flat with reduced fibers over the integral \(Y\), and its general fiber is smooth and connected, hence geometrically integral. Therefore the surjective map \(\mathcal Z\to X\) has general fiber of dimension one. Write

\[
S_r=\{x\in X:\dim q^{-1}(x)\ge r\}.
\tag{26}
\]

The inverse image of \(S_2\) is a proper closed subset of the integral fourfold \(\mathcal Z\), so \(\dim S_2\le1\). Likewise \(\dim S_3\le0\). A three-dimensional fiber \(q^{-1}(x)\), viewed as a closed subset of \(\{x\}\times Y\), is all of \(Y\). Thus

\[
S_3=\bigcap_{y\in Y}C_y
\tag{27}
\]

set-theoretically, and this common-point set is finite.

If \(S_3\) is empty, the fiber-dimension estimate gives

\[
\dim(\mathcal Z\times_X\mathcal Z)
\le\max\{3+2,\ 1+4\}=5.
\tag{28}
\]

Its image in the six-dimensional \(Y\times Y\) is proper. Hence a general pair of members is disjoint. Conversely, a common point makes every pair meet. We obtain the dichotomy

\[
\boxed{\quad
\text{general members are disjoint}
\quad\text{or}\quad
\bigcap_{y\in Y}C_y\ne\varnothing.
\quad}
\tag{29}
\]

This argument does not exclude the second case. In particular, nodal degeneration at a common point cannot simply be omitted when trying to turn (24) into a general boundedness result.

## The universal incidence complex

There is also a two-parameter version. On \(Y_1\times X\times Y_2\), pull back \(\mathcal Z\) from \(X\times Y_1\) and \(X\times Y_2\), obtaining \(\mathcal Z_1,\mathcal Z_2\), and let \(\pi\) forget \(X\). For

\[
\mathcal K=R\pi_*
(\mathcal O_{\mathcal Z_1}^\vee\otimes\mathcal O_{\mathcal Z_2}),
\tag{30}
\]

the same two triangles, now using the full-faithfulness convolution kernel \(\mathcal O_\Delta[-3]\), give

\[
\boxed{\quad
[\mathcal K]=[\operatorname{pr}_1^*W]
-[\operatorname{pr}_2^*V]-[\mathcal O_\Delta].
\quad}
\tag{31}
\]

There is a global bundle map \(\operatorname{pr}_2^*V\to\operatorname{pr}_1^*W\) restricting to (16), and

\[
c_1(\mathcal K)=\operatorname{pr}_1^*\lambda+
\operatorname{pr}_2^*\lambda.
\tag{32}
\]

When general members are disjoint, its determinant defines the universal incidence divisor; its slices are (24). If three such slice divisors meet properly, \(\lambda^3\) is their intersection number, with scheme multiplicities. This enumerative interpretation does not bound that number: the source curve class \([C]\) still varies.

## The nodal Chern calculation

The embedding \(i\) in (1) is regular of codimension two, even if the total space \(\mathcal Z\) is singular. Flatness and the local complete intersection fibers make \(f\) a local complete intersection morphism; factoring through the smooth \(X\times Y\to Y\) makes \(i\) regular. See [Stacks, Lemma 37.62.8](https://stacks.math.columbia.edu/tag/069K) and [Lemma 37.62.10](https://stacks.math.columbia.edu/tag/069M). In particular \(\mathcal Z\) is Cohen–Macaulay.

Let

\[
N=N_{\mathcal Z/(X\times Y)},\qquad
k=c_1(N)=c_1(\omega_f),
\tag{33}
\]

and define divisor classes on \(Y\)

\[
\kappa=f_*(k^2),\qquad
A=f_*(q^*c_2(X)),\qquad
\delta=f_*[\operatorname{Sing}(f)].
\tag{34}
\]

In (34), pullbacks from \(X\) are restricted to \(\mathcal Z\). The class \(\delta\) is the discriminant with its node and smoothing multiplicities, not merely the reduced boundary. If a transverse local smoothing is \(uv=t^m\), its contribution has multiplicity \(m\).

The relative cotangent presentation is

\[
N^\vee\longrightarrow q^*\Omega_X
\longrightarrow\Omega_{\mathcal Z/Y}\longrightarrow0.
\tag{35}
\]

At a smooth point of a fiber the first map has rank two, and at a node it has rank one. Its rank-one degeneracy scheme is \(\operatorname{Sing}(f)\). Because the general fiber is smooth, a local nodal equation \(uv=t\), with nonzero smoothing function \(t\) on the base, shows that this degeneracy scheme has pure codimension two in \(\mathcal Z\). The expected-codimension Thom–Porteous formula applies on the Cohen–Macaulay \(\mathcal Z\), including when \(\mathcal Z\) is singular; see [Fulton, *Intersection Theory*, chapter “Degeneracy Loci and Grassmannians,” §14.4](https://link.springer.com/chapter/10.1007/978-1-4612-1700-8_15). It gives

\[
\begin{aligned}
[\operatorname{Sing}(f)]
&=c_2(q^*\Omega_X-N^\vee)\\
&=q^*c_2(X)+k^2-c_2(N).
\end{aligned}
\tag{36}
\]

Regular-embedding self-intersection gives

\[
f_*c_2(N)=p_*[\mathcal Z]^2.
\tag{37}
\]

In rational cohomology, strict Calabi–Yau threefolds have \(H^1(X)=H^1(Y)=0\), so the Künneth decomposition of the degree-four class is

\[
[\mathcal Z]=q^*\beta+\mu+p^*\gamma,
\qquad
\beta=[C],\quad
\mu\in H^2(X,\mathbf Q)\otimes H^2(Y,\mathbf Q).
\tag{38}
\]

Only the cross term \(2q^*\beta\,\mu\) in its square has degree six along \(X\). Equations (7) and (37) therefore yield

\[
\boxed{\qquad f_*c_2(N)=2\lambda
\quad\text{in }H^2(Y,\mathbf Q),\text{ hence in }N^1(Y)_{\mathbf Q}.
\qquad}
\tag{39}
\]

No Chow-level Künneth decomposition is asserted in (38)–(39). Pushing (36) down to \(Y\) gives

\[
\delta=A+\kappa-2\lambda.
\tag{40}
\]

The nodal Grothendieck–Riemann–Roch relation is

\[
12\lambda=\kappa+\delta.
\tag{41}
\]

For stable curves this is [Mumford, *Towards an Enumerative Geometry of the Moduli Space of Curves*, §5, p. 306](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1983b--EnumGeomModuli-NC.pdf#page=36). Stability is unnecessary here: for the original nodal family, the relative virtual tangent bundle is \(T_f=q^*T_X-N\), with

\[
c_1(T_f)=-k,\qquad
c_2(T_f)=q^*c_2(X)+k^2-c_2(N)
=[\operatorname{Sing}(f)].
\tag{42}
\]

Since \(\operatorname{ch}_1(Rf_*\mathcal O_{\mathcal Z})=-c_1(V)=\lambda\), the degree-two term of \(\operatorname{td}(T_f)\) gives (41) directly.

Combining (40)–(41) gives the exact numerical identities

\[
\boxed{\qquad
\kappa=7\lambda-\frac12A,\qquad
\delta=5\lambda+\frac12A.
\qquad}
\tag{43}
\]

The identity \(14\lambda=2\kappa+A\) actually needs less than nodality. It remains valid for a flat regular codimension-two incidence with \(h^0(C_y,\mathcal O_{C_y})=1\) for every fiber, provided (2) holds. These hypotheses give the same vector bundles \(V,W\), the Gorenstein trace calculation in (10)–(11), and hence (6) and (39). Relative Grothendieck–Riemann–Roch then gives directly

\[
12\lambda
=f_*\bigl(2k^2+q^*c_2(X)-c_2(N)\bigr)
=2\kappa+A-2\lambda.
\]

Nodality is used to identify the virtual class \(c_2(T_f)\) with the effective ordinary node scheme, and thus to interpret the second identity in (43) as a discriminant formula. No such effective interpretation is asserted for a more singular family.

The identities (43) apply to the original embedded nodal family. Abstract stabilization can change \(\kappa\) and the node divisor while preserving \(\lambda\); it is not legitimate to replace only one of those quantities in (43) by its stabilized counterpart.

## Picard rank one and the remaining gap

Suppose \(\rho(X)=1\), and choose an ample divisor \(H\) on \(X\). Then \(H^4(X,\mathbf Q)\) is one-dimensional, and

\[
a=\frac{c_2(X)\cdot H}{H\cdot C},\qquad
c_2(X)=a[C],\qquad A=a\lambda
\tag{44}
\]

numerically. Thus

\[
\boxed{\qquad
\delta=\left(5+\frac a2\right)\lambda,\qquad
\kappa=\left(7-\frac a2\right)\lambda.
\qquad}
\tag{45}
\]

If the original family is stable, \(\kappa\) is nef; see [Mumford, Theorem 4.1 and Corollary 4.2, pp. 300–301](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1983b--EnumGeomModuli-NC.pdf#page=30). When \(\lambda\) is big, (45) then gives \(a\le14\), or

\[
14(H\cdot C)\ge c_2(X)\cdot H.
\tag{46}
\]

This is a lower bound on curve degree. The original \(\kappa\) need not be nef for a family with unstable rational components, so (46) is not asserted in that case. Stronger stable-fibration slope inequalities would likewise constrain \(a\) from above, rather than supply an upper bound on \(H\cdot C\).

On a nonfibered target, the [Hodge and boundary theorem](general-fixed-category-singular-kernel.md) makes \(\lambda\) nef and big, excludes the genus-two nodal mechanism, and requires a big reduced noncompact-type boundary. The present calculation adds that \(\lambda\) is induced by fixed-source curve incidence and relates its class exactly to the original node divisor. These restrictions still leave the curve class \([C]\), the genus, and \(\lambda^3\) unbounded.

The concrete next input would be an upper bound on the incidence number in (7) or (32) for actual orthogonal curve-ideal families in a fixed \(X\), or a theorem forcing the common-point alternative or sufficiently large incidence to produce a fibration or a controlled birational model. Neither arbitrary Hilbert-scheme boundedness nor the boundary-to-Hodge lower bound supplies that missing statement.
