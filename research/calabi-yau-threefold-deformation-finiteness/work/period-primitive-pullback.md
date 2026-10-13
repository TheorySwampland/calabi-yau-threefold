# Integral primitivity of the candidate period system

Date: 2026-10-13. Status: a derived integral-monodromy obstruction. It excludes every nontrivial finite pullback presentation of the prescribed local systems, without assuming a Hodge realization. It neither realizes those systems nor bounds their parameter.

## Result

Let \(\rho_n\), \(n\ge1\), be the rank-four integral symplectic representation of [period-conifold-factorization.md](period-conifold-factorization.md), on the fourteen-punctured sphere \(U\). Its unique regular-unipotent peripheral monodromy is \(T_n=P_n^{-1}\), where

\[
P_n=
\begin{pmatrix}
1&-2n&0&2n\\
0&1&2n&0\\
0&0&1&0\\
0&-1&0&1
\end{pmatrix}.
\tag{1}
\]

**Theorem.** Neither \(T_n\) nor its inverse is a proper positive power in \(\operatorname{GL}_4(\mathbf Z)\). Consequently \(\rho_n\) has no presentation as the integral pullback of a rank-four local system under a finite map of smooth complex curves of degree greater than one, after deleting the inverse images of the target singularities and filling any punctures with trivial pulled-back monodromy.

In particular, if \(\rho_n\) ever underlies a polarized integral variation, it cannot be obtained by a nontrivial finite change of base of another polarized integral variation on a smooth curve with the same pulled-back lattice. The assertion permits quasi-unipotent target monodromy and extra target singularities whose finite monodromy is killed upstairs. It is stronger than an exclusion of unramified covers or of targets with unipotent local monodromy.

The lattice clause is essential: the rational fractional powers of \(T_n\) exist. This theorem does not exclude rational pullbacks followed by changing the integral lattice, orbifold targets with generic stabilizer, higher-rank direct-image constructions, or arbitrary relations between period maps.

## An adjacent integral monodromy step

Put \(A=P_n-I\), and let \(L=\mathbf Z^4\) with the ordered basis \((e_1,e_2,f_1,f_2)\). Directly from (1),

\[
\begin{aligned}
Ae_1&=0,& Af_2&=2ne_1,\\
Ae_2&=-2ne_1-f_2,& Af_1&=2ne_2.
\end{aligned}
\tag{2}
\]

Since \(n\ne0\), the saturated kernel flag is

\[
\begin{aligned}
L_1=L\cap\ker A&=\mathbf Ze_1,\\
L_2=L\cap\ker A^2&=\mathbf Ze_1\oplus\mathbf Zf_2,\\
L_3=L\cap\ker A^3&=\mathbf Ze_1\oplus\mathbf Zf_2\oplus\mathbf Ze_2,\\
L_4&=L.
\end{aligned}
\tag{3}
\]

All successive quotients have rank one. The induced maps

\[
A:L_{j+1}/L_j\longrightarrow L_j/L_{j-1}
\qquad (j=1,2,3)
\]

have absolute coefficients

\[
\boxed{(2n,1,2n).}
\tag{4}
\]

Thus the unbounded cubic invariant \(\mu(T_n)=4n^2\) is the product of these three adjacent coefficients, while the middle coefficient stays primitive. The filtration and the absolute coefficients are invariant under integral conjugacy. Inverting the unipotent matrix leaves the kernel flag unchanged and negates its action on each adjacent quotient, so the same absolute coefficients apply to \(T_n\).

## Root obstruction

Here is an elementary root criterion that explains the role of the middle coefficient.

**Lemma.** Let \(T\in\operatorname{GL}(L)\) be regular unipotent on a rank-\(r\) integral lattice. Write \(L_j=L\cap\ker(T-I)^j\), and let \(m_j>0\) be the absolute coefficient of \(T-I\) from \(L_{j+1}/L_j\) to \(L_j/L_{j-1}\). If \(B^e=T\) for an integral automorphism \(B\) and an integer \(e>0\), then \(e\) divides every \(m_j\).

