# Structure of an occupied Weil boundary ray

Batch-forty-one advance: the [vector-zero Atiyah map](vector-zero-atiyah-residue.md) excludes every regular occupied vector. Every such vector has an elliptic zero curve, and its full stack coefficient scheme carries at least ceil(ρ(Y)/2) twisted sections. Two vectors in the same actual Weil degree force a common zero curve and a noncanonical induced foliation. The occupied-ray and form-production problems remain open.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. This note combines the accepted boundary location theorem with a new mixed-twist Koszul argument. It uses the concurrent [actual-Weil boundary acyclicity theorem](weil-boundary-acyclicity-and-collar-obstruction.md) only where explicitly indicated. No foliation canonicity or global cover trivializing a non-torsion twist is assumed.

## Result

Keep the square-null-prime-free canonical endpoint and the notation of [the Weil-form boundary theorem](weil-form-boundary-twist.md):

$$
g:X\longrightarrow Y,\qquad
\alpha=D^2,\qquad
W=\mathbf RD\oplus\operatorname{rad}q_D,
\qquad
\mathcal F_D=\operatorname{Nef}(Y)\cap W.
$$

Thus $X$ is a smooth simply connected strict Calabi–Yau threefold, $Y$ is projective, $\mathbf Q$-factorial and canonical, $g$ is crepant, $K_Y\simeq\mathcal O_Y$, and $D$ is a nef Cartier divisor with $\nu(D)=2$, $c_2(X)g^*D=0$ and no effective positive multiple. Every prime divisor has strictly positive $D^2$-degree. The [Lorentz description](lorentz-radical-nef-face.md) gives

$$
AB=Q(A,B)D^2\quad(A,B\in W),
$$

with $Q$ of signature $(1,\dim W-1)$ and $D$ in the interior of its future cone $\mathcal F_D$.

For actual integral Weil classes, put

$$
S_p=\bigoplus_{[B]\in\operatorname{Cl}(Y),\,D^2B=0}
H^0(Y,\Omega_Y^{[p]}[B]),\qquad n_p=\dim S_p,
\qquad p=1,2.
\tag{1}
$$

Here $\Omega_Y^{[p]}[B]=(\Omega_Y^{[p]}\otimes\mathcal O_Y(B))^{**}$. The accepted theorem makes each occupied $B$ a nonzero nef boundary class of numerical dimension one and makes (1) finite. The new conclusions are:

* If any form is occupied, $Y$ has quotient singularities everywhere. Each isolated singularity is a cyclic quotient of odd order. Every occupied Weil degree has faithful local character there.
* The scalar coefficient zero scheme of any occupied form is empty or a pure Cohen–Macaulay curve with $D[Z]=\chi(\mathcal O_Z)=0$. Its reduced support is a disjoint union of the accepted $D$-null elliptic curves. On the formal uniformizing cover of each component, the actual twist restricts to a torsion line bundle.
* All occupied one-forms and two-forms have their numerical twist on one common boundary ray. Moreover

$$
\boxed{n_1\le1,\qquad
(n_1,n_2)\in\{(0,0),(1,0),(0,1),(1,1),(1,2)\}.}
\tag{2}
$$

* If $n_1=1$, its unique one-form has a nonempty elliptic zero set. Every occupied vector field preserves its full coefficient ideal. The twists of all occupied forms become torsion on each elliptic uniformizing curve of that zero set.
* If the isolated quotient orders are $r_y$ and $\delta=\rho(X)-\rho(Y)$, then

$$
\boxed{
\sum_y\frac{r_y-1}{2}\le\delta,
\qquad
\operatorname{lcm}_y(r_y)\le3^\delta.
}
\tag{3}
$$

The bound in (3) concerns the isolated local indices. It does not bound the Cartier indices along the ADE singular curves. The boundary branch and the form-free endpoint are not excluded.

## Mixed differential vanishing along the original divisor

The distinction from the interior argument is that the common large twist is $kD$. A boundary class need not be $1$-ample.

Let $B$ be any integral Weil divisor with numerical class in $W$, and choose $r>0$ such that $A=rB$ is Cartier. No positivity of $B$ is required in this paragraph. Write

