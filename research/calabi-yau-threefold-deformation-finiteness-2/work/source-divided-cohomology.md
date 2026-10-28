# Cohomology of the divided torsion restriction

Date: 2026-10-28. Status: a bounded passive-layer theorem and a conditional bound for the divided zeroth cohomology; awaiting independent review. The required vanishing of the actual transformed point sheaf is an explicit antecedent here.

## Result

Retain [passive separation](source-nonreduced-passive-separation.md) in the actual ideal-kernel sector. At a noncommon nonflat source point write

\[
S=D+R,
\qquad
0\longrightarrow T\longrightarrow M_x
\longrightarrow Q:=I_C(-S)\longrightarrow0,
\]

\[
T=\omega_S\otimes\lambda^{-1},
\qquad
\lambda|_R=\omega_R(A_R+2D).
\tag{1}
\]

The full effective Cartier divisor \(D\) is bounded, every reduced prime of \(D\) is passive, and \(\lambda|_P\) is two-torsion on each such reduced prime. Let

\[
w=h^0\bigl(R,\mathcal O_R(-D-A_R)\bigr)
=h^0(R,T|_R).
\tag{2}
\]

**Passive-layer theorem.** There are uniform constants \(B_i\) such that

\[
\boxed{h^i(D,\lambda|_D)\le B_i
\qquad(i=0,1,2).}
\tag{3}
\]

Every nilpotent layer of \(D\) is included. This does not assert that \(\lambda|_D\) itself is torsion.

**Restriction theorem.** Without an additional vanishing hypothesis,

\[
\boxed{
h^0(S,T)-B_2\le w\le h^0(S,T)+B_1.
}
\tag{4}
\]

If the actual sheaf satisfies \(H^0(Y,M_x)=0\), then

\[
\boxed{w\le B_1.}
\tag{5}
\]

If moreover \(H^1(Y,M_x)=0\), there is a canonical connecting isomorphism

\[
H^0(R,T|_R)
\xrightarrow{\sim}
H^1\bigl(D,\omega_D\otimes\lambda|_D^{-1}\bigr)
\simeq H^1(D,\lambda|_D)^*,
\tag{6}
\]

and consequently

\[
\boxed{w=h^1(D,\lambda|_D)\le B_1.}
\tag{7}
\]

Thus a vanishing on the original actual point sheaf controls the divided cohomology term through bounded passive layers. No point-object condition is reassigned to \(R\).

## Every passive nilpotent layer is retained

Let \(N_D\) be a uniform bound for the total number of prime components of \(D\), counted with multiplicity. Such a bound follows from its bounded \(H\)-degree, since each reduced prime has positive integral \(H^2\)-degree. Write

\[
D=P_1+\cdots+P_r,
\qquad r\le N_D,
\tag{8}
\]

allowing repeated primes. All partial sums belong to bounded effective Cartier divisor families in the original smooth ambient \(Y\).

For each reduced prime \(P_i\), the actual node Hessian gives

\[
(\lambda|_{P_i})^{\otimes2}\simeq\mathcal O_{P_i}.
\tag{9}
\]

