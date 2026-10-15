# Chern torsion in the actual elliptic complement

Date: 2026-10-16. Batch 35. Status: an integral topological constraint on the actual compact complement. No flat completion, torus action or curvature-bubble extraction is assumed.

## Conclusion

Let a compact strict Calabi–Yau threefold \(X\), with \(b_2(X)=1\), carry an integral polarization \(H\) with \(c_2(X)H=12\). Suppose a sufficiently accurate smooth Kähler exhaustion embedding places a fixed truncation \(K\) of

\[
M=(Y_{A_{m-1}}\times E)/\mu_m,
\qquad m\in\{2,3,4,6\},
\tag{1}
\]

inside \(X\). Write \(N=\partial K\), \(C=\overline{X\setminus K}\), and let \(h=H[E]>0\) be the integral degree of its transported elliptic fiber. The phrase “sufficiently accurate” only ensures that the complex tangent bundle on \(K\) has the topology of the limiting model; the argument below is topological after that identification.

Then \(H^4(C;\mathbf Z)\) is a finite torsion group. If \(k\) is the order of \(c_2(T^{1,0}X|_C)\), including \(k=1\) for the zero class, then

\[
\boxed{h\mid12k.}
\tag{2}
\]

In particular, the unique [saturated pair](primitive-elliptic-integral-budget.md), \(m=2\), \(h=16\), forces

\[
\boxed{4\mid\operatorname{ord}\bigl(c_2(T^{1,0}X|_C)\bigr).}
\tag{3}
\]

The closed spin six-manifold \(X\) has \(c_2(X)\) divisible by two, including torsion. Consequently \(\operatorname{Tor}H_3(C;\mathbf Z)\) contains an element of order eight in the saturated case. This is a constraint on the actual complement of every sufficiently large fixed embedded core. It does not require a geometric limit of that complement.

The torsion in (3) is not asserted to survive in \(H^4(X;\mathbf Z)\). A class from the free part of the compact threefold can restrict to a torsion class on \(C\). Thus (3) is distinct from the [global Brauer-group obstruction](primitive-elliptic-brauer-obstruction.md).

There is also a matching upper bound. If \(H\) is primitive and \(e\) is the exponent of \(\operatorname{Tor}H^4(X;\mathbf Z)\), with \(e=1\) when that group vanishes, then

\[
\frac{h}{\gcd(h,12)}\mid k
\quad\text{and}\quad
k\mid e\,\frac{h}{\gcd(h,12)}.
\tag{4}
\]

Thus ambient torsion-free fourth cohomology forces \(k=4\) when \(h=16\); it does not exclude that case. If \(X\) is also simply connected, the complement has perfect fundamental group and

\[
H^4(C;\mathbf Z)\cong\mathbf Z/32\oplus(\mathbf Z/2)^2.
\tag{5}
\]

These exact consequences are proved below. The abstract groups meet the stated divisibility requirements; their appearance is not an existence proof for a Ricci-flat Kähler filling.

## The boundary pairing

The ALE end makes \(N\) an elliptic bundle over the spherical space form \(L=S^3/\Gamma\), where \(\Gamma\) has order \(m^2\). Its finite monodromy acts on \(H^1(E;\mathbf R)\) by a nontrivial elliptic rotation and has no invariant vector. The real cohomology of \(N\) is therefore

\[
b_1(N)=b_4(N)=0,\qquad
b_2(N)=b_3(N)=1.
\tag{6}
\]

For example, this follows by passing to its finite product cover \(S^3\times E\) and taking invariants. The elliptic fiber spans \(H_2(N;\mathbf R)\).

The fixed origin of the elliptic rotation gives the zero-section divisor \(D_0\subset M\). Its restriction to \(N\) is a smooth oriented submanifold of real codimension two; the integral class \(x=c_1(\mathcal O_M(D_0))|_N\) satisfies

\[
\langle x,[E]\rangle=1.
\tag{7}
\]

Thus \([E]\) is primitive in \(H_2(N;\mathbf Z)/\operatorname{Tor}\). Integral Poincaré duality on the closed oriented five-manifold \(N\) then makes \(\operatorname{PD}_N[E]\) a generator of the free part of \(H^3(N;\mathbf Z)\). Hence

