# Even polarization at a nodal common point

Date: 2026-10-27. Status: exact surface and section-ring consequences, an explicit unbounded family showing the limits of those consequences, and a conditional obstruction to extending the proposed hyperelliptic quotient. The deductions await independent mathematical review. No bound for the remaining common-point sector, and no unrestricted Fourier–Mukai partner finiteness theorem, is claimed.

## The input and the conclusion

The [polarization argument](general-common-point-polarization-bound.md) produces, in the expected-codimension common-point sector, a nef and big line bundle \(L\) on a smooth strict Calabi–Yau threefold \(Y\), with

\[
L^3=2b,\qquad c_2(Y)L=8b+24,\qquad
h^0(Y,mL)=\frac b3m^3+\left(\frac{2b}3+2\right)m\quad(m\ge1).
\tag{1}
\]

Here \(b=h^0(B,\mathcal O_B)\ge1\), the complete system \(|2L|\) is free, and its generic degree is at most three. If \(|L|\) is free, the companion already proves \(b\le9\). Otherwise the set-theoretic base locus of \(|L|\) is one connected component of \(B\), contained in one fiber of the semiample contraction.

Two deductions are useful for the unresolved case.

* A general surface in \(|2L|\) has a free half-canonical polarization with an exact Hilbert series. These surface data admit unbounded smooth examples. The entire threefold Hilbert series also admits unbounded normal Gorenstein ring models with a free even polarization of degree two; their vertex is noncanonical. Consequently surface numerics, the Hilbert series, and the small degree of the even map do not suffice without the threefold canonical-singularity condition.
* If the proposed tangent fibration has Hodge bundle \(\mathcal O_{\mathbf P^2}(1)\oplus\mathcal O_{\mathbf P^2}(2)^{\oplus(b-1)}\oplus\mathcal O_{\mathbf P^2}(3)\), it cannot be a globally finite flat hyperelliptic double cover of a smooth conic bundle for \(b\ge3\). The same obstruction holds if such a description fails only over finitely many points of the base. Thus a large-\(b\) hyperelliptic model would require a genuine divisorial degeneration of the quotient or of the Hodge-bundle identification.

The second statement is conditional: neither global hyperellipticity nor extension of its quotient is proved here for the actual Fourier–Mukai construction.

## The half-canonical surface

Choose a general \(S\in|2L|\), and set \(H=L|_S\). Bertini and the vanishing used below give a smooth connected surface. Since the base component of \(|L|\), when present, is contained in one contracted fiber, the hyperplane defining \(S\) can avoid its image. Therefore \(H\) is globally generated, even when \(L\) is not. It is nef and big; ampleness on \(S\) is not needed for the following calculation.

Kawamata–Viehweg vanishing, strictness, and Serre duality give

\[
H^i(Y,mL)=0\qquad(i=1,2,\ m\in\mathbf Z).
\tag{2}
\]

Apply this to

\[
0\longrightarrow\mathcal O_Y((m-2)L)
\longrightarrow\mathcal O_Y(mL)
\longrightarrow\mathcal O_S(mH)\longrightarrow0.
\tag{3}
\]

Adjunction and restriction yield

\[
\begin{gathered}
K_S=2H,\qquad H^2=4b,\qquad q(S)=0,\\
h^0(S,H)=b+2,\qquad p_g(S)=4b+3,\qquad
H^1(S,mH)=0\quad(m\in\mathbf Z).
\end{gathered}
\tag{4}
\]

The complete section ring \(R_Y=\bigoplus_{m\ge0}H^0(Y,mL)\) has Hilbert series

\[
\operatorname{Hilb}_{R_Y}(t)
=\frac{1+(b-2)t+2t^2+(b-2)t^3+t^4}{(1-t)^4}.
\tag{5}
\]

The section of degree two defining \(S\) is a nonzerodivisor, and (3) is surjective on global sections. Consequently \(R_S=R_Y/(s)\) and

\[
\operatorname{Hilb}_{R_S}(t)
=\frac{1+(b-1)t+bt^2+bt^3+(b-1)t^4+t^5}{(1-t)^3}.
\tag{6}
\]

Thus the expected Artinian reduction of the half-canonical surface has the symmetric Hilbert function

\[
(1,b-1,b,b,b-1,1).
\tag{7}
\]

For example, a general \(C\in|H|\) is smooth, with