$$
F_{p,s}=\Omega_Y^{[p]}[sB],
\qquad d=c_1(\mathcal O_Y(D)),\qquad a=c_1(\mathcal O_Y(A)),
\qquad 0\le p\le3.
$$

For $p=0,3$, this is the divisorial sheaf $\mathcal O_Y(sB)$. Let $\tau$ be the singular Todd transformation. The bivariate polynomial

$$
P_p(x,z)=\deg\left[\exp(xd+za)\cap\tau(\Omega_Y^{[p]})\right]_0
\tag{4}
$$

vanishes identically: for every pair of integers $(k,j)$ it is $\chi(Y,\Omega_Y^{[p]}(kD+jA))$, and the accepted [Cartier null-twist Euler identity](null-form-koszul-isolated-defect.md#acyclicity-for-every-fixed-null-twist) makes this zero. Both Cartier classes lie in $W$.

Define

$$
\Delta_{p,s}=\tau(F_{p,s})
-\exp\left(\frac sr a\right)\cap\tau(\Omega_Y^{[p]}).
\tag{5}
$$

The restrictions agree on $Y_{\mathrm{reg}}$. Chow localization therefore supports $\Delta_{p,s}$ on $\operatorname{Sing}Y$, in dimensions at most one. Every singular curve is $D$-null. Consequently the actual Cartier twist formula gives

$$
\begin{aligned}
\chi(Y,F_{p,s}(kD))
&=P_p\left(k,\frac sr\right)
+\deg(\Delta_{p,s})_0
+k\deg\bigl(d\cap(\Delta_{p,s})_1\bigr)\\
&=\deg(\Delta_{p,s})_0
=\chi(Y,F_{p,s}).
\end{aligned}
\tag{6}
$$

In particular, the isolated singular contribution has been retained, not assumed zero.

For $p=1,2$, the finite-total-Weil-section theorem kills $H^0(Y,F_{p,s}(kD))$ for $k\gg0$: the classes $sB+kD$ are distinct null degrees. For $p=0,3$, a nonzero scalar section of a null Weil class would trivialize that class, since it cannot have a nonzero effective divisor. At most one value of $k$ can make $sB+kD$ numerically zero. Thus the same eventual degree-zero vanishing holds in every case.

The accepted $1$-ampleness of $D$ kills cohomology in degrees at least two for $k\gg0$. Hence (6) gives

$$
\chi(Y,F_{p,s})\le0.
\tag{7}
$$

The [Gorenstein local-duality defect identity](reflexive-cotangent-duality-defect.md#local-duality-defect) applies to these reflexive sheaves. Their only possible positive sheaf Ext is a finite-support sheaf $Q_{p,s}=\mathcal Ext^1(F_{p,s},\mathcal O_Y)$, and

$$
F_{p,s}^*\simeq F_{3-p,-s},\qquad
\chi(Y,F_{p,s})+\chi(Y,F_{3-p,-s})
=\operatorname{length}Q_{p,s}\ge0.
\tag{8}
$$

Both terms on the left are nonpositive by (7). They are therefore zero and $Q_{p,s}=0$. We obtain

$$
\boxed{
F_{p,s}\text{ is maximal Cohen–Macaulay},\qquad
H^i(Y,F_{p,s}(kD))=0\quad(k\gg0,\ 0\le i\le3).
}
\tag{9}
$$

The threshold may depend on the fixed $p,s,B$. This proves mixed asymptotic acyclicity, not acyclicity of $F_{p,s}$ itself. In particular, this step does not use the concurrent boundary scalar theorem.

## The full coefficient zero scheme

Let $\sigma$ be an occupied one-form of Weil degree $B$, or let $v$ be the twisted vector field corresponding to an occupied two-form. Define the ordinary scalar image ideal by

$$
\mathcal I=
\begin{cases}
\operatorname{im}\bigl(T_Y[-B]\xrightarrow{\sigma}\mathcal O_Y\bigr),&p=1,\\
\operatorname{im}\bigl(\Omega_Y^{[1]}[-B]\xrightarrow{\iota_v}\mathcal O_Y\bigr),&p=2.
\end{cases}
\tag{10}
$$

Set $Z=V(\mathcal I)$ with its full scheme structure. Absence of divisorial zeros gives $\dim Z\le1$.

For the vector field use the reflexive complex

$$
\mathcal O_Y(-3B)\longrightarrow\Omega_Y^{[2]}[-2B]
\longrightarrow\Omega_Y^{[1]}[-B]\longrightarrow\mathcal O_Y;
\tag{11}
$$

for the one-form interchange $\Omega_Y^{[1]}$ and $\Omega_Y^{[2]}$. These are the scalar-final Koszul complexes already constructed in the boundary location theorem. Their last cokernel is $\mathcal O_Z$, and every homology sheaf is supported on $Z$. To recall the singular-point issue, wherever (10) is a unit ideal a local oppositely twisted partner pairs to one. Its contraction or wedge gives a contracting homotopy on the smooth locus, and all homotopy identities extend between the reflexive terms. No noninvertible tensor operation is applied to an exact complex.

Now tensor (11) by the Cartier line bundle $\mathcal O_Y(kD)$. The four actual degrees are

$$
kD-3B,\quad kD-2B,\quad kD-B,\quad kD.
\tag{12}
$$

All four terms are acyclic for $k\gg0$ by (9). The homology sheaves have cohomology only in degrees zero and one, so their spectral sequence degenerates. In particular,

$$
H^i(Z,\mathcal O_Z(kD))=0\qquad(k\gg0,\ i\ge0).
\tag{13}
$$

A finite-support subsheaf of $\mathcal O_Z$ would contradict its degree-zero vanishing. Thus $Z$ is empty or pure Cohen–Macaulay of dimension one. Its Euler polynomial gives

$$
D[Z]=0,\qquad\chi(\mathcal O_Z)=0.
\tag{14}
$$

Every irreducible component is therefore an actual $D$-null curve. The accepted null-curve theorem makes the reduced support a disjoint union of smooth elliptic curves, each entirely in $Y_{\mathrm{reg}}$ or in the constant ADE singular locus. These curves avoid every isolated singular point. This argument controls the whole coefficient scheme, not just its reduced support.

## Quotient chart and elliptic restriction

At any isolated singular point $y$, equation (14) gives $\mathcal I_y=\mathcal O_{Y,y}$. Choose a local Cartier-index cover of $B$. It is finite, cyclic and quasi-étale, is klt, and trivializes the pulled-back twist. Since $y$ is isolated, its possible singularities are isolated too. The unit pairing in (10) pulls back to a pairing of an ordinary reflexive one-form with an ordinary vector field.

The accepted isolated klt pairing lemma forces this cover to be smooth. This is the same local-index argument as in [the previous theorem](weil-form-boundary-twist.md#an-isolated-point-acquires-a-smooth-cyclic-cover), now valid for the boundary branch because (12) replaced the unavailable large boundary twist. Hence every isolated singularity of $Y$ is a cyclic quotient. The other singularities already have ADE quotient charts.

Let $\pi:\mathcal Y\to Y$ be the resulting smooth canonical stack and let $\mathcal L_B=\mathcal O_{\mathcal Y}(B)$. The form lifts to the corresponding ordinary twisted tensor on $\mathcal Y$. Exact invariants on each quotient chart identify the pushforward of its coefficient ideal with (10). If $\mathcal Z$ is its zero scheme, then

$$
\pi_*\mathcal O_{\mathcal Z}=\mathcal O_Z,
\tag{15}
$$

and its reduced image is exactly $Z_{\mathrm{red}}$.

Let $C$ be one of these elliptic support curves. Since $D$ is interior and $B$ is in the nef face, $uD-B$ is nef for some $u>0$; hence $BC=0$. In the smooth case use $C$ itself. In the ADE case use the accepted finite étale formal uniformization with central curve $f:C'\to C$. Its ambient conormal is semistable of degree zero with trivial determinant.

The lifted section vanishes along $C'$ and has no divisorial zero. The [formal elliptic zero-twist theorem](elliptic-zero-twist-torsion.md) and its [ADE extension](ade-curve-twist-torsion.md) therefore give

$$
\boxed{\mathcal L_B|_{C'}\text{ is torsion}.}
\tag{16}
$$

Their assertion permits arbitrary vanishing order and nonreduced zero schemes. If $rB$ is Cartier, (16) and the norm along $f$ imply that $\mathcal O_C(rB)$ is torsion. Unlike for an interior twist, this is not a contradiction by itself.

## A single one-form

The finite-section theorem identifies $n_p$ with the generic dimension of its homogeneous span. Pairing any one-form of degree $B$ with any vector field of degree $C$ gives a scalar section of $\mathcal O_Y(B+C)$. Its degree is a sum of nonzero future nef classes, so it is nonzero numerically and has no section. Thus all such pairings vanish and

$$
n_1+n_2\le3.
\tag{17}
$$

Three independent forms of either exterior degree would likewise give a forbidden scalar determinant. Hence $n_p\le2$.

Suppose there are two independent one-forms $\alpha,\beta$ of degrees $B_1,B_2$. Their nonzero wedge is an occupied two-form of degree $B_1+B_2$. All three degrees are boundary classes. Strict convexity of the future Lorentz cone then gives

$$
\mathbf R_{>0}B_1=\mathbf R_{>0}B_2.
\tag{18}
$$

The [weighted full-connection argument](null-twisted-foliation-patterns.md#two-one-forms-force-independent-twist-classes) extends to actual Weil degrees as follows. Choose coprime positive integers $a,b$ with $bB_1\equiv aB_2$. A numerically trivial Weil class is torsion here: some multiple is a numerically trivial Cartier class, and the accepted Picard injection into $X$ makes that Cartier class trivial. Therefore

$$
T=bB_1-aB_2
\quad\text{is a torsion Weil class}.
$$

Choose integers $u,v$ with $au+bv=1$ and put $P=uB_1+vB_2$. As actual Weil classes,

$$
B_1=aP+vT,\qquad B_2=bP-uT.
\tag{19}
$$

The class $P$ is a nonzero nef class on the same ray. On $Y_{\mathrm{reg}}$, all these divisorial sheaves are line bundles. Choose flat local frames for the torsion bundle $T$. The coefficient forms of $\alpha,\beta$ then change by $z^a\zeta_1,z^b\zeta_2$, where $z$ is a transition function of $P$ and the $\zeta_i$ are locally constant roots of unity.

Each one-form is integrable: its Frobenius obstruction is a scalar section of twice its null degree, and hence zero. The weighted expression

$$
a\alpha\wedge d\beta+b\beta\wedge d\alpha
\tag{20}
$$

transforms by the transition function of $B_1+B_2$, because the derivatives of $z$ cancel and those of $\zeta_i$ vanish. It is another forbidden scalar section, and is zero.

On the rank-two locus, complete $\alpha,\beta$ to a coframe and write

$$
d\alpha=p\alpha\wedge\beta+q\alpha\wedge\gamma,
\qquad
d\beta=s\alpha\wedge\beta+t\beta\wedge\gamma.
$$

Equation (20) gives $at=bq$. Therefore the uniquely determined form

$$
\eta=\frac sb\alpha-\frac pa\beta-\frac qa\gamma
\tag{21}
$$

satisfies $d\alpha=a\eta\wedge\alpha$ and $d\beta=b\eta\wedge\beta$. Uniqueness makes it independent of the auxiliary coframe. The wedge has no divisorial zero, so Hartogs extends $\eta$ through its omitted codimension-two subset of $Y_{\mathrm{reg}}$. Its transition rule is

$$
\eta\longmapsto\eta+d\log z.
$$

This is a holomorphic connection on $\mathcal O_Y(P)|_{Y_{\mathrm{reg}}}$. Restrict to a smooth general complete-intersection curve avoiding $\operatorname{Sing}Y$. A line bundle with a holomorphic connection on a complete curve has degree zero, by the residue theorem applied to a meromorphic section. Here the degree is a positive multiple of $PH^2>0$. This contradiction proves

$$
\boxed{n_1\le1.}
\tag{22}
$$

No torsion-free assumption on $\operatorname{Cl}(Y)$ was needed.

## A mixed pair preserves the elliptic zero curve

We now use the concurrent [boundary scalar theorem](weil-boundary-acyclicity-and-collar-obstruction.md#result), specifically

$$
H^1(Y,\mathcal O_Y(-B))=0
\tag{23}
$$

for every occupied boundary degree $B$.

First, an occupied one-form cannot be regular on $\mathcal Y$. If it were regular, its normal bundle would be $\mathcal L_B$ and its conormal bundle $\mathcal L_B^{-1}$. The Bott partial connection says that the Atiyah class $c_1(\mathcal L_B)$ lifts through

$$
H^1(\mathcal Y,\mathcal L_B^{-1})
\longrightarrow H^1(\mathcal Y,\Omega^1_{\mathcal Y}).
$$

Exact coarse pushforward and (23) make the first group zero. The resulting holomorphic connection on $\mathcal L_B$ would have degree zero on a general complete-intersection curve in $Y_{\mathrm{reg}}$, contradicting $BH^2>0$. Thus the one-form has a nonempty elliptic zero set.

Let $\alpha$ be this one-form of degree $B$ and let $v$ be any occupied vector field of degree $C$. Their scalar pairing is zero. On a smooth stack chart, trivialize both twisting line bundles. Integrability gives

$$
\alpha(v)=0,\qquad
\alpha\wedge d\alpha=0
\quad\Longrightarrow\quad
\mathcal L_v\alpha=\iota_vd\alpha=h\alpha
\tag{24}
$$

where $\alpha\ne0$. The function $h$ is holomorphic there. Since the coefficient zero set has codimension at least two, Hartogs extends $h$ holomorphically across it. In local coordinates, (24) implies

$$
v(\alpha_i)=h\alpha_i-\sum_j\alpha_j\,\partial_i v_j.
\tag{25}
$$

Thus $v$ preserves the actual coefficient ideal of $\alpha$. In characteristic zero it also preserves its radical; equivalently its local flow preserves the reduced zero set. This assertion is unchanged by local changes of the twisting frames.

Take any elliptic component and its formal uniformizing curve $C'$. The restricted vector field is tangent to $C'$. If it is nonzero there, it is a nonzero section of

$$
T_{C'}\otimes\mathcal L_C|_{C'}\simeq\mathcal L_C|_{C'}.
$$

The line bundle has degree zero, so it is trivial. If the vector field vanishes along $C'$, the formal zero-twist theorem instead makes $\mathcal L_C|_{C'}$ torsion. Together with (16), this proves

$$
\mathcal L_B|_{C'}\text{ and }\mathcal L_C|_{C'}
\quad\text{are both torsion}.
\tag{26}
$$

If $B,C$ were on distinct boundary rays, $B+C$ would be interior. Choose $r>0$ with $A=r(B+C)$ Cartier. It is nef of numerical dimension two and has the same null curves as $D$. The [interior restriction argument](weil-form-boundary-twist.md#rebase-an-interior-twist) proves that $\mathcal O_C(A)$ is nontorsion on every actual null elliptic curve: scalar acyclicity and $1$-ampleness give $H^1(C,\mathcal O_C(kA))=0$ for all large $k$.

But (26) makes $f^*\mathcal O_C(A)$ torsion, and its norm makes $\mathcal O_C(A)$ torsion, a contradiction. Therefore every vector degree shares the one-form's boundary ray.

This separates the new geometry from its cohomological input: without (23), a mixed pair on distinct boundary rays would force the one-form to be regular and hence produce a nonzero class in $H^1(Y,\mathcal O_Y(-B))$. The boundary scalar theorem excludes exactly that alternative.

## The remaining pattern

If there are two independent vector fields of degrees $C_1,C_2$, their wedge is a nonzero one-form of the actual degree $C_1+C_2$. It must be a boundary degree. Strict convexity again gives

$$
\mathbf R_{>0}C_1=\mathbf R_{>0}C_2,
\qquad
S_1=\mathbf C\cdot\iota_{v_2}\iota_{v_1}\Omega.
\tag{27}
$$

Equations (17), (22), (26) and (27) prove (2), and prove that every occupied degree shares one numerical boundary ray. In the case $(1,2)$, the one-form degree is exactly $C_1+C_2$ in $\operatorname{Cl}(Y)$, including any torsion summands. Two vector sections may still occupy the same actual Weil degree.

For a finite collection of occupied classes on this ray, one can choose an actual Weil class $P$ and positive integers $a_i$ such that each occupied class is $a_iP+T_i$ with $T_i$ torsion. This retains the torsion data; it does not replace the actual divisorial sheaves by their numerical classes.

If $n_1=1$, all vector fields preserve its full zero ideal by (25), and (26) applies to every one of them on every elliptic component. This gives the claimed common torsion restriction along the nonempty zero set. If $(n_1,n_2)=(0,1)$, the argument does not prove that the vector field has a zero.

## Odd isolated index and exceptional divisor cost

Fix an isolated singularity $y$ on an occupied endpoint. Its smooth cyclic chart can be written, after analytic linearization, as

$$
(Y,y)\simeq(\mathbf C^3/\mu_r,0),
\qquad
\zeta\cdot(x_1,x_2,x_3)
=(\zeta^{a_1}x_1,\zeta^{a_2}x_2,\zeta^{a_3}x_3).
\tag{28}
$$

The cover is étale off the origin. Hence every $a_i$ is a unit modulo $r$: otherwise a nonidentity group element fixes a punctured coordinate axis. The trivial canonical bundle gives

$$
a_1+a_2+a_3\equiv0\pmod r.
\tag{29}
$$

If $r$ were even, the three units would be odd and their sum could not be zero modulo two. Thus $r$ is odd.

Every occupied form has zero scheme avoiding $y$, so its lift has a nonzero value at the origin. The characters of the cotangent representation are the negatives of the $a_i$; by (29), its exterior-square characters are the $a_i$. All are faithful. A nonzero invariant value after twisting therefore requires the twisting character to be faithful too. Under the local Weil-class/character correspondence, this says

$$
\boxed{\operatorname{ind}_y(B)=r
\quad\text{for every occupied degree }B.}
\tag{30}
$$

In particular, an occupied degree that is Cartier at $y$ is impossible. If any occupied form has a globally Cartier twist, $Y$ has no isolated singularity.

There are at least $(r-1)/2$ exceptional prime divisors on $X$ over $y$. Here is a direct valuation count. The toric lattice of (28) is

$$
N=\mathbf Z^3+\mathbf Z\frac1r(a_1,a_2,a_3).
$$

For $1\le k<r$, set

$$
w_k=\left(\left\{\frac{ka_1}{r}\right\},
\left\{\frac{ka_2}{r}\right\},
\left\{\frac{ka_3}{r}\right\}\right).
\tag{31}
$$

All coordinates are strictly between zero and one, and their sum is an integer, either one or two. The pair $k,r-k$ has complementary sums, because $w_{r-k}=(1,1,1)-w_k$. Since $r$ is odd, exactly $(r-1)/2$ of these points have coordinate sum one.

Each such point is primitive in $N$: the coordinate-sum functional is integral on $N$, so a height-one point cannot be a positive integral multiple of another lattice point. The cyclic toric discrepancy calculation is given explicitly in [Ito–Reid, *The McKay correspondence for finite subgroups of SL(3,C)*, §2.4, p. 6](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/IR.pdf#page=6). Its toric divisorial valuation has discrepancy

$$
\operatorname{discrep}_Y(w_k)
=\sum_i(w_k)_i-1=0,
$$

and its center is $y$. These valuations are distinct. Every discrepancy-zero valuation must be represented by a prime divisor on the smooth crepant $X$. Indeed, a valuation exceptional over the smooth $X$ has strictly positive discrepancy, and crepancy identifies that discrepancy with its discrepancy over $Y$. This argument can be applied on the analytic quotient chart; the resulting prime centers in the projective fibre over $y$ are algebraic.

Exceptional prime divisor classes are linearly independent relative to the $\mathbf Q$-factorial target, by the negativity lemma. Their total number is at most $\delta$. Summing the preceding count gives the first inequality in (3). Finally, for every odd $r\ge3$,

$$
r\le3^{(r-1)/2}.
$$

Therefore

$$
\operatorname{lcm}_y(r_y)
\le\prod_y r_y
\le3^{\sum_y(r_y-1)/2}
\le3^\delta,
$$

as claimed. This is an isolated-index cost forced by occupancy, rather than a bound for all Weil classes on an arbitrary canonical endpoint.

## Remaining issue

The new argument leaves one occupied nef numerical-dimension-one ray, or no occupied form at all. A one-form forces a nonempty elliptic zero scheme with common torsion restrictions, and a sole vector field may still be regular. No argument here turns those torsion restrictions into a global section of the boundary twist, proves the foliation canonical, or supplies a tensor on the form-free endpoint. Those are the remaining geometric tasks.