\[
\left\{
\langle\gamma\smile H|_N,[N]\rangle:
\gamma\in H^3(N;\mathbf Z)
\right\}=h\mathbf Z.
\tag{8}
\]

Torsion summands of \(H^3(N;\mathbf Z)\) pair trivially into \(H^5(N;\mathbf Z)=\mathbf Z\). Reversing the boundary orientation changes the sign in (8), but not its image.

The primitive fiber in (7) is important: (8) is an equality with \(h\mathbf Z\), rather than an unspecified subgroup of it.

## The fourth cohomology of the complement

The model core has \(b_1(K)=0\), \(b_2(K)=1\), and the fiber inclusion induces an isomorphism

\[
H_2(N;\mathbf R)\longrightarrow H_2(K;\mathbf R).
\tag{9}
\]

These statements follow either from the finite cover \(Y\times E\), using that the invariant part of \(H_2(Y;\mathbf R)\) is zero, or from the retained [model cohomology calculation](primitive-elliptic-brauer-obstruction.md). The complement \(C\) is connected because \(N\) is connected and \(X\) is connected.

The real Mayer–Vietoris sequence for \(X=K\cup_N C\), together with (6), (9), and \(b_2(X)=1\), gives \(b_2(C)=1\). The fiber has nonzero pairing \(H[E]=h\) in \(C\), so

\[
H_2(N;\mathbf R)\longrightarrow H_2(C;\mathbf R)
\quad\text{is also an isomorphism.}
\tag{10}
\]

The exact sequence of \((C,N)\), followed by Poincaré–Lefschetz duality, now yields

\[
H_2(C,N;\mathbf R)=0,
\qquad H^4(C;\mathbf R)=0.
\tag{11}
\]

Since \(C\) is compact with smooth boundary, its integral cohomology is finitely generated. Equation (11) proves that \(H^4(C;\mathbf Z)\) is finite torsion. This argument does not assume that \(H|_C\) is primitive; possible integral indices in (10) are irrelevant.

## The relative Chern class

