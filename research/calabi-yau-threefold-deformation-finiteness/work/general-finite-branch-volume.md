# Finite ramification and the unavoidable discrepancy

Date: 2026-10-27. Status: a bounded-degree finite-cover volume criterion, without a Galois hypothesis, and a proof that the remaining determinant map cannot be regularized on a projective terminal Calabi–Yau model birational to the rank-one source. The second statement identifies an actual obstruction to applying the first. No new primitive-volume bound for the determinant branch follows. Independent review remains pending.

## Finite-cover criterion

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), let \(H\) generate its free numerical Picard group, and write \(d=H^3\). Fix an integer \(M\ge2\).

**Theorem.** There is a constant \(V_M\), depending only on \(M\), such that the following condition implies \(d\le V_M\): there is a finite surjective morphism
\[
f:X\longrightarrow S
\]
of degree \(m\le M\), with \(S\) normal and with nonzero divisorial ramification. Neither a Galois action nor a smooth target is required.

**Proof.** First, \(S\) is \(\mathbf Q\)-factorial; in fact \(mD\) is Cartier for every Weil divisor \(D\) on \(S\). Locally near a point \(s\), pull \(D\) back as a Weil divisor through the finite map. On smooth \(X\), this pullback is Cartier. Its restriction to the semilocal neighborhood of the finite fiber over \(s\) is principal. After shrinking a neighborhood of \(s\), write it as \(\operatorname{div}(u)\). The norm of \(u\) has divisor
\[
f_*f^*D=mD.
\]
This proves the local Cartier property, including for \(D=K_S\).

The finite-map canonical formula gives
\[
K_X=f^*K_S+R,\qquad R\ge0.
\tag{1}
\]
Here canonical divisors are chosen compatibly, and \(R\) is the integral ramification divisor. Since \(R\ne0\), numerical primitivity gives
\[
R\equiv kH,\qquad k\in\mathbf Z_{\ge1}.
\tag{2}
\]
Thus \(R\) is ample. Equation (1), \(K_X\sim0\), and descent of ampleness through a finite surjective morphism make \(-K_S\) ample.

The singularities have a uniform discrepancy bound. Let \(E\) be any prime divisor over \(S\), and choose an extension \(F\) of its divisorial valuation to \(\mathbf C(X)\), with ramification index \(e\le m\). Comparing canonical divisors on the normalization of the corresponding base change gives
\[
eA_S(E)=A_X(F)+\operatorname{ord}_F(R).
\tag{3}
\]
Smoothness of \(X\) gives \(A_X(F)\ge1\), while effectivity of the Cartier divisor \(R\) gives \(\operatorname{ord}_F(R)\ge0\). Hence
\[
A_S(E)\ge\frac1m\ge\frac1M.
\tag{4}
\]
Therefore \(S\) is a \(1/M\)-lc Fano threefold. [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=2) supplies a constant \(B(3,1/M)\) bounding its anticanonical volume. Finite-degree intersection and (2) give
\[
k^3d=R^3=m(-K_S)^3\le M B(3,1/M).
\]
Take \(V_M=M B(3,1/M)\). \(\square\)

The [earlier divisorial-ramification theorem](general-volume-selection.md) proves a stronger result for cyclic actions without a degree bound. The point of the present criterion is its applicability to non-Galois finite maps of bounded degree. The bound \(m\le8\) in [finite determinant selection](general-determinant-finite-selection.md) would suffice if the required finite morphism and nonzero ramification existed on the original source. Both are substantive conditions.

## The determinant map cannot extend on the source

Return to the persistent all-elliptic determinant setting, with \(d>8208\). Its subsystem is
\[
W\subset H^0(X,2H)^-,\qquad
w=\dim W\ge2h^0(X,H)-7,
\]
and defines
\[
\psi_W:X\dashrightarrow\Sigma\subset\mathbf P(W^*).
\tag{5}
\]
This map is generically finite, and \(W\) has no fixed divisor. The symplectic deck involution has a nonempty fixed curve \(C\), and the [anti-module calculation](general-quasietale-deficit.md#ulrich-sheaf-from-the-cover) gives the exact full anti-invariant base ideal \(\mathcal I_C(2H)\). In particular,
\[
\varnothing\ne C\subset\operatorname{Bs}(W),
\qquad \operatorname{codim}_X\operatorname{Bs}(W)\ge2.
\tag{6}
\]

**Proposition.** The rational map (5) does not extend to a morphism \(X\to\Sigma\).

**Proof.** Suppose it extended to \(g\), and put \(A=\mathcal O_\Sigma(1)\). On the complement of the base scheme, evaluation identifies \(g^*A\) with \(\mathcal O_X(2H)\). This isomorphism extends over smooth \(X\), since the omitted set has codimension at least two. Under it, the pullbacks of the projective coordinate sections agree with the sections in \(W\). Those coordinates generate \(A\), so their pullbacks would generate \(2H\) everywhere, contradicting (6). \(\square\)

This concerns the specified map, not whether \(X\) admits some other finite morphism. It also shows why a codimension-two base scheme cannot be declared removable once the generic degree is bounded.

## There is no terminal Calabi–Yau regularization

**Lemma.** Let \(X\) be smooth projective with \(K_X\sim0\) and \(\rho(X)=1\). If a normal projective \(\mathbf Q\)-factorial terminal variety \(X'\) is birational to \(X\) and has \(K_{X'}\sim_{\mathbf Q}0\), then that birational map is an isomorphism.

