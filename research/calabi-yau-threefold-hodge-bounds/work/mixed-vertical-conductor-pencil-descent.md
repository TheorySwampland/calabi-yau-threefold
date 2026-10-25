# Mixed vertical conductor pencil descent

Date: 2026-10-25. Status: new scheme-theoretic extension theorem and atomic exclusion, pending separate mathematical review. A vertical genus-two pencil on the normalization of one multiplicity-one component extends to the entire actual anti-divisor, including a nonreduced complement. The proof uses the whole divisor's structure-sheaf vanishing and retains the full conductor and intersection schemes. The accepted atomic prime-degree floor makes the component's carried square greater than eight, so its pencil descends through the resolution. A new Bogomolov argument then excludes the resulting short pencil directly, without requiring a movable destabilizing divisor. Thus no genus-two component of carried fibre degree two remains in the actual atomic branch.

## Result

Let $U$ be the actual smooth strict projective Calabi–Yau threefold, let $L$ be its nef-big Cartier polarization, and write

$$
D=(z=0)\in|L|,\qquad D=P+Q,
\tag{1}
$$

where $P$ is prime with multiplicity one in $D$, and $Q>0$ is effective with no component equal to $P$. The complement $Q$ may be disconnected or nonreduced. Let

$$
S\xrightarrow{\sigma}\overline P\xrightarrow{\nu}P,
\qquad N=(\nu\sigma)^*(L|_P),\qquad W=N^2,
\tag{2}
$$

be the minimal resolution of the normalization, with its carried nef divisor. Suppose there is a connected-fibre morphism $p:S\to B$ to a smooth projective curve, with smooth general fibre $F$, such that

$$
g(F)=2,\qquad NF=2,\qquad W>8.
\tag{3}
$$

Assume the actual component adjunction has the form

$$
N=K_S+\Delta,\qquad \Delta\ge0,
\tag{4}
$$

