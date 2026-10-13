# Negative section on the exceptional quadric

Date: 2026-10-14.

Status: new deduction, pending review. This note isolates the section restriction and cone obstruction needed in the remaining divisorial branch. It does not invoke a classification of nef bundles directly on singular quadrics.

## Setup

Let $F=Q^m\subset\mathbb P^{m+1}$ be an integral normal quadric, let $L=\mathcal O_F(1)$, and let $q$ be the rank of its defining quadratic form. In the application, $m=r+1\ge9$, and there is an exact sequence of vector bundles

$$
0\longrightarrow G\longrightarrow B\longrightarrow\mathcal O_F\longrightarrow0,
\qquad
\operatorname{rank}G=m-2,
\qquad
\det G=L^{\otimes2},
$$

where $G$ is nef. The geometric construction supplies a nonzero section

$$
t_F\in H^0(F,B\otimes L^{-1}).
$$

The deduction below needs these hypotheses, including that the quotient $B\to\mathcal O_F$ is a surjection of vector bundles. It does not replace a sheaf quotient defined only away from a zero locus by a bundle quotient.

## Factorization

Tensor the exact sequence by $L^{-1}$. Since $H^0(F,L^{-1})=0$, the section $t_F$ has a unique preimage

$$
0\ne u\in H^0(F,G\otimes L^{-1}).
$$

Suppose $q\ge5$. A general linear subspace complementary to the vertex cuts out a smooth quadric

$$
D\simeq Q^{q-2}\subset F.
$$

These sections cover the smooth locus of $F$, so $D$ can be chosen not to lie in the zero locus of $u$. Consequently

$$
H^0(D,G|_D(-1))\ne0.
$$

The restriction remains nef and has determinant $\mathcal O_D(2)$.

## Smooth restriction

The relevant primary classifications are Ohno's Theorem 1.1 in [the quadric threefold paper](https://arxiv.org/pdf/2311.02836) and Theorem 1.1 in [the higher-dimensional hyperquadric paper](https://arxiv.org/pdf/2312.09470). Both assume a smooth quadric over an algebraically closed field of characteristic zero.

Here is the complete filter imposed on those lists by $H^0(V(-1))\ne0$, with $s=\operatorname{rank}V$ and $d=\dim D\ge3$.

| Retained form | Dimension restriction | $h^0(V(-1))$ |
| --- | --- | --- |
| $\mathcal O(2)\oplus\mathcal O^{s-1}$ | Any $d\ge3$ | $d+2$ |
| $\mathcal O(1)^2\oplus\mathcal O^{s-2}$ | Any $d\ge3$ | $2$ |
| $\mathcal O(1)\oplus S\oplus\mathcal O^{s-3}$ | $d=3$ | $1$ |
| $\mathcal O(1)\oplus S^\pm\oplus\mathcal O^{s-3}$ | $d=4$ | $1$ |
| $0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^s\to V\to0$ | Any $d\ge3$ | $1$ |

For the threefold paper, these are exactly cases (1)–(4); cases (5)–(9) have $H^0(V(-1))=0$. For the higher-dimensional paper, they are exactly cases (1)–(4); cases (5)–(10) have $H^0(V(-1))=0$.

This vanishing check uses the displayed resolutions in the cited theorems, intermediate cohomology vanishing for line bundles on a smooth quadric, and the standard arithmetically Cohen–Macaulay property of spinor bundles. In particular, the rank-four spinor quotient cases on $Q^5$ and $Q^6$ disappear: after twisting their presentation by $-1$, both $H^0(S(-1))$ and $H^1(\mathcal O(-1))$ vanish.

For completeness, the length-two resolution in the threefold case (9) causes no exception. After twisting it by $-1$, put

$$
K=\operatorname{coker}\bigl(\mathcal O(-3)\longrightarrow\mathcal O(-2)^4\bigr).
$$

Then $H^1(K)=0$, using $H^1(\mathcal O(-2))=H^2(\mathcal O(-3))=0$, and

$$
0\longrightarrow K\longrightarrow\mathcal O(-1)^{s+3}
\longrightarrow V(-1)\longrightarrow0
$$

gives $H^0(V(-1))=0$.

Thus for $q\ge7$, the smooth restriction has only a split form or the single line-bundle presentation in the last row. For $q=5,6$, the remaining spinor form is excluded by the next argument.

