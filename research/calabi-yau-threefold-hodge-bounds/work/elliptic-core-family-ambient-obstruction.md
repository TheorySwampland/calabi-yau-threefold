# Intrinsic elliptic core and ambient obstruction

Date: 2026-10-27. Status: new invariance of the actual core images, a universal residue-bundle calculation, and two ambient lifting obstructions, pending separate mathematical review. The minimal elliptic base subschemes are intrinsic to the original polarized threefold, rather than choices on a canonical section. Their surface contractions spread to an actual family on a suitable parameter open. Atomicity excludes a crepant morphism realizing even one prescribed contraction with a Cartier target section. A different determinant obstruction excludes an unchanged global realization of the whole family as sections of a fixed Calabi–Yau threefold. Arbitrary birational maps, boundary modifications, covers and deformations remain outside these exclusions.

## Result

Use the actual nonfibred minimum-selector source $(X,H)$ with

$$
V=H^3\ge730,\qquad r=h^0(X,H),\qquad
h^0(X,H-D)\le1\quad(D>0\text{ effective}).
\tag{1}
$$

Let $B$ be the complete base. Let $U\subset P=\mathbf P(H^0(X,H))$ be an admissible nonempty open of integral normal Du Val members with the established canonical-resolution properties. On a reference member, let $F_1,\ldots,F_s$ be the minimal elliptic cores of the [Francia block theorem](francia-block-adjoint-contraction.md#result), and let $C_i\subset B$ be their actual images from the [minimal elliptic image theorem](minimal-elliptic-cycle-image-obstruction.md#result).

Then the finite collection $\{C_1,\ldots,C_s\}$ is independent of the member in $U$. More precisely, it is exactly the collection of actual lci subschemes $C\subset B$ satisfying

$$
\boxed{\omega_C\simeq\mathcal O_C,\qquad
h^0(C,\mathcal O_C)=1,\qquad HC=1.}
\tag{2}
$$

These subschemes are pairwise disjoint. They may be reducible or nonreduced, with null components retained. For every $S\in U$, each $C_i$ is the actual image of the unique corresponding minimal core on the minimal resolution of $S$.

Put $C=\coprod_iC_i$, let $p:\mathcal S\to P$ be the universal Cartier surface, and set

$$
\mathcal A=
\mathcal Hom_{\mathcal S}
\bigl(I_{C\times P/\mathcal S},\omega_{\mathcal S/P}\bigr),
\qquad \mathcal E=p_*\mathcal A.
\tag{3}
$$

This sheaf is defined over the entire parameter space, including its bad members. Its section bundle is

$$
\boxed{
0\longrightarrow T_P\longrightarrow\mathcal E
\longrightarrow\mathcal O_P^{\oplus s}\longrightarrow0,
\qquad
\mathcal E\simeq T_P\oplus\mathcal O_P^{\oplus s},
\qquad \det\mathcal E\simeq\mathcal O_P(r).
}
\tag{4}
$$

The splitting is not canonical. On $U$, its fibres are the actual adjoint section spaces $H^0(\Sigma,K_\Sigma+\sum F_i)$, hence the canonical spaces of the contracted surfaces. After shrinking and a finite base change if needed, these surface contractions form an actual flat projective family with this pulled-back section bundle.

For $s>0$, two ambient realizations are impossible.

* No projective crepant birational morphism $f:X\to Y'$ to a normal Gorenstein $K$-trivial threefold can send a chosen $S$ to a Cartier surface $T$ and induce the prescribed adjoint contraction on its resolution. This also applies after $H$-trivial smooth flops, provided the carried data satisfy the same hypotheses.
* No fixed smooth strict $K$-trivial threefold $(X',H')$, with $H'$ nef and big, realizes the entire family over $P$ as Cartier members of $|H'|$ with its relative canonical section bundle identified with (4). The same exclusion holds over an open whose complement has codimension at least two.

In the second statement the parameter map to $|H'|$ may be nonlinear. Divisorial boundary modifications or a nontrivial parameter cover require a separate calculation, given below. Allowing an irregular $K$-trivial ambient threefold does not evade either surface irregularity or the nef-big calculation: every prescribed target $T$ has $q(T)=0$, while such an ambient Cartier section has $q(T)=q(X')$.

## The reflexive ideal produces a Francia cycle on every member

