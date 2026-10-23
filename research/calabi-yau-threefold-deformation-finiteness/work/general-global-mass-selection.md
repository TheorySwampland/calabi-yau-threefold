# Global phase selection and strict twist descent

Date: 2026-10-23. Status: a strict inverse-twist mass inequality when the transverse bundle image is semistable, unconditional phase restrictions from the entire stable-head family, and a global calculation of the head kernel's deformation and obstruction spaces. The deductions await independent review. They do not establish semistability of the transverse bundle, a uniform optimized-mass bound, or vanishing of the divisor correction.

The global family forces more than a numerical cone inequality. The normalized line-bundle image must have HN factors on both sides of the entire head-tail phase gap. If the transverse bundle image is semistable, the inverse-line-twist triangle has strictly smaller mass than the sum of its factors, so equality in the previous mass test already gives actual descent. The full convolution also shows why two proposed global shortcuts do not finish the argument: the realized kernel is rigid, and its Hom retraction cannot preserve products when the divisor correction is nonzero.

Subsequent update: [full HN confinement](general-transverse-hn-selection.md) proves that every phase of the actual transverse bundle lies strictly in \((a-1,a)\). The strict inverse-twist comparison below therefore holds for every point without assuming that bundle semistable. An optimized residual still requires its mass to exceed the spherical tail's mass; phase descent alone does not prove termination.

## Setup

Use the transported stability condition \(\tau\) on \(D^b(Y)\) and all hypotheses of [the actual spherical coupling](general-spherical-coupling-selection.md). In particular,
\[
A_y\longrightarrow k(y)\longrightarrow B=R[3]
\tag{1}
\]
is the two-factor HN sequence in one fixed heart at every point, the \(A_y\) are pairwise nonisomorphic stable objects, and \(B\) is stable and spherical. Write
\[
a=\phi_\tau(A_y),\qquad \beta=\phi_\tau(B),
\qquad a>\beta.
\tag{2}
\]
The phases and masses are constant on this family. The normalized inverse tail satisfies
\[
\mathcal O_Y\longrightarrow R\longrightarrow V[-1]
\longrightarrow\mathcal O_Y[1],
\qquad V\ne0.
\tag{3}
\]
Put
\[
d=h^0(Y,\mathcal End(V))=h^1(Y,V),\qquad
W=H^0(Y,V),\qquad w=\dim W.
\tag{4}
\]
The established cohomology is \(h^\bullet(R)=(1,w,d-1,0)\), \(H^2(V)=H^3(V)=0\), and \(H^0(V^\vee)=H^1(V^\vee)=0\). In the generic-minimum branch, \(w\ge\operatorname{rank}V\ge2\).

## A fixed object cannot absorb all heads at their phase

**Lemma.** Let \(C\) be a fixed object with \(\operatorname{Hom}(A_y,C)\ne0\) for infinitely many pairwise nonisomorphic heads. Then
\[
\phi_\tau^+(C)>a.
\tag{5}
\]

If the maximum phase were less than \(a\), slicing orthogonality would make every such Hom vanish. If it were equal to \(a\), the maps would factor through the phase-\(a\) HN term of \(C\). The category \(\mathcal P(a)\) is of finite length, and a nonzero map from a stable \(A_y\) into that semistable term makes \(A_y\) one of its simple Jordan–Hölder constituents. A fixed finite-length object cannot have infinitely many different such constituents. This proves the strict inequality.

Apply the lemma to the normalized line object \(C_0=\mathcal O_Y[3]\). The Hom sequence of (1), together with Serre duality, gives
\[
0\longrightarrow\mathbf C
\longrightarrow\operatorname{Hom}(A_y,C_0)
\longrightarrow\mathbf C^{d-1}\longrightarrow0.
\tag{6}
\]
Here \(\operatorname{Hom}(B,C_0)=\operatorname{Hom}(R,\mathcal O_Y)=0\), \(\operatorname{Hom}(k(y),C_0)=\mathbf C\), and \(\operatorname{Ext}^1(k(y),C_0)=0\). Also \(\operatorname{Hom}(C_0,B)=\operatorname{Hom}(\mathcal O_Y,R)=\mathbf C\). Therefore
\[
\boxed{
\phi_\tau^-(\mathcal O_Y[3])\le\beta,
\qquad
\phi_\tau^+(\mathcal O_Y[3])>a.
}
\tag{7}
\]
In particular, the normalized line object cannot be semistable.

Rotating and shifting (3) gives
\[
V[1]\longrightarrow\mathcal O_Y[3]\longrightarrow B.
\tag{8}
\]
Because \(\operatorname{Hom}(A_y,B)=0\), the map \(\operatorname{Hom}(A_y,V[1])\to\operatorname{Hom}(A_y,\mathcal O_Y[3])\) is surjective. The same lemma proves
\[
\boxed{\phi_\tau^+(V[1])>a.}
\tag{9}
\]
These strict bounds use the whole projective family of distinct stable heads, rather than the numerical classes of its factors.

## Negative ample line images also cross the gap