## Cone obstruction

**Lemma.** Let $D=Q^d$ be smooth with $d\ge3$, let $C(D)$ be its projective cone with a point vertex, and let $V$ be a vector bundle on $C(D)$. Write $h=c_1(\mathcal O_D(1))$. Then

$$
c_2(V|_D)\in\mathbb Z h^2\subset H^4(D,\mathbb Z).
$$

In particular, the integer

$$
\int_D c_2(V|_D)h^{d-2}
$$

is even.

**Proof.** Resolve the cone by

$$
\nu:T=\mathbb P_D\bigl(\mathcal O_D\oplus\mathcal O_D(1)\bigr)
\longrightarrow C(D),
$$

using the quotient convention, with projection $\pi$ and tautological class $\zeta$. There are disjoint sections $D_0,D_\infty$ corresponding to the quotients onto $\mathcal O_D$ and $\mathcal O_D(1)$, respectively. The morphism $\nu$ contracts $D_0$ to the vertex, identifies $D_\infty$ with the base $D$, and

$$
\zeta|_{D_0}=0,
\qquad
\zeta|_{D_\infty}=h.
$$

The integral projective-bundle formula gives unique classes

$$
a\in H^4(D,\mathbb Z),\qquad b\in H^2(D,\mathbb Z)
$$

such that

$$
c_2(\nu^*V)=\pi^*a+\zeta\,\pi^*b.
$$

Since $\nu^*V|_{D_0}$ is a constant vector bundle, restriction to $D_0$ gives $a=0$. Restriction to $D_\infty$ then gives

$$
c_2(V|_D)=hb.
$$

Now $H^2(D,\mathbb Z)=\mathbb Z h$, and $\int_Dh^d=2$. This proves both assertions. The same proof works in the Chow ring. $\square$

Apply the lemma to $G$. Since $F$ is singular when $q=5$ or $6$ and $m\ge9$, choose any point $v$ of its vertex. The join of $v$ and the chosen base $D$ is a point cone

$$
C(D)\subset F.
$$

The restriction $G|_{C(D)}$ is still locally free.

For the retained spinor form on either $D=Q^3$ or $D=Q^4$,

$$
c_1(S)=h,\qquad
\int_Dc_2(S)h^{d-2}=1,
$$

where $S$ means $S^\pm$ in dimension four. Therefore

$$
\int_Dc_2\bigl(\mathcal O(1)\oplus S\oplus\mathcal O^k\bigr)h^{d-2}
=\int_D(h^2+c_2(S))h^{d-2}
=2+1=3.
$$

This contradicts the evenness in the lemma. Hence the spinor form cannot be the restriction of $G$.

## Source precision

The spinor normalizations here are the globally generated ones used by Ohno.

* On $Q^3$, [Ohno, arXiv:2311.02836v1](https://arxiv.org/pdf/2311.02836), Section 3, printed/PDF page 5, states that $c_1(S)=h$ and $c_2(S)$ is the class of a line. The same paragraph states acyclicity of $S(-1),S(-2),S(-3)$. The notation paragraph on page 2 gives $h^2=2l$ and $hl=1$.
* On $Q^4$, [Ohno, arXiv:2312.09470v1](https://arxiv.org/pdf/2312.09470), Section 3, printed/PDF page 7, begins with the identities $c_2(S^\pm)^2=1$ and $c_2(S^\pm)h^2=1$. Page 6 records $c_1(S^\pm)=h$. Section 5, page 9, also identifies the two second Chern classes with the two plane classes.

These are sufficient numerical data for the parity argument; no choice of naming the two rulings is needed.

## Output

For every $q\ge5$, the nonzero section $t_F$ forces a smooth base restriction $G|_D$ to have one of precisely three forms:

$$
\mathcal O(2)\oplus\mathcal O^{s-1},
\qquad
\mathcal O(1)^2\oplus\mathcal O^{s-2},
\qquad
0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^s
\to G|_D\to0.
$$

All three have $H^1(D,G|_D(t))=0$ for every integer $t$. This supplies the smooth starting section for the separate hyperplane lifting argument. The calculation treats the previously problematic quadratic ranks five through eight without any assumption that the exceptional quadric is smooth.