**Proof.** A common smooth resolution identifies pluricanonical forms on the two varieties. After taking a divisible multiple, triviality of their canonical classes shows that the corresponding canonical divisors on the common resolution are supported exactly on their exceptional divisors. Terminality makes every exceptional coefficient strictly positive. Thus a divisor exceptional over one source is exceptional over the other, and the birational map is an isomorphism in codimension one.

Choose an ample Cartier divisor \(A'\) on \(X'\). Its strict transform \(D\) on smooth \(X\) is Cartier and movable. A positive multiple has a nonzero effective member, so \(D\equiv aH\) for a positive integer \(a\), where \(H\) is the primitive ample generator. Hence \(D\) is ample. The codimension-one identification identifies the full section rings
\[
\bigoplus_{n\ge0}H^0(X,nD)
\simeq
\bigoplus_{n\ge0}H^0(X',nA').
\]
Their ample \(\operatorname{Proj}\) constructions identify \(X\) and \(X'\), and recover the original birational map. \(\square\)

Combining the lemma with (6) gives
\[
\boxed{\text{The determinant map has no projective terminal Calabi–Yau regularization birational to }X.}
\tag{7}
\]
In particular, replacing \(X\) by a smooth minimal model cannot make (5) finite. A resolution carrying the map necessarily leaves the terminal Calabi–Yau category through a positive relative canonical divisor. This does not apply to the smooth quotient resolution \(Z\): its function field is the index-two subfield of \(\mathbf C(X)\), so it is not birational to \(X\).

## Exact branch correction on a graph

Choose a smooth projective resolution \(S\) of the normalization of \(\Sigma\). Resolve the induced rational map on a smooth \(T\):
\[
p:T\longrightarrow X,\qquad g:T\longrightarrow S.
\]
The second map is generically finite of the same degree as (5). Its determinant of differential has an effective divisor \(R_g\). The canonical line-bundle formula gives
\[
K_T\sim g^*K_S+R_g.
\]
Since \(K_X\sim0\), one also has \(K_T\sim A_p\), with \(A_p\) the effective relative canonical divisor. Consequently
\[
\boxed{g^*(-K_S)\sim R_g-A_p.}
\tag{8}
\]
These are linear equivalences; choosing a volume form on \(X\) and one on \(S\) independently does not turn both into simultaneous literal equalities of canonical divisors.

The negative term is required even if \(g\) is finite over the generic point of every branch divisor. Formula (7) prevents replacing the calculation by one on a terminal Calabi–Yau source birational to \(X\).

Bounded field degree alone does not bound the correction. After successive smooth codimension-two blowups, a local chart of a birational morphism has the form
\[
p(u,v,w)=(x,y,z)=(u,u^Nv,w),\qquad N\ge1.
\]
Its Jacobian has order \(N\) along \(E=(u=0)\), so the relative canonical coefficient is \(N\). The finite map
\[
g(u,v,w)=(a,b,c)=(u^2,v,w)
\]
has degree two and ramification coefficient one along \(E\). Thus \(R_g-A_p\) has coefficient \(1-N\). The induced rational map on the smooth source chart is
\[
(x,y,z)\dashrightarrow(x^2,y/x^N,z).
\tag{9}
\]
This is an actual local algebraic graph calculation with fixed field degree and arbitrarily large negative discrepancy correction. It is not a realization by the determinant subsystem of \(|2H|\), and is not a Calabi–Yau counterexample. It shows specifically that bounded degree cannot justify deleting \(A_p\) from (8); the particular low-degree section system must supply any missing estimate.

## Remaining requirement

The finite-cover criterion isolates one sufficient input: a bounded-degree finite morphism from the rank-one source with a nonzero ramification divisor. The actual determinant map cannot supply that morphism by regular extension or by passage to a birational terminal Calabi–Yau model.

A successful determinant argument must instead control discrepancy and the base scheme on a nonminimal graph, or work on the quotient resolution while retaining its exceptional and branch divisor. Neither \(r\le4\), the existence of a degree-two function-field involution, nor a projective-bundle presentation alone produces positive ramification on the original source. No descent of a generally generated bundle through the finite determinant image is used here.
