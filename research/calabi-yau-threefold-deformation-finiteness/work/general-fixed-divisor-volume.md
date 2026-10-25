# Fixed-divisor volume and primitive restriction

Date: 2026-10-25. Status: a uniform volume bound on a geometric symmetry locus, and an integral tangent-restriction inequality. Independent mathematical review remains pending. Coverage of all strict projective Calabi–Yau threefolds is not established.

Continuation: [canonical completion rigidity](general-canonical-completion-rigidity.md) treats a very ample primitive class in Picard rank one with \(H^3>3c_2(X)H\): every isomorphism from a very general smooth \(S\in|H|\) to a smooth ample divisor in another smooth strict Calabi–Yau threefold extends uniquely to the completion. This determines the completion of a fixed canonical surface without a normal-generation hypothesis. It does not bound which surfaces occur, their volumes, or the branch \(H^3\le3c_2(X)H\).

## Result

There is a constant \(C_3\), independent of automorphism order, polarization, Picard number and Hodge number, with the following property:

\[
\boxed{
\begin{gathered}
X\text{ smooth strict projective CY}_3,\quad
D\text{ a nef and big prime divisor},\\
\sigma\ne1\text{ of finite order and fixing }D\text{ pointwise}
\quad\Longrightarrow\quad
\beta(X)\le D^3\le C_3.
\end{gathered}}
\tag{1}
\]

Here \(\beta\) is the minimum positive volume of an integral big movable class. If \(D\) is ample, the representatives \(X\) form a bounded collection. Consequently the entire deformation-equivalence saturation of that ample symmetry locus consists of finitely many deformation classes. This last assertion concerns equivalence classes; it does not transport a chosen ample divisor through arbitrary families.

In Picard rank one, every prime divisor is ample. Thus the existence of any nonidentity finite-order automorphism with a divisorial fixed locus bounds the primitive ample cube. It is enough that a power of a larger automorphism has such a locus: apply the theorem to that power, without presupposing a bound on the larger automorphism's order.

There is also a restriction valid without symmetry. Suppose \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), with \(H\) ample, and \(S\in|H|\) smooth. Put \(d=H^3\) and \(c=c_2(X)H\). Every saturated proper subsheaf \(F\subset T_X|_S\) satisfies

\[
\boxed{c_1(F)\cdot K_S\le c-\frac d3.}
\tag{2}
\]

In particular, a split tangent-normal sequence forces \(4d\le3c\), while \(d>3c\) makes \(T_X|_S\) stable for every smooth primitive section. These inequalities constrain nonsymmetric neighborhoods but do not bound their volumes.

## Contract the fixed divisor's null locus

Let \(N=\operatorname{ord}(\sigma)\ge2\). The fixed locus of a finite-order automorphism of a smooth complex variety is smooth. Thus the prime divisor \(D\) in (1) is smooth. At a general point of \(D\), the normal eigenvalue of \(\sigma\) has exact order \(N\): otherwise a nonidentity power would have identity derivative, contradicting local linearization of a finite action.

Semiampleness of the nef and big \(D\) gives a birational contraction with connected fibers

\[
f:X\longrightarrow Z,\qquad \mathcal O_X(mD)=f^*A,
\tag{3}
\]

where \(A\) is ample Cartier and \(Z\) is normal. The canonical section \(s_D^m\) descends to a section of \(A\). If \(D_Z=f_*D\), its divisor is \(mD_Z\). Hence

\[
mD_Z\text{ is ample Cartier},\qquad D=f^*D_Z
\tag{4}
\]

as rational Cartier divisors, not just numerically. The volume form has divisor zero on \(Z\); thus \(K_Z\sim0\) is Cartier and \(f\) is crepant. In particular \(Z\) is canonical. No \(\mathbf Q\)-factoriality of \(Z\) is assumed.

The action descends faithfully to \(Z\), because it acts on the section ring of \(D\) and \(f\) is birational. There is no other divisorial fixed locus on \(Z\) for any nonidentity power of \(\sigma\). Indeed, its strict transform would be a fixed prime \(E\ne D\) on \(X\). Both \(D\) and \(E\) are components of the same smooth fixed locus, so they are disjoint. But if \(f(E)\) were a divisor, (4) and ampleness would give