\[
\deg(H|_C)=4b,\qquad g(C)=6b+1,\qquad h^0(C,H|_C)=b+1.
\tag{8}
\]

If this series is birational, Castelnuovo's bound in \(\mathbf P^b\) is \(6b+6\) for \(b\ge5\). It therefore does not contradict (8). The stronger curve obstruction for a free \(L\) on the threefold does not survive replacement by the surface \(|2L|\).

## An unbounded smooth surface family

The data (4)–(7) hold for infinitely many values of \(b\), even with \(H\) ample.

Let \(\pi:T\to\mathbf P^1\) be a rational elliptic surface with a section \(C_0\) and with every fiber irreducible. Such a surface is obtained from a general pencil of plane cubics; its singular fibers are irreducible nodal cubics. Write \(F\) for the fiber class. Then

\[
K_T=-F,\qquad C_0^2=-1,\qquad C_0F=1,\qquad F^2=0.
\tag{9}
\]

For an integer \(n\ge3\), put

\[
A=2C_0+nF,\qquad b=2n-2.
\tag{10}
\]

The divisor \(A\) is ample. Indeed \(AC_0=n-2>0\), its intersection with any other horizontal irreducible curve is positive, and its intersection with a fiber is two. Irreducibility of all fibers excludes a vertical component of intersection zero. Also \(A^2=4n-4>0\), so the Nakai criterion applies.

The degree-two line bundle \(\mathcal O_T(2C_0)\) is generated relative to \(\pi\). On every integral genus-one fiber, degree two gives generation and zero first cohomology. The section sequence gives

\[
\pi_*\mathcal O_T(C_0)=\mathcal O_{\mathbf P^1},\qquad
\pi_*\mathcal O_T(2C_0)=\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-2).
\tag{11}
\]

For the second equality, push forward the sequence with quotient \(\mathcal O_{C_0}(2C_0)=\mathcal O_{\mathbf P^1}(-2)\); the extension splits because \(H^1(\mathbf P^1,\mathcal O(2))=0\). Tensoring (11) by \(\mathcal O(n)\) shows that \(A\) is globally generated and that

\[
A^2=2b,\qquad AF=2,\qquad h^0(T,A)=2n=b+2.
\tag{12}
\]

For \(m\ge1\), Kodaira vanishing applies to \(mA=K_T+(mA+F)\), and Riemann–Roch gives

\[
h^0(T,mA)=1+bm^2+m.
\tag{13}
\]

Set \(D=2A+F\). The system \(|2D|=|4A+2F|\) is ample and free. Choose a smooth branch divisor in it and form the smooth finite flat double cover

\[
r:S_n\longrightarrow T,\qquad
r_*\mathcal O_{S_n}=\mathcal O_T\oplus\mathcal O_T(-D).
\tag{14}
\]

Put \(H_n=r^*A\). Double-cover adjunction gives

\[
K_{S_n}=r^*(K_T+D)=2H_n.
\tag{15}
\]

The line bundle \(H_n\) is ample and free. Projection formula, (13), and the absence of sections of \(-A-F\) and \(-F\) give

\[
\begin{aligned}
H_n^2&=4b,\\
h^0(S_n,H_n)&=h^0(T,A)+h^0(T,-A-F)=b+2,\\
p_g(S_n)&=h^0(T,2A)+h^0(T,-F)=4b+3.
\end{aligned}
\tag{16}
\]

Moreover \(q(S_n)=0\): the only additional summand is \(H^1(T,-D)\), dual to \(H^1(T,K_T+D)=H^1(T,2A)=0\).

All the intermediate cohomology in (4) vanishes for these examples. For \(m\ge3\), use \(mH_n=K_{S_n}+(m-2)H_n\) and Kodaira vanishing. Negative \(m\) follow by duality, while \(m=0,2\) follow from \(q=0\). For \(m=1\), Riemann–Roch gives

\[
\chi(H_n)=2b+4=h^0(H_n)+h^0(K_{S_n}-H_n),
\tag{17}
\]

so \(H^1(H_n)=0\) as well. Therefore (6) holds exactly for every \(b=2n-2\ge4\).

The canonical map of \(S_n\) has degree two. Its sections all come from \(H^0(T,2A)\). To see that \(|2A|\) embeds \(T\), the same section sequences give

\[
\pi_*\mathcal O_T(4C_0)=
\mathcal O\oplus\mathcal O(-2)\oplus\mathcal O(-3)\oplus\mathcal O(-4).
\tag{18}
\]

