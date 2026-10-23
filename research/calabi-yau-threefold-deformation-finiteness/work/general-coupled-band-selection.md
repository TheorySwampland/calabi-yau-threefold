# Coupled twist families and their finite orbit comparison

Date: 2026-10-23. Status: a universal quotient in the tail-phase heart, an exact coupling of two actual point-equivalence families, and complete mass profiles for the associated single-tail twist orbits. These deductions await independent review. They do not force a candidate below the optimized original mass, prove termination of arbitrary alternating twists, or construct an infinite projective partner family.

The part of the transverse bundle at or below the tail phase has a canonical quotient by copies of the stable tail, after rotating the heart to put that tail at its upper endpoint. Ordinary evaluation then couples the inverse-line-twist and inverse-tail-twist point families through one fixed cone. The tail twist strictly narrows the entire point family's HN interval. Further powers of the same twist, however, have an exactly increasing mass profile, so that phase improvement cannot simply be iterated.

## Setup

Retain the actual global spherical-tail HN setup and the settled [full transverse HN confinement](general-transverse-hn-selection.md). Work on \(Y\) with the transported stability condition \(\tau\), and write
\[
A_y\longrightarrow E_y=k(y)\longrightarrow B=R[3],
\qquad \phi(A_y)=a,\quad\phi(B)=\beta,
\qquad a-1<\beta<a.
\tag{1}
\]
The inverse-tail bundle \(V\ne0\) has rank \(u\), and
\[
V\in\mathcal P((a-1,a)),\qquad
\operatorname{Hom}(V,B)=W=H^0(Y,V),\qquad
w=\dim W,
\qquad d=h^0(Y,\mathcal End(V)).
\tag{2}
\]
The two actual point families are
\[
P_y=T_{\mathcal O_Y}^{-1}E_y,
\qquad Q_y=T_B^{-1}E_y.
\tag{3}
\]
The established inverse-line triangle is \(V\to P_y\to A_y\). The parameter \(y\) is restricted to the generic generation locus only where this is explicitly stated below. The band-heart and tail-twist conclusions hold at every point.

## The universal quotient in the tail-phase heart

Set
\[
H=V_{>\beta},\qquad C=V_{\le\beta},
\qquad H\longrightarrow V\longrightarrow C.
\tag{4}
\]
Thus \(H\in\mathcal P((\beta,a))\) and \(C\in\mathcal P((a-1,\beta])\). All maps \(V\to B\) factor uniquely through \(C\), so \(\operatorname{Hom}(C,B)=W\).

Consider the rotated heart
\[
\mathcal H_\beta=\mathcal P((\beta-1,\beta]).
\tag{5}
\]
A stable object at its upper endpoint is simple in this heart. Indeed, a proper quotient of a stable phase-\(\beta\) object would have phase strictly above \(\beta\), whereas every nonzero object of \(\mathcal H_\beta\) has central-charge phase at most \(\beta\). In particular, \(B\) is simple in \(\mathcal H_\beta\).

**Proposition.** The universal map is an epimorphism in \(\mathcal H_\beta\):
\[
0\longrightarrow K\longrightarrow C
\xrightarrow{f_C}B\otimes W^\vee\longrightarrow0.
\tag{6}
\]
Moreover, \(\operatorname{Hom}(K,B)=0\).

The target is a finite direct sum of a simple object. Any nonzero cokernel would have a quotient \(B\), contradicting the isomorphism
\[
\operatorname{Hom}(B\otimes W^\vee,B)
\xrightarrow{\sim}\operatorname{Hom}(C,B)
\]
defined by the universal map. This proves epimorphy. Applying \(\operatorname{Hom}(-,B)\) to (6), and using \(\operatorname{Ext}^1(B,B)=0\), proves the stated vanishing for \(K\).

This does not imply epimorphy in \(\mathcal H_a=\mathcal P((a-1,a])\). Write \(K_>=K_{>a-1}\) and \(K_\le=K_{\le a-1}\). Rotation of the heart gives the exact sequence
\[
0\longrightarrow K_>\longrightarrow C
\longrightarrow B\otimes W^\vee
\longrightarrow D\longrightarrow0
\quad\text{in }\mathcal H_a,
\qquad D=K_\le[1]\in\mathcal P((\beta,a]).
\tag{7}
\]
Thus the obstruction to the same epimorphism in the point-family heart is a fixed higher-phase cokernel. It cannot be omitted from a mass argument.

## The fixed cone couples two genuine equivalences

Let \(f:V\to B\otimes W^\vee\) be the full universal map, and define
\[
L=\operatorname{fib}(f).
\tag{8}
\]
Octahedrality applied to (4) and (6) gives
\[
H\longrightarrow L\longrightarrow K.
\tag{9}
\]
This is an actual HN cut at phase \(\beta\), so
\[
m(L)=m(H)+m(K),
\qquad L\in\mathcal P((\beta-1,a)).
\tag{10}
\]