Let \(G\ne0\) be an effective divisor, and suppose
\[
H^2(Y,V(G))=0.
\tag{10}
\]
Under Picard rank one, \(G\) is ample. Serre duality and (3) give
\[
\operatorname{Hom}(R,\mathcal O_Y(-G))
\simeq H^3(R(G))^\vee=0.
\tag{11}
\]
The Hom sequence of (1) then injects the one-dimensional space \(\operatorname{Hom}(k(y),\mathcal O_Y(-G)[3])\) into \(\operatorname{Hom}(A_y,\mathcal O_Y(-G)[3])\). On the other hand, the effective section of \(\mathcal O_Y(G)\), followed by \(\eta\), gives a nonzero map \(\mathcal O_Y(-G)[3]\to B\). Hence
\[
\phi_\tau^-(\mathcal O_Y(-G)[3])\le\beta,
\qquad
\phi_\tau^+(\mathcal O_Y(-G)[3])>a.
\tag{12}
\]
Serre vanishing supplies (10) for every sufficiently large ample multiple. Thus the residual requires all sufficiently negative ample line-bundle images to have HN factors spanning this fixed phase gap. An asymptotic assertion that these objects are semistable, or have maximum phase at most \(a\), would exclude the residual. No such assertion is inferred for the arbitrary transported stability condition used here.

## Strict descent for a semistable transverse bundle

**Theorem.** Suppose \(V\) is \(\tau\)-semistable, of phase \(v\). Then
\[
a-1<v\le\beta<a,
\tag{13}
\]
and, for every \(y\),
\[
\boxed{
m_\tau(T_{\mathcal O_Y}^{-1}k(y))
<m_\tau(V)+m_\tau(A_y).
}
\tag{14}
\]
Consequently, \(m_\tau(V)\le m_\tau(B)\) gives strict equivalence-producing descent, including the equality case. An optimized global presentation in this subcase must satisfy
\[
\boxed{m_\tau(V)>m_\tau(B).}
\tag{15}
\]

The first strict inequality in (13) is (9). The actual spherical-tail Hom calculation gives
\[
\operatorname{Hom}(V[1],B[1])
=\operatorname{Ext}^3(V,R)
\simeq\operatorname{Hom}(R,V)^\vee
\simeq W,
\tag{16}
\]
which is nonzero. Semistability therefore gives \(v\le\beta\).

Let \(P_y=T_{\mathcal O_Y}^{-1}k(y)\). The inverse-twist comparison triangle from the preceding note rotates to
\[
V\longrightarrow P_y\longrightarrow A_y\longrightarrow V[1].
\tag{17}
\]
The two endpoint phases have \(v<a<v+1\), so (17) is an exact sequence in a common rotated heart. It is nonsplit because \(P_y\) is the image of a point under an autoequivalence and hence is simple, whereas \(A_y\) and \(V\) are nonzero.

All HN phases of \(P_y\) lie in \([v,a]\). Choose a real linear functional on \(\mathbf C\) which equals the absolute-value norm on the two endpoint rays and is strictly larger than that norm on every interior ray. Applying it to the HN factors yields the usual mass inequality, with strictness unless all those factors have endpoint phase. If equality held, the phase-\(a\) HN subobject would map nontrivially to \(A_y\). Its kernel would be a phase-\(a\) object mapping into \(V\), and therefore zero. Since \(A_y\) is stable, the map is an isomorphism in \(\mathcal P(a)\), splitting (17). This contradiction proves (14). Combining it with \(m_\tau(k(y))=m_\tau(A_y)+m_\tau(B)\) proves the descent claim and (15).

There is also an exact description of the normalized line's HN filtration in this subcase. In (8), \(V[1]\) is semistable of phase \(v+1>a>\beta\). Thus (8) is its two-factor HN filtration and
\[
m_\tau(\mathcal O_Y[3])=m_\tau(V)+m_\tau(B).
\tag{18}
\]
If \(v=\beta\), (16) is a Hom space of dimension \(w\) inside \(\mathcal P(\beta)\). The stable object \(B\) must occur at least \(w\) times among the Jordan–Hölder constituents of \(V\). Hence the boundary case has the stronger lower bound
\[
m_\tau(V)\ge w\,m_\tau(B).
\tag{19}
\]
None of these statements establishes semistability of \(V\). For a general HN filtration of \(V\), the endpoint-ray argument does not apply.

## The realized Fourier kernel is rigid

Let \(P_F\) be the head kernel on \(Y\times Y\). The established adjoint formula is
\[
\operatorname{Ker}(F^\dagger F)
\simeq\mathcal O_\Delta\oplus\mathcal T[1],
\qquad
\mathcal T=\operatorname{coker}
(p_2^*V^\vee\xrightarrow{t}p_1^*V).
\tag{20}
\]
Put \(T_\Delta=\operatorname{coker}(V^\vee\xrightarrow{t_\Delta}V)\). The generic-minimum assumption makes the diagonal map injective. Derived restriction of the two-term resolution of \(\mathcal T\) therefore gives \(L\Delta^*\mathcal T=T_\Delta\), with no additional Tor sheaf. Adjunction for kernels and the codimension-three diagonal then give
\[
\boxed{
\operatorname{Ext}^i(P_F,P_F)
\simeq HH^i(Y)\oplus H^{i-2}(Y,T_\Delta).
}
\tag{21}
\]
Indeed, the second summand is \(R\operatorname{Hom}(\mathcal O_\Delta,\mathcal T[1])\), and \(\Delta^!\mathcal T=T_\Delta[-3]\), since \(\det T_Y\simeq\mathcal O_Y\).