The degree-four system is relatively very ample on each integral genus-one fiber. After tensoring (18) by \(\mathcal O(2n)\), all four summands have positive degree, so the corresponding projective bundle is embedded by its tautological line bundle. Hence \(2A\) is very ample. The canonical map of \(S_n\) is precisely \(r\) followed by this embedding.

This is an obstruction to a surface-only bound, not a construction of Calabi–Yau threefolds or Fourier–Mukai kernels.

## A matching ring with a noncanonical vertex

The preceding surface family also gives a precise test of how much information is lost by keeping only (5). Let

\[
R_{S_n}=\bigoplus_{m\ge0}H^0(S_n,mH_n),\qquad
R_n=R_{S_n}[z],\qquad \deg z=2.
\tag{19}
\]

The full section ring \(R_{S_n}\) is normal. The all-integer \(H^1\)-vanishing makes it Cohen–Macaulay, and \(K_{S_n}=2H_n\) makes its canonical module \(R_{S_n}(2)\). Thus \(R_n\) is normal, Cohen–Macaulay, and Gorenstein, with canonical module \(R_n\). Its Hilbert series is exactly (5), because adjoining \(z\) divides (6) by \(1-t^2\).

Set \(W_n=\operatorname{Proj}R_n\). Then

\[
\omega_{W_n}\simeq\mathcal O_{W_n}.
\tag{20}
\]

The sheaf \(\mathcal O_{W_n}(2)\) is an ample globally generated line bundle. Outside the weighted vertex its generation follows from generation of \(2H_n\); at the vertex the section \(z\) is nonzero. More explicitly, the even Veronese is \(R(S_n,2H_n)[z]\), with \(z\) now of degree one. The degree-one sections of this Veronese define the cone over the canonical image of \(S_n\), and the resulting map has generic degree two. The rational map defined by the original degree-one pieces is undefined only at the weighted vertex. Its degree-one reflexive sheaf is not being asserted to be a line bundle there.

These models fail the essential canonical-singularity condition. On the chart \(z\ne0\), the vertex has affine neighborhood

\[
\operatorname{Spec}R(S_n,2H_n)
=\operatorname{Spec}R(S_n,K_{S_n}),
\tag{21}
\]

the affine cone with canonical polarization. The contraction

\[
\operatorname{Tot}\mathcal O_{S_n}(-K_{S_n})
\longrightarrow\operatorname{Spec}R(S_n,K_{S_n})
\tag{22}
\]

resolves the vertex. Here the full section ring has \(\operatorname{Proj}R(S_n,K_{S_n})=S_n\). Because \(K_{S_n}\) is ample Cartier and the ring contains all degrees, its punctured affine cone is the \(\mathbf G_m\)-torsor of \(K_{S_n}^{-1}\); (22) is an isomorphism away from the zero section. This resolution description does not require \(K_{S_n}\) itself to be very ample. If \(E\simeq S_n\) is the zero section, then

\[
K_{\operatorname{Tot}\mathcal O(-K_{S_n})}
=q^*(2K_{S_n})=-2E.
\tag{23}
\]

The affine cone is Gorenstein with trivial ungraded canonical module, so (23) says that \(E\) has discrepancy \(-2\). In particular the cone is not canonical, and \(W_n\) cannot have a smooth crepant resolution.

Thus even the full Hilbert series, Gorenstein duality with trivial canonical sheaf, and a free even polarization of generic degree two allow unbounded \(b\) after canonical singularities are dropped. A successful threefold argument must use more than those ring properties. This also identifies a concrete failure mode for replacing the actual ample model by an arbitrary Gorenstein graded ring with the same Hilbert function.

## A hyperelliptic Hodge-bundle obstruction

There is a separate useful constraint on the proposed tangent-fibration route. The following is an independent vector-bundle statement on \(\mathbf P^2\).

**Proposition.** Suppose a rank-\(b+1\) vector bundle is both

\[
E=\mathcal O(1)\oplus\mathcal O(2)^{\oplus(b-1)}\oplus\mathcal O(3)
\tag{24}
\]

and \(\operatorname{Sym}^b V\otimes M\), for a rank-two vector bundle \(V\) and a line bundle \(M\) on \(\mathbf P^2\). Then \(b\le2\).

**Proof.** Twist (24) by \(\mathcal O(-2)\). For the hyperplane class \(h\),

\[
c_1(E(-2))=0,\qquad \operatorname{ch}_2(E(-2))=h^2.
\tag{25}
\]

