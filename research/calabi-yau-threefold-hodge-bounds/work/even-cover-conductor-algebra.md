# Conductor algebra of the even-scroll cover

Date: 2026-10-25. Status: new algebraic description of the actual even-scroll cover, pending separate mathematical review. Its unique anti-invariant degree-one section defines a finite quadratic intermediate algebra with explicitly determined normalization, principal conductor and normalization quotient. The most direct negative deformation of that intermediate algebra cannot admit simultaneous normalization, even after a ramified parameter change. This does not construct a negative tangent of the full cover cone or exclude the cover.

## Result

Retain the construction and hypotheses of [the even-scroll cover reduction](even-scroll-cover-reduction.md) and [its birational-polarization theorem](even-cover-birational-polarization.md). Write

$$
X^{\dagger}\longrightarrow T\xrightarrow{\tau}Y,
\qquad L=(f^{\dagger})^*P^{\dagger},
\qquad P^{\dagger}=\tau^*P,
$$

where $P$ is the source ample-model Cartier divisor. Thus

$$
P^3=V\ge730,\qquad L^3=2V,\qquad
r=\frac{2V+c}{12},\qquad
c^{\dagger}=c-2V+12\in[0,36],
\qquad c\le2V+24.
\tag{1}
$$

Use the full section rings, with their actual gradings,

$$
A=\bigoplus_{n\ge0}H^0(Y,nP),\qquad
R=\bigoplus_{n\ge0}H^0(T,nP^{\dagger})
=A\oplus M.
\tag{2}
$$

Here $M=R^-$ is the anti-invariant summand and $M_1=\mathbb C z$. Put $q=z^2\in A_2$. The following statements hold without a minimum hypothesis on $L$ and without freeness of its first complete system.

* The intermediate algebra $B=A[z]$ is $A[t]/(t^2-q)$, with $\deg t=1$, and $R$ is its finite normalization. Its conductor is exactly

$$
\boxed{\mathfrak c_{B\subset R}=zR=zM\oplus zA.}
\tag{3}
$$

* The normalization quotient $Q=R/B=M/zA$ satisfies

$$
Q_0=Q_1=0,\qquad
\boxed{\dim Q_n=\frac V2n(n-1)-(r-1)n+r\quad(n\ge2).}
\tag{4}
$$

In particular there are at least $V-r+2\ge2V/3$ indispensable anti-invariant degree-two algebra generators over the full invariant algebra $A$, in addition to $z$.

* Let $G=A/(zM)$ and $S=R/(zR)$. Both are Cohen–Macaulay rings of dimension three, and

$$
\boxed{S=G\oplus Q,\qquad Q\simeq\omega_G(-1),\qquad
B=R\mathop{\times}_{S}G.}
\tag{5}
$$

Consequently the conductor surface $\Delta=\operatorname{Proj}G$ has

$$
h^0(\mathcal O_\Delta)=1,\qquad
h^1(\mathcal O_\Delta)=h^0(\omega_\Delta)=0.
\tag{6}
$$

No smoothness, reducedness or normality of $\Delta$ or of $\Sigma=\operatorname{Proj}S$ is asserted.

* The explicit quadratic family

$$
\mathcal B=A[t,u]/(t^2-q-u),\qquad \deg u=2,
\tag{7}
$$

is a flat deformation of $B$ with a nonzero weight $-2$ tangent. It has no finite simultaneous normalization with special fibre $R$. This remains true after every parameter change $u=v^k$, $k\ge1$.

The intermediate projective scheme $\operatorname{Proj}B$ is a finite flat double cover of $Y$. It is not being identified with the image of $|L|$; its invariant algebra includes every degree of the full source ring.

## Full ring and quadratic intermediate algebra

Both $A$ and $R$ are normal Cohen–Macaulay Gorenstein domains of dimension four, with

$$
\omega_A\simeq A,\qquad \omega_R\simeq R.
\tag{8}
$$

For completeness, the full section-ring assertion uses the actual strict Calabi–Yau resolutions. Nef-big vanishing gives $H^1$ and $H^2$ of every positive polarization twist equal to zero; Serre duality supplies the negative twists, and strictness supplies twist zero. Rational singularities transfer these facts to $Y$ and $T$. The full section rings are therefore Cohen–Macaulay, and their graded canonical modules are the full section modules of the trivial canonical sheaves. Normality holds for full section rings of ample Cartier divisors on normal varieties.

The finite quotient $\tau$ gives the finite graded extension $A\subset R$ and its eigenspace decomposition (2). The extension of fraction fields has degree two. Every nonzero anti-invariant element generates that extension, so

$$
\operatorname{Frac}(A)(z)=\operatorname{Frac}(R),
\qquad q\text{ is not a square in }\operatorname{Frac}(A).
\tag{9}
$$