where $\Delta$ contains the strict transform of the normalization conductor, with its actual multiplicities, and the pullback of $Q|_P$. These are the component-adjunction hypotheses used in the [mixed boundary calculation](lower-genus-fixed-curve-normality.md#mixed-support-with-lower-genus-component).

Then $B\simeq\mathbf P^1$, and $p$ extends to an actual morphism

$$
\boxed{f:D\longrightarrow\mathbf P^1,
\qquad f_*\mathcal O_D=\mathcal O_{\mathbf P^1}.}
\tag{5}
$$

In particular, $f$ has connected fibres. Its smooth general fibre is the original genus-two fibre, is disjoint from $Q$ and the nonnormal and singular loci of $P$, and has $L$-degree two. The invertible sheaf

$$
A=f^*\mathcal O_{\mathbf P^1}(1)
\tag{6}
$$

is generated on the whole scheme $D$ by the two pulled-back coordinate sections. A general member of this pencil is an effective Cartier divisor on $D$.

The condition $W>8$ is used only to make every resolution exceptional curve vertical. It can be replaced by that verticality assumption itself. The argument does not assume $H^1(P,\mathcal O_P)=0$, does not replace any conductor or intersection scheme by its reduction, and does not require the atomic rigidity statements $h^0(U,P)=h^0(U,Q)=1$.

In the actual atomic range, the [accepted prime-degree floor](bounded-chern-section-atomic-selector.md#the-actual-cover-is-atomic-outside-a-bounded-branch) states that every effective prime divisor $T\subset U$ satisfies

$$
L^2T\ge\delta,
\qquad \delta=h^0(U,L)-3=r-2>8.
\tag{7}
$$

Here $r=h^0(U,L)-1$ is the established cover notation. Thus $W=L^2P\ge\delta>8$ is automatic. The short-pencil obstruction proved below rules out (5) with fibre degree two. Consequently

$$
\boxed{\text{No actual atomic component has }g(F)=2\text{ and }NF=2.}
\tag{8}
$$

This exclusion does not require the rest of $D$ to be reduced, to be irreducible, or to carry lower-genus fibrations. The genus-two components of fibre degree three remain outside it.

The displayed extension proof treats the proper-component case $Q>0$. When $Q=0$, the whole divisor is integral and the existing [vertical conductor descent](vertical-conductor-pencil-descent.md) supplies the same whole-divisor pencil; the numerical obstruction below applies unchanged. Together these cover every component in (8).

## Partial normalization algebra

We first prove the extension statement independently of the surface resolution. Assume that $D=P+Q$ is as in (1), that

$$
H^0(D,\mathcal O_D)=\mathbf C,
\qquad H^1(D,\mathcal O_D)=0,
\tag{9}
$$

and that the normalization carries a morphism

$$
\overline p:\overline P\longrightarrow B,
\qquad \overline p_*\mathcal O_{\overline P}=\mathcal O_B.
\tag{10}
$$

Require the following subsets of $\overline P$ to have finite image under $\overline p$: the inverse image of the nonnormal locus of $P$, and the support of $\overline P\times_D Q$.

There is a finite morphism

$$
\eta:\overline P\amalg Q\longrightarrow D.
$$

Its structure-sheaf map is injective. Indeed, locally in the smooth ambient threefold, let $a$ and $b$ define $P$ and $Q$. Since $a$ is prime and does not divide $b$, one has $(a)\cap(b)=(ab)$. Thus $\mathcal O_D$ injects into $\mathcal O_P\oplus\mathcal O_Q$, and then into $\nu_*\mathcal O_{\overline P}\oplus\mathcal O_Q$. Define the actual coherent quotient by

$$
0\longrightarrow\mathcal O_D
\longrightarrow\nu_*\mathcal O_{\overline P}\oplus\mathcal O_Q
\longrightarrow\mathcal R\longrightarrow0.
\tag{11}
$$

Here and below the sheaves on $P$ and $Q$ are pushed forward to $D$. The support $K=\operatorname{Supp}\mathcal R$ is contained in the union of the nonnormal locus of $P$ and $P\cap Q$. Away from that union, $\eta$ is an isomorphism. The quotient in (11) keeps all nilpotent structure relevant to descent. The underlying local union identity is the usual fibre-product description of scheme gluing; compare [Stacks Project, Proposition 37.67.3](https://stacks.math.columbia.edu/tag/0ECH).

Since $\overline P$ is integral and projective, $H^0(\overline P,\mathcal O_{\overline P})=\mathbf C$. Taking cohomology of (11) and using (9) gives

$$
0\longrightarrow\mathbf C
\xrightarrow{c\mapsto(c,c)}
\mathbf C\oplus H^0(Q,\mathcal O_Q)
\longrightarrow H^0(D,\mathcal R)
\longrightarrow0.
\tag{12}
$$

Consequently inclusion of the second summand induces an isomorphism of vector spaces

$$
\boxed{j:H^0(Q,\mathcal O_Q)\xrightarrow{\ \sim\ }H^0(D,\mathcal R).}
\tag{13}
$$

No claim that $H^0(Q,\mathcal O_Q)=\mathbf C$ is needed. Its idempotents and nilpotents are retained in (13).

Choose an affine open $B^\circ\subset B$ containing the finite images in the hypothesis. Define

$$
D^\circ=D\setminus\nu\bigl(\overline p^{-1}(B\setminus B^\circ)\bigr),
\qquad \overline P^\circ=\overline p^{-1}(B^\circ).
\tag{14}
$$

The removed closed subset is disjoint from $Q$ and $K$. It lies where normalization is an isomorphism, so

$$
Q\cup K\subset D^\circ,
\qquad \eta^{-1}(D^\circ)=\overline P^\circ\amalg Q.
\tag{15}
$$

Because $K\subset D^\circ$, restriction identifies $H^0(D,\mathcal R)$ with $H^0(D^\circ,\mathcal R)$. Explicitly, a section on $D^\circ$ glues with zero on $D\setminus K$.

For $u\in\Gamma(B^\circ,\mathcal O_B)$, take the image $r(u)$ of $(\overline p^*u,0)$ in $\Gamma(D^\circ,\mathcal R)$, and view it as a global section using (15). By (13), there is a unique $a(u)\in H^0(Q,\mathcal O_Q)$ such that

$$
j(a(u))=-r(u).
\tag{16}
$$

The pair $(\overline p^*u,a(u))$ therefore lifts through (11) to a unique section $\widetilde u\in\Gamma(D^\circ,\mathcal O_D)$.

These lifts preserve sums, products and the unit. To see the required uniqueness directly, a section on $D^\circ$ with zero restriction to $\overline P^\circ$ would correspond to $(0,a)$ for a global $a\in H^0(Q,\mathcal O_Q)$ with $j(a)=0$. Equation (13) makes it zero. Thus two lifts with the same $\overline P^\circ$ restriction coincide; applying this to sums, products and $1$ proves that

$$
u\longmapsto\widetilde u
\quad\text{is a unital algebra homomorphism.}
\tag{17}
$$

It defines $D^\circ\to B^\circ$. On the open complement of $Q\cup K$, use the original morphism on $\overline P$ and the normalization isomorphism. The two maps agree on their overlap and glue to

$$
f:D\longrightarrow B,
\qquad f\nu=\overline p.
\tag{18}
$$

This is the desired scheme-theoretic extension. The corrections on $Q$ need not be scalar functions: their possible nilpotent parts are exactly what (16) supplies at a nonreduced intersection. Connectedness of the reduced intersection alone would not provide this compatibility.

## Pushforward and base

The restriction $f|_Q$ factors through the affine curve $B^\circ$. As $Q$ is projective, its global function algebra is finite dimensional, and its image in $B$ is finite. Thus outside finitely many points, $f$ agrees with $\overline p$.

Restriction to $\overline P$ and the unit give a split pair

$$
\mathcal O_B\longrightarrow f_*\mathcal O_D
\longrightarrow\overline p_*\mathcal O_{\overline P}=\mathcal O_B.
\tag{19}
$$

The kernel $\mathcal T$ of the second map is coherent and supported at finitely many points. Moreover $H^0(B,\mathcal T)=0$, since the restriction $H^0(D,\mathcal O_D)\to H^0(\overline P,\mathcal O_{\overline P})$ is the identity on $\mathbf C$. A coherent sheaf with finite support and no global sections is zero. Hence

$$
f_*\mathcal O_D=\mathcal O_B.
\tag{20}
$$

Stein factorization gives connected fibres. The Leray edge map injects $H^1(B,\mathcal O_B)$ into $H^1(D,\mathcal O_D)=0$, so $B\simeq\mathbf P^1$.

## Resolution exception

Return to (2)–(4). Since $F^2=0$, adjunction on the smooth genus-two fibre gives

$$
K_SF=2,\qquad \Delta F=NF-K_SF=0.
\tag{21}
$$

Every component of $\Delta$ is therefore vertical. In particular, this applies to the strict transform of the conductor and to the support of the pullback of $Q|_P$.

Let $E$ be a prime exceptional curve of $\sigma$ outside $\operatorname{Supp}\Delta$. Then $NE=0$ and $\Delta E\ge0$, so $K_SE\le0$. The exceptional intersection matrix is negative definite. Minimality of the resolution excludes a smooth rational exceptional $(-1)$-curve, and adjunction gives

$$
K_SE=2p_a(E)-2-E^2\ge0.
$$

It follows that

$$
K_SE=\Delta E=0,\qquad E\simeq\mathbf P^1,\qquad E^2=-2.
\tag{22}
$$

Put $F_0=F-(2/W)N$. Both $F_0$ and $E$ are orthogonal to the nef-big class $N$, and $F_0^2=-4/W$. Hodge index and Cauchy–Schwarz on $N^\perp$ imply

$$
(FE)^2=(F_0E)^2
\le(-F_0^2)(-E^2)=\frac8W<1.
\tag{23}
$$

Since $FE$ is a nonnegative integer, $FE=0$. Thus every exceptional curve is vertical, including those absent from $\Delta$. Each connected exceptional fibre is mapped to one point of $B$.

The graph of $(\sigma,p)$ now descends the pencil to $\overline p:\overline P\to B$: its projection to the normal surface $\overline P$ is proper, birational and has finite fibres, hence is a finite birational isomorphism. Since $\sigma_*\mathcal O_S=\mathcal O_{\overline P}$, one also has $\overline p_*\mathcal O_{\overline P}=\mathcal O_B$.

The inverse image of the nonnormal locus and the support of $\overline P\times_D Q$ have finite image under $\overline p$. Their curve components are vertical by (21), and the remaining support is zero dimensional. Hence the partial normalization extension applies.

The bound $W>8$ is substantive: (23) does not exclude a horizontal $(-2)$-curve when $W\le8$. If the original base has positive genus, rationality of $E$ already excludes its horizontality; otherwise an additional argument is required in this small-square range. No unconditional descent is asserted there.

## Actual vanishing and general fibre

The cohomological input (9) follows on the actual divisor from

$$
0\longrightarrow\mathcal O_U(-L)
\longrightarrow\mathcal O_U
\longrightarrow\mathcal O_D\longrightarrow0.
\tag{24}
$$

Strict Calabi–Yau vanishing gives $H^1(U,\mathcal O_U)=H^2(U,\mathcal O_U)=0$. Kawamata–Viehweg vanishing and Serre duality give $H^1(U,\mathcal O_U(-L))=H^2(U,\mathcal O_U(-L))=0$. Therefore $H^0(D,\mathcal O_D)=\mathbf C$ and $H^1(D,\mathcal O_D)=0$, even when $D$ is nonreduced.

Choose a general point of $B$ outside the finite images of $Q$, the conductor and all resolution exceptional curves. The fibre on $D$ is then unchanged from the smooth fibre $F$ on $S$. It is contained in the smooth locus of $D$, has genus two and $L$-degree two. The two sections of (6) generate it everywhere. For such a general point, its defining section is a nonzerodivisor on $D$: near the fibre this follows from smoothness, and away from the fibre the section is a unit. Thus the general fibre is an effective Cartier divisor on $D$.

## Atomic short-pencil obstruction

We prove a numerical obstruction that applies to the whole Cartier divisor, without any irreducibility hypothesis. Suppose a smooth projective threefold $U$ has a nef-big Cartier divisor $L$, and every effective prime divisor $T$ satisfies $L^2T\ge\delta>0$. Let $D\in|L|$ carry an invertible sheaf $A$ generated by two independent sections. Suppose a general section cuts out a smooth curve $C$ and put

$$
v=L^3,\qquad t=LC.
\tag{25}
$$

Then

$$
\boxed{v>4t\quad\Longrightarrow\quad t>\frac\delta2.}
\tag{26}
$$

With $i:D\hookrightarrow U$, form the elementary-transform kernel

$$
0\longrightarrow\mathcal E\longrightarrow\mathcal O_U^2
\longrightarrow i_*A\longrightarrow0
\tag{27}
$$

This kernel is locally free of rank two, including along the nonreduced part of $D$: locally one of the two generating coefficients is a unit modulo the Cartier equation. The exact sequence $0\to\mathcal O_D\to A\to A|_C\to0$ gives

$$
[\mathcal E]=[\mathcal O_U]+[\mathcal O_U(-L)]-[i_*(A|_C)],
\qquad c_1(\mathcal E)=-L,\quad c_2(\mathcal E)=[C].
\tag{28}
$$

If $v>4t$, the nef-polarization Bogomolov inequality makes $\mathcal E$ slope-unstable for $L^2$. We use precisely the accepted form in [the normalization-pencil criterion](reflexive-normalization-pencil-criterion.md#instability-for-the-nef-polarization), based on [Langer, *On boundedness of semistable sheaves*, Theorem 3.13, printed p.11](https://ems.press/content/serial-article-files/26645#page=11). Saturating a destabilizing rank-one subsheaf inside the locally free $\mathcal E$ gives an invertible subsheaf $\mathcal O_U(-B)$ with

$$
a:=L^2B<\frac v2.
\tag{29}
$$

The composition $\mathcal O_U(-B)\to\mathcal E\to\mathcal O_U^2$ supplies a nonzero section of $\mathcal O_U(B)$, so $B$ has an effective representative. This representative is nonzero. Otherwise $\mathcal O_U(B)$ would be trivial and the inclusion into $\mathcal O_U^2$ would be a nonzero constant vector; its image in $i_*A$ would be a nontrivial constant linear relation between the two independent generating sections. This is impossible. The prime-degree floor therefore gives

$$
0<\delta\le a<\frac v2.
\tag{30}
$$

The quotient by the saturated line inside $\mathcal E$ is torsion free of rank one and has the form $\mathcal I_Z\otimes\mathcal O_U(B-L)$, with $Z$ of codimension at least two. Its one-dimensional associated cycle is effective. Hence

$$
c_2(\mathcal E)=B(L-B)+[Z]_1,
\qquad t\ge a-LB^2.
\tag{31}
$$

Nef Hodge index applies to the arbitrary divisor class $B$ and gives

$$
LB^2\le\frac{(L^2B)^2}{L^3}=\frac{a^2}{v}.
\tag{32}
$$

Equations (30)–(32) yield

$$
t\ge a-\frac{a^2}{v}>\frac a2\ge\frac\delta2,
\tag{33}
$$

which proves (26).

Only saturation inside $\mathcal E$ is used. The composition into $\mathcal O_U^2$ may have a common divisorial factor, and $B$ need not be movable. These possibilities do not change its effectivity, its prime-degree lower bound, or (31)–(33). Thus the common-factor issue in the irreducible-divisor pencil lemma is bypassed by the actual atomic degree floor.

## Actual exclusion and remaining scope

For (5)–(6), the general curve has $t=2$. The actual cover has $v=L^3=2V\ge1460>8=4t$, and (7) gives $\delta>8$. Inequality (33) would require $2>\delta/2>4$, a contradiction. This proves (8). Together with the component adjunction restriction that a genus-two component has multiplicity one, it removes every genus-two degree-two component in the actual atomic range, including one in a mixed nonreduced anti-divisor.

The conclusion is an exclusion within the already selected atomic branch; it does not construct an ambient fibration or assume a movable destabilizer. Outside the prime-degree-floor hypothesis, the extension theorem still proves an actual whole-divisor pencil when $W>8$, but the separate ambient-fibration conclusion is not supplied here.

For a genus-two component with $NF=3$, equation (21) is replaced by $\Delta F=1$. A horizontal conductor or intersection component can remain, so the finite-image hypothesis needed for the partial normalization extension is not established. Those degree-three components and the lower-genus residual cases remain. The unrestricted Hodge-bound problem is not closed by this note.