Assume now generic minimum for the head, so ordinary evaluation \(W\to V_y\) is surjective on a dense open subset. Put \(k=w-u\ge0\). The composition of the extension class \(A_y\to V[1]\) with the universal map is exactly that evaluation, under
\[
\operatorname{Ext}^1(A_y,B)=V_y.
\tag{11}
\]
Consequently the pushout of \(V\to P_y\to A_y\) along \(f\) has middle object \(Q_y\oplus B^{\oplus k}\). Indeed, a rank-\(u\) matrix of extension classes becomes the universal \(u\)-dimensional extension after a basis change, with \(k\) split summands. This gives the coupled triangle
\[
\boxed{
L\longrightarrow P_y\longrightarrow
Q_y\oplus B^{\oplus(w-u)}
}
\tag{12}
\]
on the generic generation locus.

Let \(J=\ker_{\mathcal H_a}(f)\) and \(D=\operatorname{coker}_{\mathcal H_a}(f)\). They are fixed objects, independent of \(y\); the cokernel is the object in (7). The same construction yields
\[
\boxed{
0\longrightarrow J\longrightarrow P_y
\longrightarrow Q_y\oplus B^{\oplus(w-u)}
\longrightarrow D\longrightarrow0
\quad\text{in }\mathcal H_a.
}
\tag{13}
\]
This couples actual Fourier–Mukai point families. It does not replace either family by an arbitrary extension or assume that \(D=0\).

The cone \(L\) also has a direct spherical origin. The cohomology of \(R\) gives
\[
R\operatorname{Hom}(\mathcal O_Y[3],B)
\simeq\mathbf C\oplus W[-1]\oplus\mathbf C^{d-1}[-2].
\tag{14}
\]
Cancel the degree-zero quotient \(\mathcal O_Y[3]\to B\) inside full inverse-twist coevaluation. After shifting, the resulting triangle is
\[
S=T_B^{-1}(\mathcal O_Y[2])
\longrightarrow V
\longrightarrow B^{\oplus w}\oplus B[1]^{\oplus(d-1)}.
\tag{15}
\]
Comparison with (8) gives
\[
S\longrightarrow L\longrightarrow B[1]^{\oplus(d-1)}.
\tag{16}
\]
Therefore, when \(d=1\), the fixed first term of (12) is itself three-spherical:
\[
L\simeq T_B^{-1}(\mathcal O_Y[2]).
\tag{17}
\]
This conclusion uses the full spherical twist, including the higher Hom terms in (14).

## The tail twist compresses both endpoint phases

**Theorem.** At every point,
\[
\boxed{Q_y=T_B^{-1}k(y)\in\mathcal P((\beta,a)).}
\tag{18}
\]

Since \(R\operatorname{Hom}(E_y,B)\) has dimensions \((1,u,0,0)\), canceling the original tail quotient in inverse-twist coevaluation gives
\[
0\longrightarrow B^{\oplus u}\longrightarrow Q_y
\longrightarrow A_y\longrightarrow0
\quad\text{in }\mathcal H_a.
\tag{19}
\]
The extension is nonsplit because \(Q_y\) is a simple point image. Its maximum phase is strictly less than \(a\), by the stable-head argument used for \(P_y\).

For the lower endpoint, \(A_y[-1]\) belongs to \(\mathcal H_\beta\), and its map to \(B^{\oplus u}\) in (19) is the universal map defined by \(\operatorname{Ext}^1(A_y,B)\). Since \(B\) is simple in that heart, this map is epimorphic. If its kernel is \(J_y'\), then \(Q_y\simeq J_y'[1]\). All its phases are therefore strictly greater than \(\beta\). This proves (18).

In particular,
\[
m(Q_y)<m(A_y)+u\,m(B).
\tag{20}
\]
For \(u\ge2\), this is not automatically below the original mass \(m(A_y)+m(B)\). The interval compression is an actual equivalence effect, while its conversion to mass descent remains a separate inequality.

## The complete orbit of a single twist

Write \(h=m(E_y)\), \(q_y=m(Q_y)\), and \(s=m(B)\). For every integer \(n\ge1\), the entire tail-twist orbit has the exact profile
\[
\boxed{
\begin{aligned}
m(T_B^nE_y)&=h+n(u+1)s,\\
m(T_B^{-n}E_y)&=q_y+(n-1)(u+1)s.
\end{aligned}
}
\tag{21}
\]