Let \(x,y\) be the formal Chern roots of \(V\). The vanishing first Chern class says that the twist cancels the mean \(b(x+y)/2\) of the \(b+1\) roots of \(\operatorname{Sym}^bV\). Its centered roots are therefore

\[
\left(i-\frac b2\right)(x-y),\qquad 0\le i\le b.
\tag{26}
\]

Consequently

\[
\begin{aligned}
\operatorname{ch}_2(E(-2))
&=\frac12\sum_{i=0}^b\left(i-\frac b2\right)^2(x-y)^2\\
&=\frac{b(b+1)(b+2)}{24}\bigl(c_1(V)^2-4c_2(V)\bigr).
\end{aligned}
\tag{27}
\]

Writing \(c_1(V)^2-4c_2(V)=\Delta h^2\), with \(\Delta\in\mathbf Z\), equations (25) and (27) imply

\[
24=b(b+1)(b+2)\Delta.
\tag{28}
\]

For \(b\ge3\), the positive integer \(b(b+1)(b+2)\ge60\) cannot divide 24. This proves the proposition.

Now suppose a family of connected curves of arithmetic genus \(g=b+1\) is presented globally as a finite flat double cover

\[
p:C\longrightarrow\mathbf P(V),\qquad
f:C\longrightarrow\mathbf P^2.
\tag{29}
\]

Use the quotient convention \(\pi_*\mathcal O_{\mathbf P(V)}(1)=V\). The trace-free summand in \(p_*\mathcal O_C\) is the inverse of a line bundle

\[
N=\mathcal O_{\mathbf P(V)}(g+1)\otimes\pi^*M_0.
\tag{30}
\]

Double-cover duality, together with \(\omega_{\mathbf P(V)/\mathbf P^2}=\mathcal O(-2)\otimes\pi^*\det V\), gives

\[
f_*\omega_{C/\mathbf P^2}
=\operatorname{Sym}^{g-1}V\otimes\det V\otimes M_0.
\tag{31}
\]

Thus the Hodge splitting (24) and a presentation (29) force \(b\le2\). Smoothness of every double-cover fiber is unnecessary; finite flatness and the indicated Gorenstein double-cover description suffice.

The obstruction persists if (29) and the Hodge identification are available over \(U=\mathbf P^2\setminus Z\), with \(Z\) finite. A vector bundle \(V_U\) extends uniquely as a reflexive sheaf to \(\mathbf P^2\), hence as a vector bundle because the base is a smooth surface. The line bundle extends as well. Both sides of (31) are then locally free, and their isomorphism over \(U\) extends over \(Z\) by reflexivity. Equation (28) again follows. A smooth conic bundle over such a \(U\) is also covered by this statement: purity and \(\operatorname{Br}(\mathbf P^2_{\mathbf C})=0\) make it a projectivization of a rank-two bundle.

It would be incorrect to assume (31) automatically across an arbitrary degeneration of hyperelliptic curves. The quotient may acquire reducible rational fibers, and the relative canonical system requires boundary corrections. This distinction is explicit in [van der Geer–Kouvidakis, *Effective divisors on projectivized Hodge bundles and modular Forms*, introduction and §10](https://onlinelibrary.wiley.com/doi/full/10.1002/mana.202300098): their extension uses line bundles modified along boundary components, with a separate comparison to the Hodge bundle. Only the elementary finite flat situation (29) is used in the proposition above.

## What remains for the actual common-point construction

For the tangent map resolved by blowing up the maximal-minor locus, the proposed calculation has connected generic fiber of genus \(b+1\) and predicts the bundle (24). Trace concentration at a bad base component may force that generic fiber to be hyperelliptic. The present note does not establish those input assertions; it isolates what they would imply once proved.

If the generic hyperelliptic quotient and its double cover extend outside finitely many points of \(\mathbf P^2\), with the same Hodge bundle, then \(b\le2\). Hence any case with \(b>9\) satisfying those proposed tangent-fibration properties must have a divisor on which at least one of the smooth-conic quotient, finite flat cover, or uncorrected Hodge identification fails. Determining that divisorial boundary from the actual nodal Fourier–Mukai kernel is the remaining geometric issue for this route.

The independent surface construction shows why recovering this geometric information matters: all of (4)–(7), and even the threefold ring profile (5) with an even map of degree two, can otherwise occur with unbounded \(b\).