Fix any actual $C\subset B$ satisfying (2), and let $S\in U$. Since $C$ is Cohen–Macaulay of dimension one and $S$ is a normal Cohen–Macaulay surface, the ideal

$$
I=I_{C/S}
\tag{5}
$$

is a rank-one reflexive sheaf. Indeed, its ideal sequence gives depth two at closed points, and it is torsion-free.

Let $\pi:\Sigma\to S$ be the minimal resolution. Esnault's full-sheaf lemma says that the pullback of a reflexive module on a rational surface singularity, modulo torsion, is locally free, relatively generated, and pushes back to that module. See [Esnault, Lemma and definition 2.2, printed p. 65](https://page.mi.fu-berlin.de/esnault/preprints/helene/8-reflexive-modules.pdf#page=4). Here its rank is one. The induced map into $\mathcal O_\Sigma$ is injective, so

$$
(\pi^*I)/\mathrm{torsion}=\mathcal O_\Sigma(-D)
\tag{6}
$$

for an actual effective divisor $D$. In particular, this construction requires no extra point blowups. Relative generation makes $-D$ relatively nef; relative vanishing on a rational resolution gives

$$
\pi_*\mathcal O_\Sigma(-D)=I,
\qquad R^1\pi_*\mathcal O_\Sigma(-D)=0.
\tag{7}
$$

The divisor sequence, rationality and the absence of second direct images now give

$$
\pi_*\mathcal O_D=\mathcal O_C,
\qquad R^1\pi_*\mathcal O_D=0.
\tag{8}
$$

Projection formula preserves the polarized Euler characteristic. Since $K_\Sigma=\pi^*(H|_S)$, equations (2) and (8) imply

$$
KD=1,\qquad p_a(D)=1,\qquad D^2=-1.
\tag{9}
$$

Every ambient first section vanishes on $C$. The ambient-to-canonical restriction is complete, and (7) identifies its pullback with sections of $K-D$. Consequently $D\le Z$: it is an actual Francia fixed cycle on this member.

Choose a minimal elliptic core $F\le D$. The minimal image theorem produces an actual lci image $C_F$ with $p_a(C_F)=1$ and $\omega_{C_F}\simeq\mathcal O_{C_F}$. The inclusion of divisor ideals gives

$$
C_F\subset C.
\tag{10}
$$

A proper nonempty Cohen–Macaulay subcurve $A\subsetneq C$ has $p_a(A)\le0$. To recall the intrinsic reason, finite duality identifies $\omega_A$ with $\mathcal Hom_C(\mathcal O_A,\mathcal O_C)$. A global homomorphism is determined by a global function on $C$. Every nonzero such function is an invertible constant by (2), and cannot annihilate the ideal of a proper subcurve. Thus $H^1(A,\mathcal O_A)=H^0(A,\omega_A)=0$. Applying this to (10) proves

$$
\boxed{C_F=C.}
\tag{11}
$$