The [integral-budget note](primitive-elliptic-integral-budget.md#the-ordinary-chern-class-vanishes) proves that \(T^{1,0}M\) is topologically trivial as an \(SU(3)\) bundle. Smooth Kähler convergence on the chosen compact truncation transports this triviality to \(T^{1,0}X|_K\). Choose an \(SU(3)\) frame over \(K\), and restrict it to \(N\).

The tangent bundle over \(C\), with that boundary frame, has a relative second Chern class

\[
a=c_2(T^{1,0}X|_C,\text{frame})\in H^4(C,N;\mathbf Z).
\tag{12}
\]

Its image in \(H^4(C;\mathbf Z)\) is \(c_2(T^{1,0}X|_C)\). Because the frame extends across \(K\), excision identifies (12) with a lift of \(c_2(X)\) to \(H^4(X,K;\mathbf Z)\), and

\[
\langle a\smile H|_C,[C,N]\rangle
=c_2(X)H=12.
\tag{13}
\]

One can see (13) directly by choosing a global connection which is flat in the chosen frame over \(K\). Its Chern form vanishes on \(K\), while its integral against \(H\) over \(X\) is twelve. This auxiliary connection is used only to compute a characteristic number; it is not identified with the Levi–Civita connection.

Let \(k\) be the order of the image of \(a\) in \(H^4(C;\mathbf Z)\). Exactness gives a class \(\gamma\in H^3(N;\mathbf Z)\) such that

\[
ka=\delta\gamma.
\tag{14}
\]

The compatibility of the connecting map with cup product and the relative fundamental class gives

\[
12k
=\langle\delta\gamma\smile H|_C,[C,N]\rangle
=\pm\langle\gamma\smile H|_N,[N]\rangle
\in h\mathbf Z.
\tag{15}
\]

This proves (2), and (3) follows from \(h=16\). By the universal coefficient theorem, the finite torsion groups \(\operatorname{Tor}H^4(C;\mathbf Z)\) and \(\operatorname{Tor}H_3(C;\mathbf Z)\) have the same invariant factors. This proves the assertion about third homology.

There is a framing-independent way to record the same information. On

\[
A_C=\ker\bigl(H^4(C;\mathbf Z)\longrightarrow H^4(N;\mathbf Z)\bigr)
\tag{16}
\]

define \(\chi_H:A_C\to\mathbf Z/h\mathbf Z\) by choosing a relative lift \(b\in H^4(C,N;\mathbf Z)\) and setting

\[
\chi_H([b])
=\langle b\smile H|_C,[C,N]\rangle\pmod h.
\tag{17}
\]

Equation (8) makes this independent of the lift. The class in (3) lies in \(A_C\), because the tangent bundle is trivial on \(N\), and

\[
\chi_H\bigl(c_2(T^{1,0}X|_C)\bigr)=12\pmod h.
\tag{18}
\]

For \(h=16\), the detected element has exact order four in \(\mathbf Z/16\mathbf Z\). The order of the original Chern class may be a larger multiple of four.

## Divisibility from the closed tangent bundle

For a closed spin six-manifold, the fourth Wu class vanishes: its pairing with every class \(z\in H^2(X;\mathbf Z/2)\) is the pairing of \(\operatorname{Sq}^4z=0\), by the unstable axiom. Mod-two Poincaré duality gives \(v_4=0\). The lower Wu classes \(v_1,v_2,v_3\) vanish for a spin manifold, so the Wu formula gives \(w_4=v_4=0\).

The underlying real bundle of \(T^{1,0}X\) satisfies \(c_2\bmod2=w_4\). The coefficient exact sequence for multiplication by two therefore gives an integral class \(z\in H^4(X;\mathbf Z)\) with

\[
c_2(X)=2z.
\tag{19}
\]

This is an integral divisibility statement, including torsion; a numerical evenness assertion for all divisor pairings would not suffice. The use of the closed manifold is also essential to this argument: no absolute Wu-duality claim is being made on \(C\).

Restrict (19) to \(C\). Since \(H^4(C;\mathbf Z)\) is finite and the order \(k\) of \(2z|_C\) is divisible by four in the saturated case, the order of \(z|_C\) is \(2k\). Thus it is divisible by eight. Universal coefficients again give the corresponding order-eight element of \(\operatorname{Tor}H_3(C;\mathbf Z)\).

## The ambient torsion bounds the order

Assume here that \(H\) is primitive, as in the retained primitive sequence. Choose a lift \(\beta\in H^4(X;\mathbf Z)\) of the free generator with \(H\beta=1\). Write

\[
c_2(X)=12\beta+\sigma,\qquad
\sigma\in\operatorname{Tor}H^4(X;\mathbf Z).
\tag{20}
\]

In the cohomological Mayer–Vietoris sequence, a free generator \(\gamma\in H^3(N;\mathbf Z)/\operatorname{Tor}\), with orientation chosen using (8), has

\[
\delta_X\gamma=h\beta+\tau,\qquad
\tau\in\operatorname{Tor}H^4(X;\mathbf Z).
\tag{21}
\]

Indeed, the pairing of \(\delta_X\gamma\) with \(H\) is \(h\). The restriction of (21) to \(C\) is zero. Let \(e\) annihilate the torsion of \(H^4(X;\mathbf Z)\), and put \(a=h/\gcd(h,12)\). Then \(eh\beta|_C=0\), \(e\sigma|_C=0\), and

\[
ea\,c_2(X)|_C=0.
\tag{22}
\]

Equations (2) and (22) prove (4). In particular, if the ambient fourth cohomology is torsion-free, the saturated complement has a second Chern class of exact order four. If the ambient torsion has odd order, the two-primary part of that Chern class also has exact order four.

This explains why replacing finite fundamental group by simple connectivity does not by itself remove the required Chern torsion. Simple connectivity is not an assertion that the ambient fourth cohomology is torsion-free; even adding the latter assertion makes the order precise rather than contradictory.

## The simply connected case

For \(m=2\), write \(\Lambda=\pi_1(E)\). The boundary and core groups, with their natural inclusion, are

\[
\pi_1(N)=\Lambda\rtimes_{-1}\mathbf Z/4
\longrightarrow
\pi_1(K)=\Lambda\rtimes_{-1}\mathbf Z/2.
\tag{23}
\]

If \(q\) denotes the generator of the cyclic factor on the left, the kernel is the order-two subgroup generated by \(q^2\). This follows directly from the universal covers \(S^3\times\mathbf R^2\) and \(Y_{A_1}\times\mathbf R^2\), using the fixed zero section.

Van Kampen, using the surjectivity in (23), gives

\[
\pi_1(X)\cong
\pi_1(C)/\langle\!\langle q_C^2\rangle\!\rangle.
\tag{24}
\]

If \(X\) is simply connected, \(\pi_1(C)\) is normally generated by \(q_C^2\), while \(q_C^4=1\). Its abelianization is therefore generated by \(2\bar q_C\), and \(\bar q_C\) itself belongs to that cyclic group. An odd multiple of \(\bar q_C\) must vanish; its order also divides four. Consequently \(\bar q_C=0\), so

\[
H_1(C;\mathbf Z)=0.
\tag{25}
\]

Thus the cap group is perfect. It has not been proved trivial or finite.

Now also assume \(H^4(X;\mathbf Z)\) is torsion-free, and retain \(h=16\) and primitive \(H\). Integral Poincaré duality gives \(H_2(X;\mathbf Z)=\mathbf Z\). The fiber generates \(H_2(K;\mathbf Z)\), and \(H_2(N;\mathbf Z)\to H_2(K;\mathbf Z)\) is an isomorphism. In the degree-two homological bundle sequence, the other two terms vanish: the base has zero integral second homology, and its first homology with the sign local system \(\Lambda\) is zero. The degree-one zero-section divisor prevents a differential from killing the fiber term. This verifies the integral statements, including absence of torsion. The homological Mayer–Vietoris sequence and (23), (25) give

\[
0\longrightarrow H_2(C;\mathbf Z)
\longrightarrow \mathbf Z
\longrightarrow \mathbf Z/2
\longrightarrow0.
\tag{26}
\]

In particular \(H_2(C;\mathbf Z)=\mathbf Z\), and its image in \(H_2(X;\mathbf Z)\) has index two. Hence \(H|_C=2\alpha\) for a primitive class \(\alpha\in H^2(C;\mathbf Z)\), and the boundary fiber has \(\alpha[E]=8\).

There is a useful exact size calculation. The integral model calculation gives \(H^4(K;\mathbf Z)=\mathbf Z/2\). Poincaré duality on \(N\), together with (23), gives

\[
H^4(N;\mathbf Z)\cong H_1(N;\mathbf Z)
\cong\mathbf Z/4\oplus(\mathbf Z/2)^2.
\tag{27}
\]

Since \(H^5(X;\mathbf Z)=H_1(X;\mathbf Z)=0\), the cohomological Mayer–Vietoris sequence and (21) reduce to a finite exact sequence

\[
0\longrightarrow\mathbf Z/16
\longrightarrow \mathbf Z/2\oplus H^4(C;\mathbf Z)
\longrightarrow \mathbf Z/4\oplus(\mathbf Z/2)^2
\longrightarrow0.
\tag{28}
\]

It follows that

\[
|H^4(C;\mathbf Z)|=128.
\tag{29}
\]

Moreover, the pair \((\beta|_K,\beta|_C)\) has order sixteen by (28), while \(\beta|_K\) has order at most two. Therefore \(\beta|_C\) has exact order sixteen. Its multiple \(c_2|_C=12\beta|_C\) has exact order four, in agreement with (4).

The boundary restriction determines the group more precisely. Let \(\tau\in H^2(L;\mathbf Z)=\mathbf Z/4\) be the character generator on the lens-space base, also denoting its pullback to \(N\). Put \(v=\tau x\), where \(x\) is the divisor class in (7). Fiber integration gives \(p_*v=\tau\), so \(v\) has exact order four and generates the cyclic order-four summand in (27).

The core generator of \(H^4(K;\mathbf Z)=\mathbf Z/2\) is \(t x\), where \(t=c_1(K_B)\) for \(B=Y_{A_1}/\mu_2\). The boundary map on fundamental groups sends the order-four generator to the order-two generator. The associated character line therefore satisfies \(t|_N=2\tau\). Hence the core restriction is

\[
t x\longmapsto2v\ne0.
\tag{30}
\]

Write \(T=H^4(C;\mathbf Z)\) and \(b=\beta|_C\), of order sixteen. Since \(H_1(C;\mathbf Z)=0\), Poincaré–Lefschetz duality and the exact sequence of the pair imply that \(T\to H^4(N;\mathbf Z)\) is surjective. Its kernel has order eight by (27), (29). The element \(2b\) belongs to this kernel, because \(b|_N=\beta|_K|_N\) has order at most two, and \(2b\) itself has order eight. Consequently

\[
\ker\bigl(T\longrightarrow H^4(N;\mathbf Z)\bigr)
=\langle2b\rangle.
\tag{31}
\]

The element \(b\) cannot belong to that kernel. Thus (30) forces \(b|_N=2v\), and \(\beta|_K=t x\). Choose \(y\in T\) mapping to \(v\). Then \(2y-b\in\langle2b\rangle\), so \(2y\) is an odd multiple of \(b\). It follows that \(y\) has order thirty-two. Multiplying \(y\) by a suitable odd integer lets us arrange \(2y=b\); its image is still a generator of the cyclic order-four factor of (27).

Choose lifts \(z_1,z_2\in T\) of generators of the remaining two order-two factors. Since \(2z_i\in\langle2b\rangle=\langle4y\rangle\), write \(2z_i=4a_i y\) and replace \(z_i\) by \(z_i-2a_i y\). The corrected lifts have order two, and their images remain independent modulo \(\langle v\rangle\). They generate \(T\) together with \(y\); the orders \(32\cdot2\cdot2=128\) prove the direct sum in (5). In these coordinates,

\[
\beta|_C=2y,\qquad
c_2(X)|_C=24y.
\tag{32}
\]

The class \(24y\) has exact order four and is divisible by two, as required. The computation neither contradicts the closed spin condition nor constructs a filling that realizes the group and boundary data. A further obstruction would have to use more than the cohomology and characteristic-class compatibility proved here.

## What the torsion does not prove

The restriction of the ordinary second Chern class to the core is zero, whereas its restriction to the saturated complement is now forced to be nonzero torsion. This is compatible with the vanishing limiting curvature energy of that complement in the [saturation-cap theorem](primitive-elliptic-saturation-cap.md). Real Chern–Weil forms do not detect torsion.

In particular, nonzero torsion second Chern class alone does not give a curvature lower bound for a flat unitary bundle. For the cyclic group \(G=\mathbf Z/4\mathbf Z\), let \(u\in H^2(BG;\mathbf Z)\) be the character generator. The representation

\[
1\longmapsto\operatorname{diag}(i,i,-1)\in SU(3)
\tag{33}
\]

has associated bundle \(L\oplus L\oplus L^2\), so

\[
c_1=4u=0,\qquad
c_2=(1+2+2)u^2=u^2
\in H^4(BG;\mathbf Z)=\mathbf Z/4\mathbf Z.
\tag{34}
\]

This class has order four despite its flat connection. A finite-dimensional example of that bundle is obtained by restriction to a five-dimensional lens space with fundamental group \(G\). This observation only shows that torsion Chern class by itself is not a curvature bound. The example does not satisfy the additional divisibility (19), and it does not construct a flat tangent bundle on the actual complement or a compact Calabi–Yau filling.

Thus the next missing statement must use the tangent geometry of the actual collapsing complement: for example, a theorem excluding its required order-four Chern torsion, or an estimate attaching positive Ricci-flat Kähler curvature cost to that torsion under the relevant boundary conditions. Finite fundamental group of \(X\) alone does not identify the fundamental group or the torsion cohomology of \(C\), and no such estimate is supplied here.