In particular it is nef with zero degree against \(H|_{P_i}\). The integral-surface case of the retained [nef-line boundedness theorem](point-object-moduli.md#nef-line-bundles-on-bounded-cartier-surfaces) therefore bounds the sheaves \(\lambda|_{P_i}\) on the bounded reduced passive-prime family. Normality of \(P_i\) is not required by that theorem.

For effective Cartier divisors \(E,P\) in smooth \(Y\), the exact sequence

\[
0\longrightarrow\mathcal O_E(-P)
\longrightarrow\mathcal O_{E+P}
\longrightarrow\mathcal O_P\longrightarrow0
\tag{10}
\]

remains valid when \(E\) contains \(P\). Locally it is multiplication by a local equation of \(P\), with cancellation in the regular ambient ring. Tensoring (10) by the restriction of \(\lambda\), and iterating (8), gives a filtration of \(\lambda|_D\) whose factors are

\[
\lambda|_{P_i}\otimes\mathcal O_{P_i}(-D_i),
\tag{11}
\]

where \(D_i\) is a bounded partial sum of primes. Its number of layers is at most \(N_D\).

Each family in (11) is bounded: the two-torsion line is bounded by the preceding paragraph and the ambient twist is bounded. Proper cohomology semicontinuity on finitely many bounding families therefore gives constants \(b_j\) bounding the \(j\)-th cohomology of every factor, for \(j=0,1,2\).

For a short exact sequence of coherent sheaves, the dimension of the middle \(j\)-th cohomology is at most the sum of the corresponding dimensions at the ends. Iterating the filtration yields, for example,

\[
h^j(D,\lambda|_D)\le N_Db_j.
\tag{12}
\]

This proves (3). Arbitrary extension classes between the layers cannot enlarge cohomology beyond this sum. In particular nilpotent gluing on \(D\) has not been replaced by constants, a component count, or a claim that the full line is torsion.

One may also apply the full retained nef-line theorem directly: \(D\) is bounded Cartier, \(\lambda|_D\) is nef, and \(H\lambda|_D=0\). The explicit filtration above records why that application retains all prescribed multiplicities.

## The exact canonical kernel of restriction

The Cartier residual sequence for \(S=D+R\) is

\[
0\longrightarrow\mathcal O_D(-R)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_R\longrightarrow0.
\tag{13}
\]

Tensor it by the actual torsion line \(T=\mathcal O_S(S)\otimes\lambda^{-1}\). Because \(S-R=D\) and \(K_Y\simeq\mathcal O_Y\), its kernel is

\[
T|_D(-R)
\simeq\mathcal O_D(D)\otimes\lambda|_D^{-1}
\simeq\omega_D\otimes\lambda|_D^{-1}.
\]

Hence

\[
\boxed{
0\longrightarrow\omega_D\otimes\lambda|_D^{-1}
\longrightarrow T
\longrightarrow T|_R\longrightarrow0.
}
\tag{14}
\]

This is exact even when \(D\) and \(R\) share reduced components. The kernel is a sheaf on the full \(D\), not on its reduction.

The correction in (1) also gives exactly

\[
T|_R
=\mathcal O_R(S)\otimes\lambda|_R^{-1}
\simeq\mathcal O_R(-D-A_R).
\tag{15}
\]

On the proper Gorenstein surface \(D\), including a nonreduced \(D\), Serre duality identifies

\[
H^i\bigl(D,\omega_D\otimes\lambda|_D^{-1}\bigr)
\simeq H^{2-i}(D,\lambda|_D)^*.
\tag{16}
\]

The first terms of the long exact sequence of (14), together with (3) and (16), give

\[
h^0(T)-h^2(D,\lambda|_D)
\le h^0(T|_R)
\le h^0(T)+h^1(D,\lambda|_D).
\tag{17}
\]

This is (4). Thus \(w\) and the zeroth cohomology of the original torsion endpoint differ by a uniform bounded error. No minimum-ratio argument or nefness assertion for \(\lambda(-2D)\) is needed for this reduction.

## The actual vanishing needed for the bound

The full divisor \(S\) is nonzero and effective. Since \(Y\) is connected and projective,

\[
H^0(Y,Q)
\subseteq H^0(Y,\mathcal O_Y(-S))=0.
\tag{18}
\]

The original point-object extension in (1) therefore gives

\[
H^0(S,T)\simeq H^0(Y,M_x),
\qquad
H^1(S,T)\hookrightarrow H^1(Y,M_x).
\tag{19}
\]

If \(H^0(Y,M_x)=0\), then \(H^0(T)=0\). The connecting arrow in (14) injects \(H^0(T|_R)\) into the uniformly bounded group \(H^1(\omega_D\lambda|_D^{-1})\). This proves (5).

If \(H^1(Y,M_x)=0\) as well, then \(H^1(T)=0\) by (19). The same connecting arrow is now an isomorphism, and (16) proves (6)–(7).

The antecedent in this section is distinct from the retained simplicity vanishing

\[
H^0(S,\omega_S\otimes T)=0.
\tag{20}
\]

Equation (20) does not identify \(H^0(T)\) with zero. Its extra canonical factor is not dropped. The separate Fourier–Mukai/direct-image argument for vanishing of \(H^0(M_x)\) and \(H^1(M_x)\) can be combined with this theorem once established; it is not proved by the passive-layer calculation here.

If \(D=0\), all its cohomology groups in (3) vanish. Under the zeroth-cohomology antecedent, (14) simply says \(T=T|_R\) and \(w=0\). If \(R=0\), the full support is already the bounded \(D\), and the divided term is zero by convention. These cases do not require altering the argument for shared nonzero layers.

## Consequence for the function algebra

The frozen [active-passive algebra estimate](source-active-passive-algebra.md#the-remaining-function-term) gives

\[
h^0(\mathcal O_S)
\le h^0(\mathcal O_D)
+h^0(\mathcal O_{A_R}(-D))+w.
\tag{21}
\]

The first two terms are bounded by passive separation. Thus the antecedent \(H^0(M_x)=0\), together with (5), bounds the full function algebra in (21), including its nilpotents. This conclusion does not require an a priori bound on the remaining active support degree.

The separate lifting error \(h^1(D,\mathcal O_D(-R))\) is not identified with \(h^1(D,\lambda|_D)\). The former retains the possibly large negative normal twist on an omitted passive prime. This note bounds the \(w\)-term requested here and its contribution to (21); it does not silently eliminate that different first-cohomology error or the remaining geometric tangent-intersection term.

All statements concern the original extension on \(S\). The residual scheme \(R\) has not been promoted to a new point-object support, and no unrestricted source or CY deformation-finiteness conclusion is claimed.
