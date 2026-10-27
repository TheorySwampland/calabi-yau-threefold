# Rees specialization and the missing joint filtration

Date: 2026-10-27. Status: an actual kernel bound in every symmetric degree, a formal flag along a smooth rational quotient curve, and an exact distinction between flatness of a Rees family and base change for its powers. No specialization carrying the Newton compensation theorem to the arbitrary actual evaluation ideal has been constructed.

## The actual power tower

Use the bundle \(G\), its complete section space \(V\), and its evaluation image \(\mathcal F\) from [the actual Segre analysis](general-determinant-evaluation-segre.md). Let \(\nu:\overline C\to C\) be a negative horizontal quotient curve in the low-degree range, with

\[
\overline C=\mathbf P^1,
\qquad \nu^*G=\mathcal O(n_C+1)\oplus\mathcal O(-1),
\qquad n_C=NC.
\]

Suppose evaluation has generic rank one along \(C\). Its actual normalized image is a line

\[
S_C=\mathcal O(n_C+1)(-Z_C),
\qquad a_C=\deg S_C\ge0.
\]

For each \(m\ge1\), define the actual symmetric image

\[
\mathcal R_m=
\operatorname{im}\bigl(\operatorname{Sym}^mV\otimes\mathcal O_Z
\longrightarrow\operatorname{Sym}^mG\bigr),
\qquad
B_{m,C}=(\nu^*\mathcal R_m)/\mathrm{torsion}.
\tag{1}
\]

The bundle \(B_{m,C}\) is globally generated. Its image in \(\operatorname{Sym}^m\nu^*G\) is precisely \(S_C^m\), because the original evaluation image is \(S_C\). Thus

\[
0\longrightarrow K_{m,C}
\longrightarrow B_{m,C}
\longrightarrow S_C^m
\longrightarrow0.
\tag{2}
\]

The same quotient-by-positive-summands argument as for \(m=1\) proves

\[
\boxed{
K_{m,C}=\bigoplus_j\mathcal O(b_{m,j})
\quad\Longrightarrow\quad
\sum_j\max(-b_{m,j},0)\le m a_C\le m(n_C+1).
}
\tag{3}
\]

This is verified for the actual evaluation algebra in every symmetric degree. It allows singular \(C\) and isolated rank-zero points, as in the normalized degree-one calculation.

The distinction between symmetric degree and normal order remains essential. In a rank-one presentation \(\mathcal F=\ker(G\to Q_B)\), the pieces involving \(\mathcal I_B^j\) occur in filtrations with graded terms of the form

\[
A_C^{m-j}Q^j\otimes
\frac{\mathcal I_B^j}{\mathcal I_C\mathcal I_B^j}.
\tag{4}
\]

They need not be direct summands of (2). Extension classes can combine positive and negative graded pieces. Moreover, (4) records only the minimal generators along \(C\), not every deeper normal-order initial form.

## The required base change

Let \(R\) be flat over a discrete valuation ring with parameter \(t\), and let \(\mathcal I\subset R\) be an ideal. There is a natural surjection in every degree

\[
\frac{\mathcal I^m}{t\mathcal I^m}
\longrightarrow
\left(\frac{\mathcal I+(t)}{(t)}\right)^m.
\tag{5}
\]

Its kernel is

\[
\frac{\mathcal I^m\cap tR}{t\mathcal I^m}.
\tag{6}
\]

Consequently, identifying the special fiber of the total Rees algebra with the Rees algebra of the special ideal requires

\[
\boxed{
\mathcal I^m\cap tR=t\mathcal I^m
\quad\text{for every }m\ge1.
}
\tag{7}
\]

Since \(t\) is a nonzerodivisor on \(R\), this is equivalent to \((\mathcal I^m:t)=\mathcal I^m\), or flatness of every quotient \(R/\mathcal I^m\) over the parameter ring.

Flatness of \(\bigoplus_m\mathcal I^m\) itself is weaker. In the present domain setting it is already torsion-free over the parameter ring and hence flat. That assertion alone does not make (5) injective. A proposed specialization must check the power-wise condition (7), or retain the additional components and graded classes caused by its failure.

## A degree-two failure of the bridge

A small calculation exhibits the distinction. In \(\mathbb C[t,x,y]\), put

\[
f=x^2+t y^3,
\qquad g=xy,
\qquad h=y^4,
\qquad \mathcal I=(f,g,h).
\tag{8}
\]

The quotient by \(\mathcal I\) is free over \(\mathbb C[t]\), with basis

\[
1,x,y,y^2,y^3.
\]

For \(t\ne0\), the identity \(yf-xg=t h\) makes the fiber ideal a complete intersection of colength and Hilbert–Samuel multiplicity five. At \(t=0\), the ideal is

\[
J=(x^2,xy,y^4),
\]

with the same colength but Hilbert–Samuel multiplicity six. The latter value is twice the area of its Newton region: the two adjacent determinants are two and four.