\[
0=D^2E=D_Z^2f_*E>0,
\tag{5}
\]

a contradiction. This is where the nef-and-big assumption retains enough positivity after contraction.

## Global ACC bounds the ramification order

Form the cyclic quotient

\[
\pi:Z\longrightarrow Y=Z/\langle\sigma\rangle,
\qquad D_Y=\pi(D_Z).
\tag{6}
\]

The image \(D_Y\) is \(\mathbf Q\)-Cartier: a sufficiently divisible linearized multiple of \(D_Z\) descends after the finite stabilizer characters are killed. It is ample, since its finite pullback is \(ND_Z\). The only divisorial branch is \(D_Y\), with full inertia \(N\). Therefore

\[
K_Z=\pi^*(K_Y+B),\qquad
B=\left(1-\frac1N\right)D_Y,
\qquad
\pi^*(-K_Y)=(N-1)D_Z.
\tag{7}
\]

In particular \(Y\) is a klt Fano threefold and \(K_Y+B\sim_{\mathbf Q}0\).

Apply [Hacon–McKernan–Xu, Theorem 1.5](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n2-p03-p.pdf#page=3) to dimension three and the fixed DCC coefficient set

\[
I=\left\{1-\frac1n:n\ge2\right\}.
\tag{8}
\]

Only finitely many coefficients can occur in projective log canonical numerically trivial pairs with coefficients in \(I\). Consequently

\[
N\le N_3
\tag{9}
\]

for a universal integer \(N_3\). This removes an automorphism-order hypothesis; it is the additional step beyond the earlier fixed-degree ramified-cover bound.

For completeness, the quotient has a uniform discrepancy bound once (9) is known. If a divisorial valuation over \(Y\) lifts to one over \(Z\), with ramification index \(e\le N\), the finite-cover discrepancy formula gives

\[
a(F,Z)=e\,a(E,Y,B).
\tag{10}
\]

The left side is at least one because \(Z\) is canonical. Thus \((Y,B)\), and hence \(Y\), is \(1/N_3\)-lc.

## BAB gives the volume bound

By [Birkar's BAB theorem, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=2), these \(1/N_3\)-lc Fano threefolds have an anticanonical volume bound

\[
(-K_Y)^3\le V_3(1/N_3).
\tag{11}
\]

Cubing (7), and using (4), yields

\[
D^3=D_Z^3
=\frac{N}{(N-1)^3}(-K_Y)^3
\le2V_3(1/N_3)=:C_3.
\tag{12}
\]

The semiample class \(D\) is integral, big and movable, so \(\beta(X)\le D^3\). This proves (1). The constant is existential; no explicit numerical value is claimed.

If \(D\) is ample, the existing [bounded-volume lemma](numerical-route.md) applies directly to the smooth source and gives bounded representatives. A bounded collection meets only finitely many smooth deformation classes; taking all members equivalent to those representatives does not add a new equivalence class. For merely nef and big \(D\), (12) is a bound on \(\beta\), not a proof of finiteness of all ordinary smooth models in the resulting birational collection.

In rank one, write a fixed prime divisor numerically as \(D=aH\), with \(a\ge1\) integral. Then \(H^3\le D^3\le C_3\). No specified embedding, complete-map degree, or construction format enters this conclusion.

## A finite-order ring symmetry selects a bounded stratum

The [finite-order canonical-ring realization](general-birational-primitive-selection.md) gives one concrete place to use the theorem. In its notation, the actual canonical extension ring \(B\) is determined by its positively graded truncation \(B/(t^{65})\), with generators of degree at most sixteen and defining relations of degree at most thirty-two.

Suppose this truncation admits a finite-order graded automorphism that acts identically on \(B/(t)\) and sends

\[
t\longmapsto\zeta t,\qquad \zeta\ne1.
\tag{13}
\]

It extends uniquely to \(B\): lift generator images in their unchanged degrees, and check each relation in degree at most thirty-two, where reduction modulo \(t^{65}\) is injective. The same argument extends its inverse and its finite-order relation. On \(\operatorname{Proj}B\), the resulting automorphism fixes \(S\) pointwise and has nontrivial normal character. If the completion is smooth, (12) bounds \(S^3\).

This is a sufficient symmetry condition on the actual multiplication data. No assertion is made that all realizable truncations have such an automorphism. A degeneration to the canonical cone is also insufficient: that cone has discrepancy \(-2\) and is not a log canonical substitute for the smooth representative used above.

## Integral restriction of the tangent bundle

Now assume \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), with \(H\) ample, and let \(S\in|H|\) be smooth. Set \(E=T_X\). The bundle \(E\) is slope-stable: finite fundamental group in rank one and the Beauville decomposition give irreducible \(SU(3)\) restricted holonomy, and holonomy corresponds to the stable decomposition. See [Greb–Guenancia–Kebekus, Theorems 1.1 and 8.1](https://arxiv.org/pdf/1704.01408#page=29) for this correspondence.

For a saturated proper \(F\subset E|_S\), let

\[
Q=(E|_S)/F,\qquad q=\operatorname{rk}Q\in\{1,2\},
\qquad G=\ker(E\longrightarrow i_*Q).
\tag{14}
\]

This is a torsion-free elementary transform satisfying

\[
E(-H)\subset G\subset E,\qquad c_1(G)=-qH.
\tag{15}
\]

Primitivity makes \(G\) stable. When \(q=1\), any destabilizing subsheaf of rank one or two would have nonnegative integral first Chern coefficient, contradicting stability of \(E\). When \(q=2\), a rank-one destabilizer is excluded in the same way. A rank-two destabilizer must have first Chern class numerically \(-H\); after saturation its rank-one quotient \(Q'\) has slope \(-d\). But (15) induces a nonzero map \(E(-H)\to Q'\). Its torsion-free image has slope at most \(-d\), contrary to stability of \(E(-H)\), whose proper quotients have slope strictly greater than \(-d\).

Grothendieck–Riemann–Roch for \(i:S\hookrightarrow X\) gives

\[
c_2(G)=c_2(E)-i_*c_1(F)+\frac{q(q-1)}2H^2.
\tag{16}
\]

For both possible values of \(q\), it follows that

\[
\Delta(G)H
=\bigl(6c_2(G)-2c_1(G)^2\bigr)H
=6c-2d-6c_1(F)K_S.
\tag{17}
\]

[Bogomolov's inequality for stable torsion-free sheaves](https://ems.press/content/serial-article-files/26645#page=11) makes (17) nonnegative and proves (2). No general-section restriction theorem or complete-intersection hypothesis is used.

## Consequence for the first neighborhood

If the tangent-normal sequence splits, the normal line \(K_S\) becomes a subbundle of \(T_X|_S\). Applying (2) to it gives

\[
\boxed{T_X|_S\simeq T_S\oplus K_S\quad\Longrightarrow\quad4d\le3c.}
\tag{18}
\]

Every finite-order automorphism fixing this primitive \(S\) pointwise supplies such a splitting by its tangent and normal eigenspaces. Thus that case also obeys (18).

If \(d>3c\), (2) makes every proper saturated subsheaf have negative degree. Hence \(T_X|_S\) is stable, \(H^0(S,T_X|_S)=0\), and the normal Kodaira–Spencer map is injective:

\[
H^0(S,K_S)\longhookrightarrow H^1(S,T_S).
\tag{19}
\]

If additionally \(\operatorname{Pic}(S)/\mathrm{tors}=\mathbf Z[K_S]\), the weaker condition \(d>3c/4\) already implies semistability, because a positive subsheaf degree would be at least \(d\), contradicting (2).

Splitting is not universally excluded. For the smooth quintic \(F_5(x_0,\ldots,x_3)+t^5=0\), the section \(t=0\) has a split tangent-normal sequence, since its normal derivative vanishes along the section. It lies within the bounded cyclic-symmetry locus and satisfies (18). The unresolved high-volume case instead has nonsplit, varying primitive neighborhoods; no argument here supplies a symmetry or a nef and big fixed prime in that case. In particular, the existing degree-two residual with a symplectic deck involution and fixed curves remains outside (1).