Thus $B=A\oplus zA$ has the stated quadratic presentation and the same fraction field as $R$. The ring $R$ is finite over $B$ and normal, hence is its normalization. The hypersurface presentation and (8) also give

$$
\omega_B\simeq B(1).
\tag{10}
$$

The finite cover of affine cones is unramified at every codimension-one point. Away from their vertices it is the pullback of the actual cover $T\to Y$ along the polarization torsor. The cover has no divisorial ramification: the involution on the smooth cover fixes a curve, and its ample-model morphism is small. The vertices have codimension four.

As an $A$-module, $R$ is maximal Cohen–Macaulay, and the same holds for its direct summand $M$. Indeed a local system of parameters on $A$ remains a system of parameters in the finite Cohen–Macaulay extension. In particular $M$ is reflexive of rank one. Its multiplication pairing identifies

$$
M\simeq\operatorname{Hom}_A(M,A).
\tag{11}
$$

To see the last assertion, check it at height-one points, where the cover is étale and its anti-invariant summand is an invertible module whose square is trivial, and then use reflexivity.

## Exact conductor and pinching

Multiplication immediately gives $zR\subset B$. Since $zR$ is an ideal of $R$, it is contained in the conductor. Conversely let $b=a+zc\in B$ be in the conductor, with $a,c\in A$. The summand $zc$ already lies in $zR$, so it remains to show

$$
aM\subset zA\quad\Longrightarrow\quad a\in zM.
\tag{12}
$$

Localize at a height-one prime $\mathfrak p$ of $A$. The anti-invariant module has a generator $w$ with $w^2=\epsilon\in A_{\mathfrak p}^{\times}$, and $z=fw$ for some $f\in A_{\mathfrak p}$. The condition in (12) is $a\in fA_{\mathfrak p}=zM_{\mathfrak p}$. Since $zM\simeq M(-1)$ is reflexive, the height-one conditions imply $a\in zM$ globally. This proves (3).