**Proof.** Since \(B\) commutes with \(T\), it preserves each saturated \(L_j\) and acts on each rank-one quotient by a sign \(\epsilon_j\). Commutation with the nonzero adjacent map of \(T-I\) gives \(\epsilon_{j+1}=\epsilon_j\). Thus all signs equal one \(\epsilon\in\{1,-1\}\), and \(N=B-\epsilon I\) lowers the flag by at least one step.

On \(L_{j+1}/L_{j-1}\), \(N^2=0\), and hence

\[
B^e=\epsilon^e I+e\epsilon^{e-1}N.
\tag{5}
\]

The equality \(B^e=T\) forces \(\epsilon^e=1\). Its adjacent coefficient is therefore an integer multiple of \(e\). This proves the assertion. \(\square\)

Apply the lemma to the coefficient one in (4). Every integral root has exponent \(e=1\), proving the first part of the theorem. This covers roots with a nontrivial finite semisimple part as well as unipotent roots; assuming the former away would be unnecessary.

One can also see the denominator explicitly. The regular-unipotent centralizer over \(\mathbf Q\) consists of polynomials in \(P_n-I\). A possible rational \(e\)-th root of \(P_n\) is \(\epsilon P_n^{1/e}\). The \((4,2)\) entries of \((P_n-I)^2\) and \((P_n-I)^3\) vanish, while that of \(P_n-I\) is \(-1\); hence the root has \((4,2)\) entry \(-\epsilon/e\). The integral flag argument above avoids any reliance on a classification of centralizers.

## Finite pullback

Suppose a finite map of compactifications

\[
f:\mathbf P^1\longrightarrow\overline V
\]

of degree \(d>0\), together with an integral rank-four local system on the complement of finitely many points in the smooth curve \(\overline V\), yields \(\rho_n\). Compare both local systems after deleting any further points needed to define the pullback. At those additional source points \(\rho_n\) has trivial local monodromy.

Let \(p_0\) be the unique regular-unipotent source puncture and \(y=f(p_0)\). The point \(y\) cannot be a regular point of the target local system. If \(B\) denotes its monodromy and \(e_{p_0}\) the ramification index, then, up to integral conjugacy,

\[
B^{e_{p_0}}=T_n.
\tag{6}
\]

In particular \(B\) commutes with a regular unipotent matrix. The proof of the lemma, applied to its kernel flag, shows that \(B\) has one scalar eigenvalue \(\epsilon=\pm1\). Moreover it has a single Jordan block: taking a positive power of an invertible matrix preserves the sizes of its Jordan blocks over \(\mathbf C\).

For every other point \(p\in f^{-1}(y)\), the monodromy \(B^{e_p}\) therefore still has one length-four Jordan block, with eigenvalue \(\epsilon^{e_p}\). It is neither trivial nor a transvection. The source local system has no such peripheral point other than \(p_0\), and has trivial monodromy at any additionally deleted ordinary point. Thus

\[
f^{-1}(y)=\{p_0\},\qquad e_{p_0}=d.
\tag{7}
\]

Equation (6) and the root obstruction now give \(d=1\). This proves the theorem. Branching elsewhere and finite target monodromy do not affect this argument. It also applies after a change of source marking, since uniqueness of the regular-unipotent puncture and the root obstruction are conjugacy invariants.

## Scope for the period route

The [local-period construction](period-local-polarization.md), [real Higgs construction](period-higgs-realization.md), and [unipotent-neck condition](period-unipotent-neck.md) leave an inverse-monodromy problem for \(\rho_n\). The theorem removes a specific realization mechanism: applying finite maps to lower-complexity integral period systems cannot produce these candidates with their prescribed lattice. It also shows why the unbounded invariant cannot be interpreted as mere ramification at the MUM puncture.

This is not a compactness theorem for varying pointed bases. A sequence of unrelated primitive systems could still escape through the essential unipotent necks identified previously. No bound on \(n\), no global Hodge realization, and no comparison of \(n\) with primitive ample degree is proved here. The unrestricted Calabi–Yau deformation-finiteness problem remains unresolved.