For inverse powers after the first, use \(T_BB=B[-2]\). The new object fits a triangle whose added fixed term is
\[
B[2n-3]\oplus B[2n-2]^{\oplus u}
\quad\text{when passing from }T_B^{-(n-1)}E_y
\text{ to }T_B^{-n}E_y,
\qquad n\ge2.
\tag{22}
\]
For \(n=2\), its phases are at least \(\beta+1>a\), whereas (18) puts the previous object below \(a\). Every later block is another two phase units higher. These are HN cuts, so their masses add exactly. For forward powers, the newly added terms \(B[-2n]\oplus B[1-2n]^{\oplus u}\) lie strictly below all previous HN factors; this gives the first formula.

The original inverse-twist triangle also gives \(h\le q_y+(u+1)s\). Therefore only \(E_y\) and the first inverse twist \(Q_y\) can minimize mass along the entire integer orbit. Repeating the same tail twist cannot rescue a first inverse move that fails to decrease mass.

The line twist has the analogous profile. Put \(o=m(\mathcal O_Y)=m(V)+m(B)\) and \(p_y=m(P_y)\). Then
\[
\begin{aligned}
m(T_{\mathcal O_Y}^nE_y)&=h+n o,\\
m(T_{\mathcal O_Y}^{-n}E_y)&=p_y+(n-1)o,
\qquad n\ge1.
\end{aligned}
\tag{23}
\]
For the first forward step, the added \(\mathcal O_Y[1]\) has every phase below \(a-1<\beta\). Starting with the second inverse step, the added \(\mathcal O_Y[2n]\) has every phase above the previous object. Subsequent blocks are separated by two phase units, while the HN width of \(\mathcal O_Y\) is less than two by the exact line HN cut. Hence these too are genuine HN sums. Since \(h\le p_y+o\), only the original point and its first inverse line twist can minimize along this orbit.

## A finite comparison for the composed orbit

On the generic generation locus, applying \(R\operatorname{Hom}(-,B)\) to the inverse-line point triangle gives
\[
R\operatorname{Hom}(P_y,B)
\simeq\mathbf C^{w-u}\oplus\mathbf C^{d-1}[-1].
\tag{24}
\]
Indeed, the relevant map is \(R\Gamma(R)\to L i_y^*R\); its degree-zero map is an isomorphism and its degree-one map is ordinary evaluation \(W\to V_y\). This establishes (24), including the required generic-locus restriction.

Set
\[
c=w-u+d-1,\qquad z_y=m(T_B^{-1}P_y).
\tag{25}
\]
The composed orbit has the exact profile
\[
\boxed{
\begin{aligned}
m(T_B^nP_y)&=p_y+n c s,&&n\ge0,\\
m(T_B^{-n}P_y)&=z_y+(n-1)c s,&&n\ge1.
\end{aligned}
}
\tag{26}
\]
For forward twists, the added terms are shifts of \(B[-2]^{\oplus(w-u)}\oplus B[-1]^{\oplus(d-1)}\), below the phase interval \((a-1,a)\) of \(P_y\). The first inverse twist has maximum phase less than \(a\); the second adds \(B[1]^{\oplus(w-u)}\oplus B[2]^{\oplus(d-1)}\), strictly above \(a\). Thereafter the added blocks are separated by two phase units, proving exact additivity.

Thus among all \(T_B^nT_{\mathcal O_Y}^{-1}E_y\), only \(P_y\) and \(T_B^{-1}P_y\) need be compared for minimum mass. If \(c=0\), (24) vanishes and the tail twist fixes \(P_y\) on this generic locus. This is not asserted at the evaluation-defect points.

## What the coupled construction does not bound

The subsequent [alternating-twist theorem](general-coupled-orbit-selection.md) identifies the composed family with the full inverse twist by the fixed sphere when \(\operatorname{End}(V)=\mathbb C\). It also computes the higher evaluation terms omitted by the original coupled map. Vanishing of the fixed lower-band kernel gives actual strict mass descent from the first inverse-line family when \(w>u\), but neither that vanishing nor descent below the optimized original family is proved.

Equations (12)–(17) provide a fixed geometric cone relating two genuine equivalence moves, and identify it as spherical in the simple-bundle branch. They do not justify discarding the higher-phase cokernel in (7), replacing a mass triangle inequality by an equality, or comparing \(m(C)\) directly with \(w\,m(B)\) merely from the epimorphism in the rotated heart. The kernel in (6) can contribute central-charge cancellation.

The exact orbit profiles reduce infinitely many powers of these specific twists to finitely many first-step candidates. They also show why the established phase compression does not iterate into an automatic decreasing-mass algorithm. Arbitrary alternating words change the relevant HN structure and are not covered by (21), (23), or (26).

No result here forces \(P_y\), \(Q_y\), or \(T_B^{-1}P_y\) below the optimized original height. A bound on the fixed band kernel and cokernel, or an additional control of the mass of the spherical cone in (17), is still needed. No unrestricted partner finiteness or global counterfamily is claimed.
