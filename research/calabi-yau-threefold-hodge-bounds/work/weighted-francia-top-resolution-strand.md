# Weighted Francia top resolution strand

Date: 2026-10-27. Status: new consequence of the accepted full weighted quartic count, pending separate mathematical review. The entire highest-weight Tor strand is determined by the primitive quartic space. Its top first syzygies have no compatible constant cotangent value, improving the full obstruction cutoff by one. Automatic integration, moving-curve multiplication, and parameter variation then eliminate actual weight-minus-six tangents. No tangent existence or absolute volume bound is inferred.

## Result

Use the actual nonfibred minimum-selector ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad
V=H^3\ge730,\qquad r=\dim R_1,\qquad c=c_2(X)H,
\qquad r=\frac{2V+c}{12}.
\tag{1}
$$

The accepted [full weighted equality](endpoint-exceptional-point-equality.md#result) gives

$$
W=\frac{R_4}{R_1R_3+R_2R_2},\qquad
w=\dim W=\sum_F b_F,\qquad
2w\le10+V-3r.
\tag{2}
$$

Let \(R=P/I\) be its minimal weighted polynomial presentation, and put \(\beta_{p,j}(R)=\dim\operatorname{Tor}_p^P(R,\mathbf C)_j\). For every \(p\ge1\),

$$
\boxed{\operatorname{Tor}_p^P(R,\mathbf C)_j=0
\quad\text{if }j>4p+4,}
\tag{3}
$$

and the natural quotient onto \(\mathbf C\oplus W\), with \(W^2=0\) and \(W\) in weight four, identifies

$$
\boxed{
\operatorname{Tor}_p^P(R,\mathbf C)_{4p+4}
\simeq
\frac{W\otimes\bigwedge^pW}
{\operatorname{im}(\bigwedge^{p+1}W)},\qquad
\beta_{p,4p+4}(R)=p\binom{w+1}{p+1}.
}
\tag{4}
$$

The alternating map in the denominator sends \(v_0\wedge\cdots\wedge v_p\) to \(\sum_i(-1)^iv_i\otimes v_0\wedge\cdots\widehat v_i\cdots\wedge v_p\). In particular,

$$
\boxed{\beta_{1,7}(R)=\mu_3w,\qquad
\beta_{1,8}(R)=\binom{w+1}{2},\qquad
\beta_{2,12}(R)=2\binom{w+1}{3},}
\tag{5}
$$

where \(\mu_3=\dim(R_3/R_1R_2)\) is the original ring's primitive cubic count.

For the absolute cotangent cohomology of the full affine cone, the stronger conclusion is

$$
\boxed{T_R^2(-m)=0\qquad(m\ge12).}
\tag{6}
$$

Thus every weight-minus-six direction automatically integrates under the established intrinsic extension theorem. On the actual large-volume source, this integration and the additional moving-curve argument below give

$$
\boxed{T_R^1(-m)=0\qquad(m\ge6).}
\tag{7}
$$

For weight six, sextic constants are first excluded by the Hilbert numerator, septic linear values by a new multiplication-rank estimate, and octic quadratic values by the accepted radical localization with varying parameters. The higher weights use their already established vanishing. Formula (5) alone is not substituted for these compatibility arguments.

The Tor and obstruction statements use precisely quartic generation, an actual regular parameter sequence of weights \((1,1,2,2)\), and the accepted multiplication identity \(Q_5=Q_1Q_4\) in its Artin quotient. Tangent vanishing also uses the actual moving-curve restrictions and the budget (2). Neither argument imposes freeness of the first system or reducedness of its fixed curve.

## The actual Artin multiplication input

Choose the regular sequence and write

$$
Q=R/(s_1,s_2,\theta_1,\theta_2),\qquad
\deg(s_1,s_2,\theta_1,\theta_2)=(1,1,2,2).
\tag{8}
$$

The ring \(Q\) is Gorenstein with socle \(Q_6\simeq\mathbf C\), and vanishes above weight six. The [actual moving-curve argument](free-double-quartic-generation.md#two-quadratic-parameters), already retained in the [mixed Artin calculation](no-francia-cubic-embedding-and-obstruction-window.md#the-actual-mixed-artin-algebra), proves

$$
(\operatorname{ann}_Q Q_1)_1=0,\qquad
\boxed{Q_5=Q_1Q_4.}
\tag{9}
$$

This is a source-specific multiplication statement, not an inference from the Hilbert vector. For any nonzero \(\ell\in Q_1\), the socle pairing also gives

$$
Q_6=\ell Q_5.
\tag{10}
$$

Write \(U_j\) for the variable space of \(P\) of weight \(j\), for \(1\le j\le4\). These same variables give a possibly nonminimal presentation of \(Q\). Parameters of weights at most two do not change the primitive quartic quotient, so \(U_4\simeq W\).

Killing all generators of weights one, two, and three gives the actual quotient

$$
R/(R_1,R_2,R_3)
=Q/(Q_1,Q_2,Q_3)
\simeq A_W:=\mathbf C\oplus W,
\qquad W^2=0.
\tag{11}
$$

Indeed the killed ideal contains the parameter sequence, and every product of two surviving quartics has weight eight, above the socle of \(Q\).

## Cancel every Koszul term above the extreme strand

Use the weighted variable Koszul complex

$$
K_\bullet(Q)=Q\otimes\bigwedge^\bullet
(U_1\oplus U_2\oplus U_3\oplus U_4).
\tag{12}
$$

The largest possible weight in \(K_p(Q)\) is \(4p+6\). In that weight every exterior variable is quartic and the coefficient belongs to \(Q_6\). Equation (10) makes each term a boundary after adjoining a linear exterior variable with coefficient in \(Q_5\). Every unwanted coefficient has weight at least nine and is zero.

In weight \(4p+5\), the possibilities are a \(Q_5\) coefficient with all exterior variables quartic, or a \(Q_6\) coefficient with one cubic exterior variable and the others quartic. The former is a boundary by (9), adjoining a linear variable with coefficient in \(Q_4\); the latter is a boundary by (10). Again the unwanted coefficients lie above weight six. The introduced linear variable cannot repeat any existing exterior variable in these terms.

Consequently

$$
\operatorname{Tor}_p^P(Q,\mathbf C)_j=0
\qquad(j>4p+4).
\tag{13}
$$

This argument works for every homological degree \(p\), not only equations and first syzygies.

## Identify the whole extreme strand

In weight \(4p+4\), every element of \(K_p(Q)\) is a cycle: the maximum weight in \(K_{p-1}(Q)\) is \(4p+2\). Its possible coefficients and exterior variables are

* \(Q_4\), with all variables quartic;
* \(Q_5\), with one cubic and the others quartic;
* \(Q_6\), with one quadratic or two cubics and the others quartic.

The \(Q_6\) terms are boundaries by (10), and the \(Q_5\) terms are boundaries by (9), using a new linear exterior variable as above. Thus only \(Q_4\otimes\bigwedge^pU_4\) remains.

Its coefficients in \(Q_1Q_3\) are boundaries obtained by adjoining a linear variable with coefficient in \(Q_3\). Coefficients in \(Q_2Q_2\) reduce to boundaries by adjoining a quadratic variable with coefficient in \(Q_2\); the additional terms have a quadratic exterior variable and socle coefficient, which have already been removed. Products involving two linear factors are included in \(Q_1Q_3\). Therefore every class has a representative in

$$
W\otimes\bigwedge^pW.
\tag{14}
$$

The quotient map \(Q\to A_W\) is a chain map of the variable Koszul complexes. In the same weight, the only boundaries of \(K_p(A_W)\) are precisely the images of

$$
1\otimes\bigwedge^{p+1}W
\longrightarrow W\otimes\bigwedge^pW.
\tag{15}
$$

Every such boundary also lifts to the identical boundary in \(K_\bullet(Q)\). The preceding reduction and this natural quotient prove

$$
\operatorname{Tor}_p^P(Q,\mathbf C)_{4p+4}
\xrightarrow{\ \sim\ }
\operatorname{Tor}_p^P(A_W,\mathbf C)_{4p+4}
\simeq\frac{W\otimes\bigwedge^pW}{\operatorname{im}(\bigwedge^{p+1}W)}.
\tag{16}
$$

Exterior multiplication composed with (15) is multiplication by \(p+1\), so (15) is injective over \(\mathbf C\). The dimension is

$$
w\binom wp-\binom w{p+1}
=p\binom{w+1}{p+1}.
\tag{17}
$$

Thus (16) specifies the natural quotient structure, as well as its dimension.

## Transfer the extreme strand to the full ring

Tensor a minimal \(P\)-free resolution of \(R\) with the Koszul complex of the regular sequence (8). The resulting resolution of \(Q\) remains minimal, since every differential entry has positive weight. Consequently

$$
\operatorname{Tor}_p^P(Q,\mathbf C)
\simeq
\bigoplus_{J\subseteq\{1,2,3,4\}}
\operatorname{Tor}_{p-|J|}^P(R,\mathbf C)(-d_J),
\qquad d_J=\sum_{j\in J}d_j,
\tag{18}
$$

where \((d_1,d_2,d_3,d_4)=(1,1,2,2)\). The empty-set summand is the natural map induced by \(R\to Q\). It first gives (3) from (13).

If \(|J|=k>0\) and \(p-k\ge1\), the largest weight in the corresponding summand is at most

$$
4(p-k)+4+2k<4p+4.
\tag{19}
$$

If \(p-k=0\), that summand has only the parameter shift \(d_J\le2p\), also below the target weight. Thus no nonempty parameter summand contributes to \(4p+4\). Equations (16)–(19) prove (4)–(5) for \(R\), including the asserted natural map to \(A_W\).

## The septic relation count

Parameters of weights at most two preserve the primitive cubic quotient, so put

$$
C_3=R_3/(R_1R_2)=Q_3/(Q_1Q_2),\qquad \dim C_3=\mu_3.
\tag{20}
$$

The socle pairing identifies

$$
U=(\operatorname{ann}_Q(Q_1,Q_2))_2\simeq W^*,\qquad
V_3=(\operatorname{ann}_Q Q_1)_3\simeq C_3^*.
\tag{21}
$$

For example, the first space is the orthogonal complement in \(Q_2\) of \(Q_1Q_3+Q_2Q_2\subset Q_4\). The second is the orthogonal complement of \(Q_1Q_2\subset Q_3\).

Dualize the variable Koszul complex using its exterior pairing and the socle trace. The dual of first homology in internal weight seven consists of arrays

$$
b_x\in Q_0,\qquad b_y\in Q_1,\qquad
b_z\in Q_2,\qquad b_w\in Q_3,
\tag{22}
$$

indexed by variables of weights one, two, three, and four, satisfying \(v b_{v'}-v'b_v=0\) for every pair of variables. There are no boundaries, since their coefficient space is \(Q_{-1}=0\).

Two independent linear classes force every scalar \(b_x\) to vanish. Then (9) forces every \(b_y\) to vanish. The linear and quadratic equations put each \(b_z\) in \(U\), while the linear equations put each \(b_w\) in \(V_3\). The quadratic–quartic equations are automatic: \(b_wQ_2\subset Q_5\) annihilates \(Q_1\), and the perfect \(Q_5\)–\(Q_1\) pairing makes that product zero. The cubic–cubic equations vanish by the same pairing, since \(UQ_1=0\).

The only remaining equations pair a primitive cubic with a quartic:

$$
z_i b_{w_j}=w_j b_{z_i}\quad\text{in }Q_6.
\tag{23}
$$

Through (21), they identify the two rectangular arrays with a single element of \(C_3^*\otimes W^*\). Thus \(\beta_{1,7}(Q)=\mu_3w\). The new first-Tor summands from the parameter sequence have only weights one and two, so

$$
\boxed{\beta_{1,7}(R)=\mu_3w.}
\tag{24}
$$

The exact monomials \(z_iw_j\) represent a basis of this minimal septic space in \(Q\). Indeed quotient further by \(Q_1,Q_2\). Equations (9)–(10) identify the result with \(\mathbf C\oplus C_3\oplus W\), with all products of positive-degree elements zero. Its minimal septic relations are precisely the \(z_iw_j\). Their classes in the original quotient are therefore independent, and the count proves that they span.

## The top first syzygy has no constant cotangent value

Work first in \(Q\), and choose quartic variable lifts \(w_1,\ldots,w_w\). Since \(Q_8=0\), the polynomials

$$
F_{ij}=w_iw_j\qquad(1\le i\le j\le w)
\tag{25}
$$

are exact relations. Their classes are a basis of the minimal weight-eight relation space by (16) with \(p=1\). Complete them by relation generators of lower weights.

The natural identification for \(p=2\) says that the degree-twelve first syzygies, modulo multiples of lower-degree first syzygies, are spanned by the exact syzygies

$$
S_{i,j;k}=w_i[F_{jk}]-w_j[F_{ik}].
\tag{26}
$$

Here \([F]\) denotes the corresponding basis vector in the free relation module, with \(F_{ij}=F_{ji}\). Their images are the usual generators of the quotient \((W\otimes\bigwedge^2W)/\bigwedge^3W\) in (16).

Let \(N_Q\) be the first-syzygy module modulo the Koszul syzygies of the defining relations. A homogeneous map \(\varphi:N_Q\to Q\) of weight \(-12\) is zero on every generator below weight twelve. Its value on (26) is a scalar. But in the actual first-syzygy module,

$$
\boxed{
w_kS_{i,j;k}
=F_{ik}[F_{jk}]-F_{jk}[F_{ik}],
}
\tag{27}
$$

and the right side is a Koszul syzygy. Hence

$$
w_k\varphi(S_{i,j;k})=0\quad\text{in }Q_4.
\tag{28}
$$

The class of the quartic generator \(w_k\) is nonzero. Therefore its scalar coefficient in (28) is zero. Equations (13) and (26) leave no other possible generator values. The absolute cotangent presentation consequently gives

$$
\boxed{T_Q^2(-12)=0.}
\tag{29}
$$

There are no relation-module coboundaries in this weight, since relation weights are at most eight. The vanishing is compatible with the potentially large number \(2\binom{w+1}{3}\) of minimal degree-twelve syzygies: their constant values fail the exact Koszul compatibility (27).

## Constant top values pass back through the parameters

Use the same [constant-value transfer and cotangent transitivity](top-cone-obstruction-linear-annihilator.md#inject-the-top-full-ring-obstruction) as in the accepted top-obstruction argument. A free cotangent-complex model for \(R\) has degree-one generators of internal weights at most eight, and degree-two generators of weights at most twelve, by (3).

In internal weight \(-12\), the dual degree-one term is zero, while the degree-two term consists only of constants on generators of weight twelve. Coefficient reduction \(R\to Q\) is injective on that entire term, since \(R_0=Q_0=\mathbf C\). Including the outgoing differential therefore gives

$$
T_R^2(R)_{-12}\lhook\joinrel\longrightarrow T_R^2(Q)_{-12}.
\tag{30}
$$

For the actual regular parameter quotient,

$$
\mathbb L_{Q/R}
\simeq\bigl(Q(-1)^{\oplus2}\oplus Q(-2)^{\oplus2}\bigr)[1].
\tag{31}
$$

Its Ext groups in degrees two and three are zero. The transitivity triangle identifies \(T_R^2(Q)\simeq T_Q^2(Q)\). Equations (29)–(31) prove the new endpoint in (6); higher weights already vanish by the first-syzygy bound. No unrestricted coefficient-reduction injection in lower weights is used.

## Integration and its remaining condition

The [intrinsic extension theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) puts the order-\(n\) obstruction to a weight-\(-q\) direction in \(T_R^2(-nq)\). Equation (6) therefore leaves the following possible obstruction orders:

| Initial weight \(q\) | Remaining obstruction order |
| --- | --- |
| \(q\ge6\) | None |
| \(q=5,4\) | \(n=2\) |
| \(q=3\) | \(n=2,3\) |
| \(q=2\) | \(n=2,\ldots,5\) |
| \(q=1\) | \(n=2,\ldots,11\) |

In particular a nonzero weight-minus-six tangent integrates to the actual canonical Gorenstein Fano extension and gives

$$
\boxed{T_R^1(-6)\ne0\quad\Longrightarrow\quad216V\le V_4.}
\tag{32}
$$

Since \(r\ge V/6\ge3\), the accepted [minimum-selector cDV theorem](minimum-selector-cdv-ample-model.md#result) makes the actual canonical Gorenstein ample model \(Y\) locally a hypersurface everywhere, supplying the local-complete-intersection hypothesis for the HN criterion below together with the actual smooth crepant morphism \(X\to Y\).

The accepted [ordinary-cotangent HN criterion](cdv-full-cone-negative-tangent-vanishing.md#result) kills weight \(-m\) when \(c<md-d^2/V\), where \(d=r-3\). From (2), \(d\le(V+1)/3\), while \(c=12d+36-2V\). Hence

$$
7d-\frac{d^2}{V}-c
=2V-36-5d-\frac{d^2}{V}
\ge\frac{2V-341-1/V}{9}>0
\qquad(V\ge730).
$$

Thus \(T_R^1(-m)=0\) for \(m\ge7\) without an additional Chern ceiling. The new automatic integration weight is six. The next arguments show that this space is zero on the actual source as well; (32) remains the valid conditional integration consequence before imposing those geometric detectors.

## The weight-minus-six constant detector

Suppose an actual weight-minus-six tangent sends a sextic relation \(F\) to a nonzero scalar \(\lambda\). By (6) it integrates to a graded flat algebra \(\mathcal B\) over \(\mathbf C[t]\), with \(\deg t=6\) and \(\mathcal B/(t)=R\). All algebra generators have weight at most four. The exact degree-six identity in the integrated algebra is therefore

$$
F=\lambda t,\qquad \lambda\ne0.
\tag{33}
$$

Eliminating \(t\) leaves \(\mathcal B\) generated in weights at most four. Hilbert–Serre gives no pole at a primitive sixth root: none of \(1-z^d\), for \(1\le d\le4\), vanishes there. Flatness gives \(\operatorname{Hilb}_{\mathcal B}=\operatorname{Hilb}_R/(1-z^6)\), so \(\Phi_6\) divides the full-ring Hilbert numerator

$$
P_R(z)=1+(r-4)z+(V-2r+6)z^2+(r-4)z^3+z^4.
\tag{34}
$$

The accepted [cyclotomic calculation](highest-cone-weight-cyclotomic-restriction.md#hilbert-numerator) then gives \(V=r-1\) and \(c=10V+12\). Already (2) gives \(r\le(V+10)/3\), so \(V=r-1\) would force \(2V\le7\), contradicting \(V\ge730\). This uses no additional Chern-range hypothesis and no finite-base hypothesis: quartic generation still gives the required absence of a primitive-sixth-root pole after elimination.

Consequently every actual weight-minus-six tangent is zero on all sextic relations. For chosen lifts of minimal relation spaces \(E_7\) and \(E_8\),

$$
\boxed{
T_R^1(-6)\lhook\joinrel\longrightarrow
\operatorname{Hom}_{\mathbf C}(E_7,R_1)
\oplus\operatorname{Hom}_{\mathbf C}(E_8,R_2),\qquad
\dim E_7=\mu_3w,\quad \dim E_8=\binom{w+1}{2}.
}
\tag{35}
$$

There is no ambient derivation in weight \(-6\). The image in (35) consists only of tuples compatible with every actual syzygy; it is not identified with the ambient Hom space. When \(w=0\), the accepted cubic-ring theorem gives relation weights at most six, so this also yields \(T_R^1(-6)=0\).

## Moving-curve multiplication kills a different linear annihilator

Before reducing by the two quadratic parameters, write

$$
R/(s_1,s_2)=\bigoplus_{n\ge0}H^0(D,nK),\qquad
D=C+Z,\qquad C\in|M|\text{ general and integral}.
\tag{36}
$$

The accepted moving-curve restriction identifies the degree-one space injectively with a space \(P_C\) of dimension \(r-2\) on \(C\). Write

$$
W_C=\operatorname{im}[H^0(D,2K)\to H^0(C,2K)],\qquad
\dim W_C=V+1-k,\qquad k=h^1(Z,\mathcal O_Z).
\tag{37}
$$

These are the actual spaces from [radical localization](canonical-quartic-cohomology-bound.md#restricting-the-radical-to-the-moving-curve). Let \(0\ne\ell\in Q_1\). Its restriction to \(C\) is nonzero, so multiplication by it is injective on \(W_C\). The quadratic-parameter denominator in degree three restricts into \(\theta_1P_C+\theta_2P_C\), of dimension at most \(2(r-2)\). Hence

$$
\operatorname{rank}(\ell:Q_2\to Q_3)
\ge V+5-k-2r
\ge\frac V{30}-\frac{23}{3}>0.
\tag{38}
$$

For the second inequality use the accepted \(k\le KZ\le3V/10+6\) and \(r\le(V+10)/3\). Consequently

$$
\boxed{(\operatorname{ann}_Q Q_2)_1=0,\qquad Q_5=Q_2Q_3.}
\tag{39}
$$

The second statement is dual to the first under the socle pairings. It is distinct from (9).

## Every actual septic linear value is zero

Fix an actual degree-minus-six tangent \(\varphi\). There are no ambient derivations in that weight. By the constant detector it is zero on every relation of weight at most six.

Its reduction extends uniquely to a degree-minus-six conormal map for \(Q\), taking zero values on the four parameter relations. Indeed the regular-quotient transitivity sequence has

$$
\operatorname{Ext}^1_Q(\mathbb L_{Q/R},Q)_{-6}=0,
\qquad \operatorname{Ext}^2_Q(\mathbb L_{Q/R},Q)=0,
\tag{40}
$$

by (31). Thus \(T_Q^1(Q)_{-6}\simeq T_R^1(Q)_{-6}\). Every quotient relation of weight at most six still has value zero: it is a sum of an actual relation of that weight and polynomial multiples of the parameters.

Choose primitive cubic and quartic lifts \(z_i,w_j\) in the quotient presentation. Their products \(G_{ij}=z_iw_j\) are exact septic relations because \(Q_7=0\), and their classes span the minimal septic space computed in (24). Fix \(u\in Q_2\). The actual Hilbert vector gives \(\dim Q_3=2V-2r+4\ge2\). Its perfect pairing therefore permits \(a,b\in Q_3\) so that

$$
z_i b=0,\qquad ab=\sigma\ne0\quad\text{in }Q_6.
\tag{41}
$$

Write \(uw_j=\lambda ab\) in \(Q_6\). With polynomial representatives, both \(uw_j-\lambda ab\) and \(z_i b\) are sextic relations, and the exact relation identity is

$$
u[G_{ij}]-z_i[uw_j-\lambda ab]
=\lambda a[z_i b].
\tag{42}
$$

Applying the reduced conormal map gives \(u\varphi(G_{ij})=0\). Since \(u\) was arbitrary, (39) forces its linear value to vanish.

The exact septic count transfers this to every original septic relation modulo the chosen parameters: any such relation is a constant combination of the \(G_{ij}\), up to lower quotient relations, whose values are zero. Its fixed actual linear value therefore belongs to \(\langle s_1,s_2\rangle\subset R_1\). Varying the general linear pair makes the intersection of these two-dimensional spaces zero. Hence every actual septic value is zero.

## Every actual octic quadratic value is zero

The reduced conormal map is now zero on every quotient relation through weight seven. Set

$$
q_{ij}=\varphi(w_iw_j)\in Q_2.
\tag{43}
$$

For \(u\in Q_2\), write \(uw_i=\lambda ab\) with \(a,b\in Q_3\) and \(ab\) a nonzero socle element. The identity

$$
u[w_iw_j]-w_j[uw_i-\lambda ab]
=\lambda a[bw_j]
\tag{44}
$$

uses only a sextic and a septic relation on the right. It gives \(uq_{ij}=0\). For \(x\in Q_1\), equation (39) allows \(xw_i=\sum_\alpha u_\alpha z_\alpha\) in \(Q_5\), with \(u_\alpha\in Q_2\) and \(z_\alpha\in Q_3\). The exact identity

$$
x[w_iw_j]-w_j[xw_i-\sum_\alpha u_\alpha z_\alpha]
=\sum_\alpha u_\alpha[z_\alpha w_j]
\tag{45}
$$

uses a quintic and septic relations, so \(xq_{ij}=0\). Thus

$$
q_{ij}\in U=(\operatorname{ann}_Q(Q_1,Q_2))_2.
\tag{46}
$$

For a fixed original octic relation \(F\), its actual value \(q_R=\varphi(F)\in R_2\) is independent of the parameter choices. The extreme relation identification makes \(F\), modulo lower quotient relations, a constant combination of the exact \(w_iw_j\). Lower values are zero, so (46) implies that the reduction of this fixed \(q_R\) lies in \(U\) for every general parameter choice. The coefficients of that combination may vary; no independence of them is required.

Fix the linear pair and hence the moving curve \(C\) in (36). The accepted radical localization puts the restriction of any lift of (46) in the chosen quadratic-pencil span:

$$
q_R|_C\in\langle\theta_1|_C,\theta_2|_C\rangle.
\tag{47}
$$

The quadratic parameters vary through a dense open set of pencils in \(W_C\), whose dimension is greater than two by (37)–(38). Their spans have zero intersection, so \(q_R|_C=0\). Finally the moving curves obtained from general linear pairs cover a dense open set of the three-dimensional degree-one image and hence of the source. Therefore \(q_R=0\).

All actual relation values are now zero. This proves \(T_R^1(-6)=0\), and the already established higher-weight vanishing completes (7). The surviving negative tangent window is weights one through five; no nonzero class in that window is supplied.

## The same weight forces lower generators and quadratic rank

Let \(D_{\mathrm{wt}}\) be the actual weighted Francia divisor. The [simultaneous weighted restriction theorem](weighted-francia-section-lifting.md#result) gives, for \(q\ge2\),

$$
R_q\twoheadrightarrow H^0(D_{\mathrm{wt}},qK),\qquad
h^0(D_{\mathrm{wt}},qK)=qw.
\tag{48}
$$

Every degree-one section vanishes on \(D_{\mathrm{wt}}\). Therefore these maps in weights two and three factor through the primitive generator quotients, giving

$$
\boxed{
\eta_2:=\dim\frac{R_2}{R_1R_1}\ge2w,\qquad
\mu_3:=\dim\frac{R_3}{R_1R_2}\ge3w.
}
\tag{49}
$$

For a direct bridge to minimum-selector quadratic geometry, put

$$
w_r=s_2(r-3)+s_2(r-2)+s_2(r-1)-5,
\tag{50}
$$

where \(s_2\) counts binary ones. The quadratic relation space has codimension \(V+2r-\eta_2\) in \(\operatorname{Sym}^2R_1\), so its expected intersection dimension with the rank-at-most-six determinantal locus is

$$
e=6r-16-(V+2r-\eta_2)
=\frac{c-V}{3}+\eta_2-16.
\tag{51}
$$

The minimum-selector argument excludes ranks at most four. Applying the accepted [degree-divisibility rank-six theorem](rank-six-relation-degree-divisibility.md#result), and using (49), gives

$$
\boxed{
c+6w>V+48+3w_r
\quad\Longrightarrow\quad
\text{an actual rank-six quadratic relation exists}.
}
\tag{52}
$$

Its rank-six family has dimension at least \(e\). This can extend rank production below \(c/V=1\) when the weighted core contribution is sufficiently large. It does not select a relation with a controlled coordinate base, and does not bound \(V\) or the deficit \(V-3r\). The remaining task is an actual geometric or compatible deformation consequence of these precisely identified algebraic spaces.

There is also an exact limitation on using Gorenstein self-duality to reach the degree-one linear strand. The minimal presentation has codimension and terminal shift

$$
h=r+\eta_2+\mu_3+w-4,\qquad
S=r+2\eta_2+3\mu_3+4w.
\tag{53}
$$

The dual of the nonzero top Betti entry at \((p,4p+4)\) lies at \((h-p,S-4p-4)\). Its internal weight minus its homological degree equals

$$
\eta_2+2\mu_3+3(w-p)\ge8w,
\tag{54}
$$

because (4) is nonzero only for \(p\le w\), and (49) holds. For \(w>0\), this is separated from excess one, the linear strand. Thus self-duality of the exact top strand does not itself supply the higher linear Koszul classes required by a degree-one minimum-selector argument.
