# Endpoint unit orbit bound

Date: 2026-10-26. Status: endpoint theorem with the actual larger core block retained, pending separate mathematical review. An incidence argument handles the boundary subspace contributed by additional overlapping core copies. It requires that subspace to be divisible by the square of the transverse parameter, and a top-layer boundary vector to be divisible by the parameter. A sufficient geometric condition is that the parameter generate the ideal of the full last nested Francia cycle near the attachment. This retains a nonreduced minimal core and arbitrary tangency. The subsequent [exceptional-point theorem](endpoint-exceptional-point-equality.md#result) handles the parameter-zero locus on the last root and completes the unrestricted endpoint equality.

## Result

Use the actual canonical resolution, fixed divisor, and minimal-core notation of the [parameter-weight theorem](minimal-core-parameter-weight.md#result). Let a trivial-character external-chain core have endpoint height

$$
e_N=N\ge2,\qquad
B_0=F,\quad B_j=F+R_1+\cdots+R_j,\qquad
C_N=\sum_{j=0}^{N-1}B_j,
\qquad A=C_N+B_{N-1}.
\tag{1}
$$

Retain the entire individual core block \(C\le Z\), with arbitrary positive multiplicity \(m\ge N+1\), and write the actual fixed scheme as

$$
Z=C+D,\qquad A\le C,\qquad
\operatorname{Supp}C\text{ and }\operatorname{Supp}D
\text{ have no common prime},\qquad T=C\cap D.
\tag{2}
$$

The intersection \(T\) is finite, even though \(C-A\) may share every component with \(A\). No part of \(C-A\) is discarded.

For a general line bundle \(H\) of the canonical multidegree, section restriction from \(C\) onto \(A\) is surjective. A transverse function from the [first-overflow calculation](endpoint-parameter-transgression.md#the-parameter-exists-on-the-overflow-cycle) also lifts to a nilpotent function \(t\) on \(C\). Both assertions are proved below. Let

$$
K_H=\ker\bigl[H^0(C,H)\longrightarrow H^0(A,H)\bigr],
\qquad B=H^0(T,\mathcal O_T).
\tag{3}
$$

Choose a section \(\sigma_C\) lifting the nonzero core section; it is a unit on \(T\). In its boundary trivialization write \(J=\operatorname{im}(K_H\to B)\). Put \(U=\ker[H^0(A,H)\to H^0(C_N,H)]\), and choose a lift \(\eta_C\) of an element of \(U\) whose class modulo \(V_0\), defined in (16), is nonzero. Suppose

$$
\boxed{J\subseteq t^2B,\qquad \eta_C|_T\in tB.}
\tag{4}
$$

Then the complete base-cluster length at this core satisfies

$$
\boxed{\ell_F\le N.}
\tag{5}
$$

There is no condition on the size of \(N\) relative to the volume. Surjectivity onto \(C_N\) and an image-codimension hypothesis are unnecessary. The only restriction from the full fixed scheme used is the unconditional one onto \(D_2=2F+R_1\).

In particular, the following actual ideal containments are sufficient for (4):

$$
\boxed{
\operatorname{im}(I_{A/C}\longrightarrow\mathcal O_T)
\subseteq t^2\mathcal O_T,
\qquad
\operatorname{im}(I_{C_N/C}\longrightarrow\mathcal O_T)
\subseteq t\mathcal O_T.
}
$$

These hold whenever \(t\) generates \(I_{B_{N-1}/C}\) near \(T\), since \(A\ge2B_{N-1}\) and \(C_N\ge B_{N-1}\). The full cycle \(B_{N-1}\), including the possibly nonreduced core \(F\), is used here. The finite first-overflow presentation \(C=A\) is the special case \(K_H=0\).

## A finite-algebra unit orbit

Let \(B\) be a finite-dimensional commutative \(\mathbf C\)-algebra, let \(t\in B\) be nilpotent, and let \(E\subset B\) be a vector subspace. Write \(E_t=E\cap tB\). Suppose that for a general unit \(h\in B^*\) there is a polynomial \(p_h(t)\), with \(p_h(0)=1\), such that

$$
h t p_h(t)\in E.
\tag{6}
$$

Then, for a general \(h\),

$$
\boxed{tB=E_t+h t^2\mathbf C[t].}
\tag{7}
$$

To prove this, consider the unipotent group

$$
\mathcal U=1+t\mathbf C[t]
\tag{8}
$$

and the multiplication map

$$
E_t\times\mathcal U\longrightarrow tB,
\qquad (e,p)\longmapsto pe.
\tag{9}
$$

The map \(B^*\to tB\), \(h\mapsto ht\), has dense open image: it is the restriction of a surjective linear map to the open unit locus. By (6), its general image belongs to the image of (9), using \(e=htp_h(t)\) and \(p=p_h(t)^{-1}\). Thus (9) is dominant.

In characteristic zero its differential is surjective at a general point over a general \(ht\). If \(pe=ht\), that differential gives

$$
tB=pE_t+e\,t\mathbf C[t]
    =pE_t+h t^2\mathbf C[t].
\tag{10}
$$

Multiplication by \(p^{-1}\) preserves both the ideal \(tB\) and the space \(h t^2\mathbf C[t]\). Applying it to (10) proves (7). This argument also covers \(tB=0\).

The conclusion concerns the entire ideal \(tB\), although the polynomials in the hypothesis use only one nilpotent element. That distinction is what permits arbitrary lengths and multiple points in \(T\).

## An incidence statement retains a boundary kernel

The preceding lemma has the following stronger form. Let \(J\subseteq t^2B\) be any vector subspace. Suppose that, for a general unit \(h\), there are \(p_h(t)\) and \(k_h\in J\) with

$$
p_h(0)=1,\qquad h\bigl(tp_h(t)+k_h\bigr)\in E.
\tag{11}
$$

Then

$$
\boxed{tB\subseteq E+h\bigl(t^2\mathbf C[t]+J\bigr)}
\tag{12}
$$

for a general \(h\). No closure of \(J\) under multiplication is needed.

Consider the incidence variety

$$
\mathcal I=\{(h,p,k)\in B^*\times(1+t\mathbf C[t])\times J:
h(tp+k)\in E\}.
\tag{13}
$$

Its projection to \(B^*\) is dominant by (11). Choose an irreducible component dominating \(B^*\), and a smooth point at which the differential of that projection is onto. Such points exist over a dense open subset in characteristic zero. For every \(\dot h\in B\), differentiating the incidence relation gives

$$
\dot h\,(tp+k)
\in E+h\bigl(t^2\mathbf C[t]+J\bigr).
\tag{14}
$$

Since \(k\in t^2B\), the element \(tp+k\) is \(t\) times a unit of \(B\). Its principal ideal is exactly \(tB\). Allowing \(\dot h\) to vary in (14) proves (12).

This proof also recovers (7) when \(J=0\). The incidence formulation is useful because the boundary kernel in the actual larger block need not be an ideal in \(B\).

## The two-dimensional quotient of the first overflow

For a general \(H|_A\), choose a section \(\sigma\) whose restriction to the full core is its unique section with moving zero \(p\). It is a unit at every point of \(A\) meeting the outside divisor. The first-overflow calculation gives

$$
H^0(A,\mathcal O_A)=\mathbf C[t]/(t^{N+1}),\qquad
V:=H^0(A,H),\qquad \dim V=N+2,
\qquad \dim U=2,\qquad tU=0.
\tag{15}
$$

Put

$$
V_0=t\,H^0(A,\mathcal O_A)\sigma.
\tag{16}
$$

Then

$$
\dim V_0=N,\qquad \dim(V/V_0)=2,\qquad
U\cap V_0=\mathbf C\,t^N\sigma.
\tag{17}
$$

The space \(V_0\) is independent of the chosen lift \(\sigma\) of a nonzero core section. Indeed restriction to \(C_N\) identifies any other lift with a unit polynomial times \(\sigma\), up to \(U\); multiplication by \(t\) kills the latter difference.

Choose \(\eta\in U\) whose class in \(V/V_0\) is nonzero. Its class is independent from the class of a section nonzero on \(F\): every element of \(U\) restricts to zero on \(F\).

## A longer base cluster forces a unit orbit

First consider the case \(C=A\). Fix general restrictions \(H|_A\) and \(H|_D\). Because \(T\) is finite, the possible identifications of these restrictions vary through

$$
B^*=H^0(T,\mathcal O_T)^*.
\tag{18}
$$

Their quotient by automorphisms of the two restricted line bundles parametrizes the corresponding Picard fibre. Therefore a property of a general \(H\) remains valid for a general gluing unit. Use \(\sigma|_T\) to trivialize the line bundle on \(T\), and let \(E\subset B\) be the image of \(H^0(D,H|_D)\) in a fixed compatible frame. For a unit \(h\), the image of the full section space on \(A\) is

$$
R_h=\{s\in V:h(s|_T)\in E\}.
\tag{19}
$$

Suppose, for contradiction, that a general gluing has \(\ell_F>N\). A global section \(\sigma_h\) lifting the unique core section has a simple reduced zero at \(p\), and cuts a Cartier cluster of length \(N+1\) on \(A\). The complete base ideal at that point has the form \((\sigma_h,t^{\ell_F})\). Hence every section in \(R_h\) is divisible by \(\sigma_h\) on \(A\):

$$
R_h\subseteq \sigma_h H^0(A,\mathcal O_A).
\tag{20}
$$

It follows from (16) that the image of \(R_h\) in \(V/V_0\) is one-dimensional.

The [degree-two test-cycle theorem](higher-core-base-cluster-bound.md#a-degree-two-test-cycle-receives-every-general-section) gives

$$
H^0(Z,H)\twoheadrightarrow H^0(D_2,H),
\qquad h^0(D_2,H)=2.
\tag{21}
$$

The actual parameter algebra restricts to \(\mathbf C[t]/(t^2)\) on \(D_2\). Equations (20)–(21) therefore supply an element of \(R_h\cap V_0\) of the form

$$
t p_h(t)\sigma,\qquad p_h(0)\ne0.
\tag{22}
$$

Rescale it to have \(p_h(0)=1\). Equation (19) becomes exactly (6). The unit-orbit lemma consequently yields

$$
tB=(E\cap tB)+h t^2\mathbf C[t]
\tag{23}
$$

for a general gluing unit.

By the top-layer hypothesis (4), \(v=\eta|_T\) belongs to \(tB\), and so does \(hv\). Equation (23) gives \(a(t)\in t^2\mathbf C[t]\) with

$$
h\bigl(v-a(t)\bigr)\in E.
\tag{24}
$$

Thus \(\eta-a(t)\sigma\in R_h\). Its class modulo \(V_0\) is the nonzero class of \(\eta\), independent from that of \(\sigma_h\). This contradicts the one-dimensional image following (20), and proves (5).

## The entire core block restricts onto the first overflow

Let \(C\) now be the entire individual core block, with arbitrary \(m\ge N+1\). The inverse-Cartan inequalities give \(A\le C\). Direct intersection gives the following multidegrees on the positive prime, the last external root, and every other null prime, respectively:

$$
(-A):\ (1,1,0),\qquad
(H-A):\ (2,1,0).
\tag{25}
$$

Every effective subcycle supported on this individual block has arithmetic genus at most one; a pure null subcycle has genus at most zero. Consequently each line bundle in (25), on every subcycle of \(C-A\), has degree at least \(2p_a-1\). The all-subcurve vanishing criterion yields

$$
H^1(C-A,-A)=0,\qquad H^1(C-A,H-A)=0.
\tag{26}
$$

The divisor sequences therefore give

$$
H^0(C,\mathcal O_C)\twoheadrightarrow H^0(A,\mathcal O_A),
\qquad
H^0(C,H)\twoheadrightarrow H^0(A,H).
\tag{27}
$$

Choose a lift \(t\) of the transverse function on \(A\). The schemes \(A\) and \(C\) have the same support, and that function restricts to zero on every reduced component. Its lift is therefore nilpotent on \(C\).

Likewise choose a lift \(\sigma_C\) of \(\sigma\) from (15). It is a unit everywhere on \(C\) away from the moving point \(p\), by its restriction to the full core and propagation along the degree-zero rational chain. In particular it trivializes \(H\) on the entire outside intersection \(T=C\cap D\).

## The incidence argument absorbs the overlap boundary

Use the actual finite union \(Z=C+D\), and define

$$
K_H=\ker\bigl[H^0(C,H)\to H^0(A,H)\bigr],\qquad
J=\operatorname{im}(K_H\to B),\qquad B=H^0(T,\mathcal O_T),
\tag{28}
$$

where boundary values are divided by \(\sigma_C|_T\). Keep the restricted line bundles on \(C\) and \(D\) general and fixed, and let \(h\in B^*\) vary the gluing. If a general gluing has \(\ell_F>N\), its section image on \(A\) satisfies (20). Restriction onto \(D_2\) still supplies a section whose image on \(A\) is \(tp_h(t)\sigma\), with \(p_h(0)=1\). Its difference from \(tp_h(t)\sigma_C\) lies in \(K_H\). Thus the actual boundary relation is

$$
h\bigl(tp_h(t)+k_h\bigr)\in E,
\qquad k_h\in J,
\tag{29}
$$

where \(E\subset B\) is the outside section image. This retains the overlap term rather than treating it as neutral padding.

Assume \(J\subseteq t^2B\). The incidence lemma gives

$$
tB\subseteq E+h\bigl(t^2\mathbf C[t]+J\bigr).
\tag{30}
$$

Choose \(\eta\in U\) as in (17), and lift it by (27) to \(\eta_C\in H^0(C,H)\). Suppose its boundary value \(v\) is in \(tB\). Equation (30) writes

$$
hv=e+h\bigl(a(t)+k\bigr),
\qquad e\in E,\quad a(t)\in t^2\mathbf C[t],\quad k\in J.
\tag{31}
$$

Choose \(\kappa\in K_H\) with boundary value \(k\). Then

$$
\eta_C-a(t)\sigma_C-\kappa
\tag{32}
$$

glues to an outside section. Its image on \(A\), modulo \(V_0\), is the nonzero class of \(\eta\), since \(\kappa\) restricts to zero there. Together with the section nonzero on \(F\), it contradicts the one-dimensional image forced by the longer base cluster. Hence \(\ell_F\le N\).

The sufficient ideal containments in the result imply these two boundary hypotheses directly. Every element of \(K_H\) vanishes on \(A\), and every lift of \(\eta\) restricts to zero on \(C_N\). No ideal property of their spaces of global boundary values is asserted or needed.

## The local divisibility condition and its completion

The precise geometric sufficient condition is

$$
I_{B_{N-1}/C}=(t)
\quad\text{near }T.
$$

Because \(A\ge2B_{N-1}\) and \(C_N\ge B_{N-1}\), this immediately gives

$$
I_{A/C}\subseteq(t^2),\qquad I_{C_N/C}\subseteq(t).
\tag{33}
$$

This uses the entire nonreduced cycle and imposes no transversality condition on the outside divisor. At a smooth point of a multiplicity-one component of \(B_{N-1}\), it says that \(t\) is a local transverse parameter times a unit. At an external-chain node it takes the form \(t=uv\) times a unit. Away from the external contact, the parameter of the full possibly nonreduced core is its Cartier equation times a unit.

The actual \(A_{N-1}\) chart explains the possible exception. Near the contracted point use \(xy=z^N\). A parameter on \(C_N\) is locally represented by \(z\) times a unit, modulo the equation \(y\) of \(C_N\). On the \(i\)-th exceptional component,

$$
\operatorname{ord}_{R_i}(z)=1,\qquad
\operatorname{ord}_{R_i}(y)=N-i.
\tag{34}
$$

For \(i\le N-2\), changing the lift by a multiple of \(y\) cannot change the nonzero transverse linear coefficient. At the chain nodes the monomial chart similarly gives \(t=uv\) times a unit. On the last root the two orders in (34) are both one, so the linear coefficient can vanish at an additional point. It is not identically zero, as its value near the preceding chain node has the stated monomial form. The exceptional locus away from the chain node is therefore finite.

Consequently (5) holds for arbitrary core multiplicity and arbitrary outside components whenever their actual intersection scheme avoids this exceptional last-root locus. This includes attachments to the full core, every earlier external root, the chain nodes, and points of the last root where the parameter has nonzero leading coefficient. The outside divisor may be tangent or nonreduced. The intersection scheme can have arbitrary length and need not be generated by the image of \(t\).

The subsequent [exceptional-point theorem](endpoint-exceptional-point-equality.md#absorb-the-second-order-and-first-order-ideals) treats actual outside attachments at the last-root locus where (33) fails. It retains the differentiated incidence (14), then fills the missing second-order and first-order boundary ideals using transverse kernel sections and outside restriction. Thus the conditional theorem here remains valid, and that additional argument proves unrestricted endpoint equality.