This argument works for every admissible member. Conversely, every core on any such member has an image satisfying (2). Applying the argument to the reference member, where the [block theorem](francia-block-adjoint-contraction.md#separation-and-the-lattice-of-equality-cycles) supplies a unique minimal core per positive prime, identifies that image with one of the original $C_i$. This proves both the intrinsic characterization and the invariance of the entire finite collection. Pairwise disjointness follows on the reference member and therefore holds intrinsically on $X$.

## Identify the adjoint sheaf without extending a surface class

For a fixed admissible member, put $F=\sum_iF_i$. The actual image theorem and disjointness give

$$
R\pi_*\mathcal O_\Sigma(-F)=I_{C/S}.
\tag{12}
$$

Proper duality, together with maximal Cohen–Macaulayness of $I_{C/S}$, then gives

$$
R\pi_*\omega_\Sigma(F)
\simeq R\mathcal Hom_S(I_{C/S},\omega_S)
\simeq\mathcal Hom_S(I_{C/S},\omega_S).
\tag{13}
$$

In particular, the higher direct image on the left vanishes. This is a sheaf-theoretic identification on the actual singular Cartier surface, even when $C$ is non-Cartier there. It uses no ambient divisor whose restriction would equal $F$.

The quotient of the right side by $\omega_S$ is $\omega_C\simeq\mathcal O_C$, by dualizing the ideal sequence. Thus the adjoint residue map is intrinsic to the fixed subscheme $C\subset X$, not to a chosen labeling of exceptional roots.

## The universal residue bundle

The universal surface is the Cartier divisor of the universal section of

$$
H\boxtimes\mathcal O_P(1)
\quad\text{on }X\times P.
\tag{14}
$$

All its members contain $C$ scheme-theoretically, so $C\times P\subset\mathcal S$. Relative adjunction gives

$$
\omega_{\mathcal S/P}
\simeq\bigl(H\boxtimes\mathcal O_P(1)\bigr)|_{\mathcal S}.
\tag{15}
$$

The union $C$ is lci in $X$ because its lci components are disjoint. Hence $C\times P$ is a Gorenstein codimension-one subscheme of the Gorenstein family $\mathcal S$. Relative duality gives

$$
\mathcal Ext^1_{\mathcal S}
(\mathcal O_{C\times P},\omega_{\mathcal S/P})
\simeq\omega_{C\times P/P}
\simeq\mathcal O_{C\times P}.
\tag{16}
$$

Dualizing its ideal sequence proves the actual exact sequence

$$
0\longrightarrow\omega_{\mathcal S/P}
\longrightarrow\mathcal A
\longrightarrow\mathcal O_{C\times P}\longrightarrow0.
\tag{17}
$$

The outer sheaves are flat over $P$, so $\mathcal A$ is flat as well and (17) remains exact on every fibre. Normality of a bad member is unnecessary for this relative duality calculation.

Strictness and nef-big vanishing applied to the universal divisor sequence yield

$$
0\longrightarrow\mathcal O_P
\longrightarrow H^0(X,H)\otimes\mathcal O_P(1)
\longrightarrow p_*\omega_{\mathcal S/P}\longrightarrow0,
\qquad R^1p_*\omega_{\mathcal S/P}=0.
\tag{18}
$$

The first sequence is the Euler sequence, so its last term is $T_P$. Also $p_*\mathcal O_{C\times P}=\mathcal O_P^{\oplus s}$. Pushing (17) gives the extension in (4). Its extension group is

$$
\operatorname{Ext}^1_P(\mathcal O_P^{\oplus s},T_P)
\simeq H^1(P,T_P)^{\oplus s}=0,
\tag{19}
$$

again by the Euler sequence. Therefore (4) follows globally.

The residue factors in (4) are trivial bundles. They are not copies of $\mathcal O_P(1)$. This distinction is invisible on one surface and is the source of the family obstruction.

## An actual contraction family on a parameter open

One can work after shrinking $U$ and making a finite base change when needed to separate the geometric components. Spread out the generic projective minimal resolution and its finitely many core components. After further shrinking, this gives a smooth projective surface family $\Sigma_{U'}\to U'$ resolving the corresponding Cartier family, with relative effective Cartier divisors $F_i$ whose fibres are the unique minimal cores.

This is only an assertion over a suitable open. It does not assert a projective simultaneous resolution over the entire discriminant. The intrinsic characterization (11) fixes the image of every $F_i$ as $C_i\times U'$; the divisors upstairs are obtained by resolving that actual ideal and taking its unique minimal core, rather than by extending an arbitrary surface divisor class to $X$.

Let

$$
\mathcal L=\omega_{\Sigma_{U'}/U'}\Bigl(\sum_iF_i\Bigr).
\tag{20}
$$

Equation (12) remains exact and commutes with base change on this open, so relative duality gives the relative version of (13). It identifies the section bundle of $\mathcal L$ with the pullback of $\mathcal E$, including its constant residue factors. The [adjoint contraction theorem](francia-block-adjoint-contraction.md#the-actual-adjoint-residue-and-contraction) makes $2\mathcal L$ generated on every fibre. Cohomology and base change make its relative evaluation surjective after the chosen shrinking.

For completeness, the dimensions needed to form the relative section ring are constant. For $s>0$, the fibre $L=K+F$ has

$$
h^0(L)=r-1+s,\qquad h^1(L)=s-1,\qquad h^2(L)=0.
\tag{21}
$$

For $m\ge2$, use $mL-F=K+(m-1)L$ and nef-big vanishing. The restriction to $F$ is trivial, giving

$$
h^0(mL)=r+s+\binom m2(V+s),\qquad
h^1(mL)=s,\qquad h^2(mL)=0.
\tag{22}
$$

Thus every graded piece of the relative section ring commutes with base change. Relative semiampleness makes the ring finitely generated; its relative Proj gives a flat projective family whose fibres are exactly the surface contractions. Flatness can also be seen on the usual Proj charts: their rings are degree-zero localizations of a graded algebra whose pieces are locally free over the base.

The residue sections trivialize $\mathcal L$ near the core fibres, and ordinary Du Val descent applies away from them. Thus the descended line bundle is the actual relative canonical bundle. Its degree-one section bundle is the pulled-back bundle in (4). This constructs the family needed for the comparison, without an ambient threefold operation.

## A degree-one divisor contradicts atomicity

We first record an elementary consequence of (1). For every prime divisor $E\subset X$ with $H^2E>0$,

$$
\boxed{H^2E\ge r-3.}
\tag{23}
$$

Resolve the normalization of $E$, and let $A$ be the pullback of $H|_E$. It is integral nef and big with $A^2=H^2E$. A nef-big line bundle on a smooth surface satisfies

$$
h^0(A)\le A^2+2.
\tag{24}
$$

Indeed, resolve the base of its moving system. If the image is a surface in $\mathbf P^n$, its degree is at least $n-1$ and is at most the moving square, which is at most $A^2$. If the image is a curve, the free moving divisor is numerically $aF$. Then $a\ge n$, while nefness and bigness give $A^2\ge A(aF)\ge a$. These give (24) in both cases; a system of dimension zero is immediate.

Restriction to $E$ has kernel of dimension at most one by atomicity, and pullback to its resolution does not decrease sections. Hence

$$
r-1\le h^0(E,H|_E)\le h^0(A)\le H^2E+2,
\tag{25}
$$

proving (23). In particular $H^2E=1$ is impossible here.

## Exclude an ambient crepant morphism

Suppose a projective crepant birational morphism

$$
f:X\longrightarrow Y'
\tag{26}
$$

to a normal Gorenstein $K$-trivial threefold realizes a prescribed adjoint contraction. Precisely, suppose $T=f(S)$ is an integral Cartier divisor and the composition $\Sigma\to S\to T$ is the contraction with

$$
g^*K_T=K_\Sigma+F,
\qquad F=\sum_iF_i.
\tag{27}
$$

The total transform has the form $f^*T=S+D$, with $D$ an effective exceptional divisor. Adjunction on $X$ and $Y'$ gives the equality of actual divisors on the resolution

$$
\boxed{\pi^*(D|_S)=F.}
\tag{28}
$$

In particular, a non-Cartier core image cannot be silently replaced by a Cartier restriction. Equation (28) is a necessary consequence of the proposed ambient morphism.

Since $H^2D=KF=s>0$, choose a prime $E\subset D$ with $H^2E>0$. The intersection $S\cap E$ is connected. To see this even if $E$ is singular or nonnormal, pull $H|_E$ to a smooth resolution of its normalization. The pulled-back section defines an effective nef-big divisor $A_0$. Vanishing of $H^1(\mathcal O(-A_0))$ shows $H^0(\mathcal O_{A_0})=\mathbf C$, so its support, and hence its image $S\cap E$, is connected.

Equation (28) puts that connected support inside the pairwise disjoint union of the $C_i$. It is therefore contained in one $C_i$. The positive prime in $F_i$ has coefficient one. Since the coefficient of $E$ in $D$ is a positive integer, (28) forces

$$
0<H^2E\le KF_i=1.
\tag{29}
$$

Thus $H^2E=1$, contradicting (23). This excludes (26).

The argument applies to the actual divisor restriction forced by adjunction. It does not assume in advance that the class $F$ extends. It also shows why the familiar possibility of contracting a degree-one del Pezzo divisor cannot supply the lift in this atomic source: that divisor would have exactly the degree excluded by (25).

An $H$-trivial smooth flop preserves the nef carried class, its section spaces and the atomic condition, so the same argument applies there. Flops changing the nef chamber of $H$, a birational map without such a morphism, and constructions changing the threefold are not excluded by this statement.

## The universal determinant obstruction

There is a different obstruction even when the candidate ambient threefold is unrelated birationally to $X$. Suppose a fixed smooth strict $K$-trivial $(X',H')$, with $H'$ nef and big, realizes the entire contraction family by a morphism

$$
\varphi:P\longrightarrow\mathbf P(H^0(X',H')),
\qquad\varphi^*\mathcal O(1)=\mathcal O_P(a).
\tag{30}
$$

Every target surface has $p_g=r-1+s$, so the ambient divisor sequence forces $h^0(X',H')=r+s$. The universal relative canonical sequence for this proposed family is

$$
0\longrightarrow\mathcal O_P
\longrightarrow H^0(X',H')\otimes\mathcal O_P(a)
\longrightarrow p'_*(\omega_{\mathcal T/P})\longrightarrow0.
\tag{31}
$$

An actual compatible realization identifies its last term with $\mathcal E$. Comparing determinants with (4) gives

$$
\boxed{(r+s)a=r.}
\tag{32}
$$

A nonconstant morphism has $a\ge1$, while a constant one has $a=0$; neither solves (32) when $s>0$. This proves the global exclusion. It is not a comparison of fibre dimensions alone.

The same argument works over $U_0\subset P$ with codimension-at-least-two complement. Its Picard group is still generated freely by $\mathcal O_P(1)|_{U_0}$, and sections of that line bundle extend across the complement. Thus the parameter line bundle still has an integral nonnegative degree, and (32) remains impossible. No extension of the contracted family across that complement is needed for this argument.

## Boundary and parameter-cover cost

Over a smaller open with divisorial complement, the preceding obstruction must be stated differently. Suppose the divisorial components of $P\setminus U_0$ have degrees $d_1,\ldots,d_k$, and put $d=\gcd(d_1,\ldots,d_k)$. The divisor localization sequence gives

$$
\operatorname{Pic}(U_0)\simeq\mathbf Z/d\mathbf Z,
\tag{33}
$$

with no divisorial complement interpreted as the infinite cyclic case. Any compatible ambient realization over this open must satisfy

$$
\boxed{(r+s)a\equiv r\pmod d.}
\tag{34}
$$

For a linear parameter inclusion, $a=1$, this requires $d\mid s$. A boundary hyperplane makes this particular congruence vacuous. The bad locus has not been proved to have codimension at least two in the general source.

If instead a compatible comparison extends on a complete parameter curve $B'$ after a cover $b:B'\to\mathbf P^1\subset P$ of degree $e$, and its new parameter line bundle has degree $a'$, then the exact determinant condition is

$$
\boxed{(r+s)a'=re.}
\tag{35}
$$

Thus, without boundary modifications, $e$ is divisible by $(r+s)/\gcd(r,s)$. This is a necessary condition, not the construction of such a cover or ambient family.

Finally, if a generically isomorphic comparison $\mathcal E\to\mathcal E_{\mathrm{ambient}}$ extends regularly for a linear parameter inclusion, its determinant has an effective zero divisor of class $s\mathcal O_P(1)$. On a complete pencil this has degree $s$. A comparison only on the good open must therefore account for its boundary zeros or poles; it cannot identify the trivial residue factors with $\mathcal O_P(1)$ without a correction.

## An irregular ambient does not repair the nef-big case

Each prescribed target has $q(T)=0$. This follows directly from $g_*\mathcal O_\Sigma=\mathcal O_T$ and the Leray injection

$$
H^1(T,\mathcal O_T)\hookrightarrow H^1(\Sigma,\mathcal O_\Sigma)=0.
\tag{36}
$$

Now let $X'$ be any smooth projective $K$-trivial threefold, without assuming strictness, and let $T\in|H'|$ be a Cartier member with $H'$ nef and big. Nef-big vanishing and duality give $H^1(X',-H')=H^2(X',-H')=0$. Its divisor sequence therefore identifies

$$
\boxed{H^1(T,\mathcal O_T)\simeq H^1(X',\mathcal O_{X'}).}
\tag{37}
$$

Consequently a realization of the prescribed $T$ has $q(X')=0$ automatically. In the universal canonical sequence, allowing irregularity would indeed insert an additional constant term $H^1(X',\mathcal O_{X'})\otimes\mathcal O$ after the ambient section quotient. Equation (37) makes that term zero in the actual proposed realization. Thus it cannot furnish the residue factors in (4).

No statement here treats an arbitrary non-nef ambient divisor as nef and big. Nor does the absence of an irregular realization construct a different Calabi–Yau cover or deformation.

The intrinsic collection, relative adjoint sheaf and contraction family are actual constructions. Their two lifting obstructions remove a crepant morphism with Cartier target section and an unchanged global ambient parameter family. They do not bound $s$ absolutely, resolve the divisorial boundary in (34), or rule out a more general birational, deformation or finite-cover mechanism.