The failure is already visible in the second power:

\[
\boxed{t y^7=fh-y^2g^2\in\mathcal I^2,
\qquad y^7\notin\mathcal I^2.}
\tag{9}
\]

The second assertion follows after reduction modulo \(t\), since \(y^7\notin J^2\). Thus \(R/\mathcal I^2\) has parameter torsion, although \(R/\mathcal I\) is flat. The special fiber of the flat total Rees algebra has an extra degree-two class and is not the ordinary Rees algebra of \(J\).

This example diagnoses the proposed specialization argument. It is not asserted to be the actual global Calabi–Yau evaluation ideal.

There is also a direct blind spot in the power-kernel bounds. For

\[
I=(x^2+y^3,xy)\subset\mathbb C[[x,y]],
\]

one has

\[
y^4=y(x^2+y^3)-x(xy)\in(x,y)I.
\tag{10}
\]

Nevertheless \(y^4\) is a minimal generator of the ordinary normal-order initial ideal \((x^2,xy,y^4)\). It is invisible in \(I/(x,y)I\). The analogous phenomenon in degree \(m\) is invisible in \(I^m/(x,y)I^m\). Therefore varying the symmetric degree in (3) does not by itself supply control of every normal-order initial generator.

## A global formal flag

A smooth rational curve does admit one useful intrinsic filtration. Suppose

\[
\mathcal N_{C/Z}=\mathcal O(a)\oplus\mathcal O(-a-2),
\qquad a\ge-1.
\]

The negative normal direction extends to a smooth formal Cartier surface \(S\) through \(C\), with

\[
\mathcal N_{C/S}=\mathcal O(-a-2),
\qquad \mathcal N_{S/Z}|_C=\mathcal O(a).
\tag{11}
\]

Here only a formal surface is asserted. One can construct it by solving for a graph in the other normal direction on a two-chart cover of \(C\). At the successive graph orders, the discrepancy is a Čech cocycle in

\[
H^1\bigl(\mathbf P^1,
\mathcal O(a+k(a+2))\bigr)=0,
\qquad k\ge1.
\tag{12}
\]

The vanishing permits compatible correction at every order. The intrinsic formal neighborhood of \(C\) in \(S\) is the completion of the total space of \(\mathcal O(-a-2)\): the corresponding base-coordinate and fiber-coordinate corrections lie in

\[
H^1\mathcal O(2+k(a+2))=0,
\qquad
H^1\mathcal O((k-1)(a+2))=0.
\tag{13}
\]

These are the usual successive coordinate obstructions for comparing an embedding with its normal bundle; the general cohomological framework is discussed in [Abate–Bracci–Tovena, *Embeddings of submanifolds and normal bundles*](https://arxiv.org/abs/math/0612449).

The flag \(C\subset S\subset\widehat Z_C\) consequently gives a global multiplicative iterated normal filtration with split associated graded normal algebra. It does not linearize the entire threefold neighborhood, and it does not imply (7) for the evaluation ideal. Standard-basis completion in this filtration can still introduce initial generators of the kind in (10).

A splitting of the degree-one generator bundle on \(\mathbf P^1\) also does not automatically lift its summands through this entire formal neighborhood. Thus the existence of the flag and the compatibility required by the Newton theorem are separate assertions.

## What the bounded kernel degree does not bound

The current coarse multiplicity estimate reduces the most difficult low-degree horizontal support to \(LC\le7\). The branch and contact calculations then give \(NC\le12\). This bounds the negative-degree budget in (3), but not all transverse orders.

For example, in the split normal algebra of \(\mathcal O\oplus\mathcal O(-2)\), the ideals \((x^r,y)\) have generator degrees \((0,2)\) for every \(r\ge1\). Their contribution to the budget \(\sum\max(1-m_j,0)\) is always one. This only disproves an inference of a uniform order bound from that budget; no actual evaluation realization is claimed. Such zero-weight growth is harmless in the proved Newton sign, so controlling its order is not itself necessary for a sign theorem.

## Remaining bridge

The actual conclusions obtained here are the tower (3), the canonical normal filtration, and the formal flag (11) when the reduced curve is smooth. A successful specialization must additionally control the joint filtration

\[
\bigl\{\mathcal I_B^m\cap\mathcal I_C^k\bigr\}_{m,k\ge0}.
\tag{14}
\]

One sufficient route would establish power-wise base change (7), transport the relevant negative generator budget to a compatible monomial special fiber, and retain all point and intersecting-stratum contributions. Alternatively, a proof could work directly with the full initial Rees algebra, including its higher-degree generators, and derive the Segre inequality from joint-filtration constraints. Neither has been verified for the actual ideal.

The earlier Newton compensation is therefore still not a general sign theorem. The obstruction is now more precise than unspecified flatness: it is power-wise base change together with control of higher normal-order generators that are invisible to the normalized kernel of every fixed symmetric degree.