This also agrees with finite duality: $\operatorname{Hom}_B(R,B)$ is the conductor and, by (8)–(10), is isomorphic to $R(-1)$. The elementary proof identifies its generator as the actual section $z$. The finite-duality description of the Hom module is recalled in [Stacks, Section 49.2](https://stacks.math.columbia.edu/tag/0BUK).

Taking quotients of the two eigenspaces gives

$$
B/(zR)=A/(zM)=G,
\qquad
R/(zR)=G\oplus(M/zA)=G\oplus Q.
\tag{13}
$$

The preimage of $G$ under $R\to S$ is exactly $A+zA=B$, proving the fibre-product identity (5). On projective schemes it describes the finite birational map

$$
T\longrightarrow\operatorname{Proj}B
\tag{14}
$$

by the actual conductor quotient $\Sigma\to\Delta$. The surface $\Sigma=(z=0)\subset T$ is an effective ample Cartier divisor. Its quotient by the involution is $\Delta$, including the scheme structures in (13). The corresponding conductor on $T$ is $\mathcal O_T(-P^{\dagger})$. This conclusion does not require the first system $|L|$ to be free.

For the canonical module in (5), use the exact sequence

$$
0\longrightarrow M(-1)\xrightarrow{\ z\ }A
\longrightarrow G\longrightarrow0.
\tag{15}
$$

The depth lemma makes $G$ Cohen–Macaulay of dimension three. Applying $\operatorname{Hom}_A(-,A)$ and using (11) gives

$$
\omega_G=\operatorname{Ext}^1_A(G,A)
\simeq M(1)/(zA)
=Q(1),
\tag{16}
$$

where the denominator in the middle term has its induced grading: explicitly $(\omega_G)_n=M_{n+1}/zA_n$. Also $S$ is Gorenstein because it is the quotient of $R$ by the nonzero divisor $z$, with $\omega_S\simeq S(1)$. These facts prove the remaining claims of (5).

The depth-three condition on $G$ gives $H^1(\Delta,\mathcal O_\Delta(n))=0$ in every degree and identifies its degree-zero piece with $H^0(\mathcal O_\Delta)$. Equation (16) gives $h^0(\omega_\Delta)=\dim Q_1=0$. Thus (6) follows even if the conductor surface is singular or nonreduced.

## Hilbert function and necessary higher generator

For $n>0$, Riemann–Roch and nef-big vanishing on the two actual smooth resolutions give

$$
\dim A_n=\frac V6n^3+\frac c{12}n,
\qquad
\dim R_n=\frac V3n^3+\frac{c^{\dagger}}{12}n.
\tag{17}
$$

Subtracting and using (1) yields the particularly simple anti-invariant Hilbert function

$$
\boxed{\dim M_n=\frac V6(n^3-n)+n\quad(n>0),\qquad M_0=0.}
\tag{18}
$$

Multiplication by $z$ is injective, so

$$
\dim Q_n=\dim M_n-\dim A_{n-1}.
\tag{19}
$$

For $n=1$ one must use $\dim A_0=1$, rather than the positive-degree Riemann–Roch polynomial. This gives $Q_1=0$. For $n\ge2$, substitution in (19) gives (4).

Since $M_1=\mathbb Cz$, every odd element of degree two generated over $A$ by lower-degree elements belongs to $zA_1$. Even products of odd elements are already in $A$. Consequently

$$
\boxed{\dim(M_2/zA_1)=V-r+2\ge\frac{2V}{3}>0}
\tag{20}
$$

counts necessary new degree-two generators over $A$. The inequality uses $r\le V/3+2$, which follows from the source ceiling in (1). In particular $B\ne R$ and its normalization defect already appears in degree two.

The same calculation from (15) gives

$$
\dim G_n=\frac V2n(n-1)+(r-1)n+1\quad(n\ge0).
\tag{21}
$$

Here the formula is also valid in degrees zero and one. The Hilbert polynomial of $Q$ is

$$
P_Q(n)=\frac V2n(n-1)-(r-1)n+r=P_G(1-n),
\tag{22}
$$

as predicted by $Q\simeq\omega_G(-1)$ and surface Serre duality. The exceptional actual values $Q_0=Q_1=0$ do not contradict (22). The leading coefficient shows that the divisorial normalization quotient has polarization degree $V$ on its quotient support, counted with its module multiplicity.

## Why the quadratic deformation cannot normalize in family

The family (7) is flat: eliminating $u$ identifies its total algebra with $A[t]$, and the map $\mathbb C[u]\to A[t]$ sends $u$ to the nonconstant element $t^2-q$. It is injective, and $A[t]$ is torsion-free over the principal ideal domain $\mathbb C[u]$.

The total algebra $A[t]$ is normal. Its generic fibre is normal as a localization of this algebra. A finite simultaneous normalization whose generic fibre is that normalization would therefore be finite and birational over this normal total space, and hence an isomorphism. Its special fibre would be $B$, whereas the required special normalization is the strictly larger ring $R$. This is impossible. The finite-birational normal-target principle is [Stacks, Lemma 29.55.8](https://stacks.math.columbia.edu/tag/035E).

The same argument survives ramification. For any $k\ge1$ the pulled-back total algebra is

$$
C_k=A[t,v]/(t^2-q-v^k).
\tag{23}
$$

It is a Cohen–Macaulay domain. For the domain assertion, over $\operatorname{Frac}(A)$ the polynomial $q+v^k$ has simple roots and cannot be a square in the rational function field, so the displayed quadratic is irreducible. To check normality, use Serre's criterion. Cohen–Macaulayness gives $S_2$. Away from $v=0$, the equation exhibits $C_k[v^{-1}]$ as an étale algebra over

$$
A[t,(t^2-q)^{-1}],
$$

because $kv^{k-1}$ is a unit. This open algebra is normal. Over $v=0$, the only height-one prime is $(v)$, since $C_k/(v)=B$ is a domain; its localization has one-dimensional maximal ideal generated by $v$ and is regular. Thus $C_k$ is normal. Its generic fibre is again normal, so the preceding finite-birational argument rules out simultaneous normalization after $u=v^k$ as well.

The tangent of (7) is nevertheless nonzero for $B$. At the generic point of a conductor divisor, the base $A$ is regular. After an étale extension and completion in its transverse parameter $x$, the equation of $B$ has the form

$$
t^2-x^{2e}=0,\qquad e\ge1.
\tag{24}
$$

The constant perturbation represents $1$ in its hypersurface tangent quotient

$$
K[[x,t]]/(t^2-x^{2e},\,2t,\,2e x^{2e-1}),
$$

which is nonzero. Therefore the global degree $-2$ class of (7) cannot be trivial. Its nontriviality belongs to the intermediate algebra; it provides no class in the negative tangent space of $R$.

## Remaining scope

The actual unique anti-invariant section produces a canonical conductor pinching and a large, explicit normalization module. It also produces an explicit negative deformation of the pinched algebra whose failure to lift by simultaneous normalization is proved, rather than left as an unspecified obstruction. In particular, adjoining the single quadratic root and perturbing its equation cannot bypass the higher anti-invariant generators in (20).

The [negative full-cone tangent vanishing](even-scroll-cover-negative-tangent-vanishing.md) remains compatible with every conclusion above. A deformation of $R$ would need additional data or a different construction; the nonzero tangent of $B$ does not supply it. No bound on $V$, no contradiction to the even-scroll cover, and no absolute Hodge bound follows from this note.