The exact sequence \(0\to V^\vee\to V\to T_\Delta\to0\), together with the established cohomology vanishings, gives
\[
h^\bullet(T_\Delta)=(w,2d,w,0).
\tag{22}
\]
Thus \(P_F\) is simple and rigid:
\[
\operatorname{End}(P_F)=\mathbf C,
\qquad \operatorname{Ext}^1(P_F,P_F)=0.
\tag{23}
\]
For \(\rho(Y)=1\), writing \(h=h^{2,1}(Y)\), its self-Ext dimensions are
\[
(1,0,h+w,4+2d,h+w,0,1).
\tag{24}
\]
The additional \(w\)-dimensional summand occurs in the degree-two obstruction space, not in the tangent space. This does not assert that every such obstruction class is realized. It does show that the actual coupled kernel cannot be varied infinitesimally on fixed \(Y\) to replace its discriminant by a general normal member of the determinant linear system. A Bertini argument for arbitrary symmetric matrices would change the problem.

## Separability does not remove the correction

Both adjunction units split. The previous note established this for \(\mathrm{Id}\to F^\dagger F\). For the reverse direction, write
\[
F^\dagger=\operatorname{Cone}(J\to\mathrm{Id}),
\qquad J=\mathcal O_Y\otimes R\operatorname{Hom}(R,-).
\tag{25}
\]
For a top class \(\omega_y\in\operatorname{Ext}^3(k(y),k(y))\), the map \(R\operatorname{Hom}(R,\omega_y)\) vanishes: \(R\operatorname{Hom}(R,k(y))\) has cohomology only in degrees \(-1,0\), so it has no degree-three endomorphism in the derived category of vector spaces. Trace additivity therefore gives
\[
\operatorname{tr}(F^\dagger\omega_y)=\operatorname{tr}(\omega_y).
\tag{26}
\]
Under compatible Calabi–Yau adjunctions, this identifies the reverse unit-counit composite with the identity scalar in \(HH^0(Y)=\mathbf C\). Thus \(F^\dagger\) is faithful as well. The multiplication of the monad \(F^\dagger F\) has the standard bimodule section obtained by inserting this reverse unit; it is a separable Frobenius monad. This is the categorical conclusion associated with invertible quantum dimensions, as in [Carqueville–Quintero Vélez, Theorem 3.5](https://arxiv.org/abs/1509.00880).

There is a stronger reason that this does not yield an augmentation. Suppose \(\mathcal T\ne0\). Its divisor support is not contained in the diagonal, so there exist \(y\ne z\) and
\[
0\ne p\in\operatorname{Ext}^1(A_y,A_z).
\]
Choose its Serre-dual class \(q\in\operatorname{Ext}^2(A_z,A_y)\) with nonzero trace pairing. Then
\[
q p\ne0\quad\text{in}\quad
\operatorname{Ext}^3(A_y,A_y)=\mathbf C.
\tag{27}
\]
Faithfulness makes \(F:\operatorname{Ext}^3(k(y),k(y))\to\operatorname{Ext}^3(A_y,A_y)\) an isomorphism. Any Hom retraction which is inverse on the image of \(F\) must therefore send \(qp\) to a nonzero top class. But it sends \(p\) and \(q\) separately to zero, because all Ext groups between distinct skyscrapers vanish. Hence such a retraction cannot preserve composition.

In particular, when \(\mathcal T\ne0\), no multiplicative Hom retraction extending the inverse on the image exists. A monad augmentation splitting the unit would supply precisely such a retraction on the Kleisli Hom spaces, so it is excluded. Separability is compatible with this obstruction. The finite-étale classification of [Naumann–Pol](https://arxiv.org/abs/2305.01259) concerns commutative algebras for the ordinary symmetric tensor product; it does not apply to this noncommutative convolution monad.

## Remaining mass selection

The strict descent theorem improves the previous criterion at a real boundary: when the transverse bundle image is semistable, equality of its mass with the spherical tail's mass cannot occur at an optimized presentation. The entire head family also forces the normalized line and all sufficiently negative ample line images to cross the head-tail phase gap.

What remains is a bound on the HN filtration of \(V\), or a mechanism placing a coupled divisor cone below the tail's mass. Neither has been established. The global kernel calculation rules out freely perturbing the realized coupling, while the nonmultiplicative Serre pairing rules out replacing separability by an augmentation. These are precise limitations on the proposed global routes; they do not prove that the higher-rank residual is empty or that optimized partner heights are uniformly bounded.
