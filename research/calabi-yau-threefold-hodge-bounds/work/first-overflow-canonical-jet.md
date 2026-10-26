# The first overflow canonical jet

Date: 2026-10-27. Status: exact local evaluation module and canonical surjectivity theorem, pending separate mathematical review. The concentrated non-Gorenstein attachment just beyond the primitive multiplicity range does not obstruct canonical evaluation. Its degree-three inverse ideal is necessarily noninvertible, so a hypothetical extra section would produce a pencil of degree at most two on the normalization, which is excluded. The remaining higher mixed layers and global relation maps are outside this statement.

## Setup and result

Use the actual canonical surface model $Y$ and an end singularity

$$
Y:\ xy=z^N,
\qquad E:\ y=z=0,
\qquad N\ge2.
\tag{1}
$$

Consider a selected fixed multiplicity

$$
m=N+r,\qquad 1\le r<N.
\tag{2}
$$

Locally its divisorial ideal is $y(y,z^r)$. A canonical member can be written $y\,g=0$, where

$$
g=ay+bz^r.
\tag{3}
$$

Let $C$ be its actual integral residual moving curve. Suppose its reduced attachment to $E$ is concentrated at the Du Val point $p$, with

$$
C\cap E=3p,
\qquad a,b\in\mathfrak m,
\qquad b(x,0,0)=x^2u(x),\quad u(0)\ne0.
\tag{4}
$$

These are the concentrated rank-zero conditions, not an assertion that such data are realized by an actual source. Let

$$
I=I_{E/Y}\mathcal O_C,
\qquad B_0=\omega_C/I\omega_C,
\qquad \Gamma\longrightarrow C\text{ its normalization}.
\tag{5}
$$

The normalization in the actual source has large genus and is nonhyperelliptic by [the moving-curve argument](even-cover-quartic-generator-bound.md#the-moving-curve-is-not-hyperelliptic). Then

$$
\boxed{
B_{0,p}\simeq
\mathbf C e_1\oplus\mathbf C[x]/(x^2)e_2,
\qquad
\dim\operatorname{coker}\bigl[H^0(C,\omega_C)\to H^0(B_0)\bigr]
=h^0(C,I^{-1})-1=0,
}
\tag{6}
$$

Here $I^{-1}=\mathcal Hom_C(I,\mathcal O_C)$ is an actual noninvertible rank-one torsion-free sheaf of degree three. In particular,

$$
\boxed{H^0(C,\omega_C)\twoheadrightarrow H^0(B_0).}
\tag{7}
$$

No assumption that $\Gamma$ is nontrigonal is needed. The argument excludes the would-be pencil before any surface extension or ambient section-lifting step.

## The exact local canonical module

Write

$$
f=xy-z^N,
\qquad \Delta=xb+az^{N-r}.
$$

Linkage gives the residual ideal

$$
I_C=(f,g,\Delta).
\tag{8}
$$

The two displayed syzygies

$$
-af+xg-z^r\Delta=0,
\qquad
-bf-z^{N-r}g+y\Delta=0
\tag{9}
$$

give its Hilbert–Burch matrix. Dualizing that resolution presents the canonical module with generators $e_1,e_2$ and relations

$$
ae_1+be_2=0,
\qquad xe_1-z^{N-r}e_2=0,
\qquad z^re_1-ye_2=0.
\tag{10}
$$

Equivalently the module is the residual canonical ideal $(y,z^r)$, with $e_1=y$, $e_2=z^r$, up to its invertible dualizing twist. Since $I=(y,z)$, reduction modulo $I$ turns (10) into

$$
xe_1=0,
\qquad a(x,0,0)e_1+x^2u(x)e_2=0.
\tag{11}
$$

The first term in the second relation vanishes because $a(x,0,0)\in(x)$. Thus the remaining relation is $x^2e_2=0$, proving the module description in (6). In particular its length is three. Its quotient by the maximal ideal is the two-dimensional canonical fibre; the class $xe_2$ is the single additional jet.

The factor $y$ in the full fixed ideal does not change this local canonical module: multiplication by $y$ identifies the residual ideal $(y,z^r)$ with the attachment ideal $y(y,z^r)$ on the integral curve $C$. It therefore does not remove the extra class in (11).

## Duality identifies the obstruction

For an integral Cohen–Macaulay curve the canonical module is semidualizing, so

$$
\mathcal Hom_C(\omega_C,\omega_C)=\mathcal O_C.
\tag{12}
$$

Working as fractional rank-one modules in the function field, this gives

$$
\mathcal Hom_C(I\omega_C,\omega_C)
=(\omega_C:I\omega_C)
=(\mathcal O_C:I)=I^{-1}.
\tag{13}
$$

Indeed $fI\omega_C\subseteq\omega_C$ holds exactly when $fa\in\operatorname{End}(\omega_C)=\mathcal O_C$ for every local $a\in I$.

The exact sequence

$$
0\longrightarrow I\omega_C\longrightarrow\omega_C\longrightarrow B_0\longrightarrow0
\tag{14}
$$

and curve duality now give

$$
\dim\operatorname{coker}\bigl[H^0(\omega_C)\to H^0(B_0)\bigr]
=h^1(I\omega_C)-h^1(\omega_C)
=h^0(I^{-1})-1.
\tag{15}
$$

Canonical duality is an involution on rank-one torsion-free modules on this Cohen–Macaulay curve. Therefore $\chi(I^{-1})=-\chi(I\omega_C)$. If $g=p_a(C)$, equation (14) and $\operatorname{length}B_0=3$ give

$$
\chi(I\omega_C)=g-1-3=g-4,
\qquad
\boxed{\deg I^{-1}=\chi(I^{-1})+g-1=3.}
\tag{16}
$$

This computation uses the actual canonical quotient, rather than inferring the degree of a dual from the length of an ideal quotient on a non-Gorenstein curve.

## The inverse ideal is not invertible

Set $F=I^{-1}$. It contains $\mathcal O_C$ and agrees with it away from $p$. Thus (16) gives

$$
\operatorname{length}(F_p/\mathcal O_{C,p})=3.
\tag{17}
$$

The actual ideal $I$ also has colength three: modulo $(y,z)$, the residual equation $\Delta$ becomes $x^3u(x)$ by (4). Suppose $F_p$ were invertible. As a fractional ideal it could then be written $h^{-1}\mathcal O_{C,p}$; the inclusion $1\in F_p$ implies $h\in\mathcal O_{C,p}$. Since $IF\subseteq\mathcal O_C$, one would have

$$
I_p\subseteq h\mathcal O_{C,p},
\qquad
\operatorname{length}(\mathcal O_{C,p}/h\mathcal O_{C,p})
=\operatorname{length}(F_p/\mathcal O_{C,p})=3.
\tag{18}
$$

Both ideals in (18) have colength three, so $I_p=h\mathcal O_{C,p}$. This is impossible. All three residual equations $f,g,\Delta$ have order at least two, so $x,y,z$ remain independent in the cotangent space of $C$ at $p$. The generators $y,z$ of $I_p$ are consequently independent modulo $\mathfrak m_CI_p\subseteq\mathfrak m_C^2$. Therefore $I_p$ has two minimal generators and is not principal. We conclude

$$
\boxed{F_p\text{ is not free}.}
\tag{19}
$$

## A nonfree generated pencil loses degree under normalization

Let $G$ be any rank-one torsion-free sheaf on an integral projective curve, generated by two global sections. Its normalized pullback modulo torsion is a line bundle $P$, generated by the same two sections. Choose a general linear combination $s$ whose normalized zeros avoid the finite preimage of the singular and nonfree loci. This is possible because $P$ is generated by the two sections.

The quotient $G/s\mathcal O_C$ is zero-dimensional, with length $\deg G$. Away from the finite bad locus, its lengths are precisely the zero multiplicities of the normalized section, totaling $\deg P$. At a nonfree point, $G_p/s\mathcal O_{C,p}$ has positive length: otherwise $s$ would generate a free stalk. Hence

$$
\boxed{
\deg P\le\deg G,
\qquad
G\text{ noninvertible}\quad\Longrightarrow\quad\deg P\le\deg G-1.
}
\tag{20}
$$

This strict correction is essential for the inverse ideal above.

Suppose the cokernel in (15) were nonzero. Choose $f\in H^0(F)$ independent of $1$ and set

$$
G=\mathcal O_C+f\mathcal O_C\subseteq F.
\tag{21}
$$

If $G\ne F$, its finite quotient in $F$ has positive length, so $\deg G\le2$. If $G=F$, it has degree three but is noninvertible by (19), so the strict part of (20) applies. In either case the normalized pencil has degree at most two. Its two sections are independent, so it defines a nonconstant morphism

$$
\Gamma\longrightarrow\mathbf P^1\quad\text{of degree at most two}.
\tag{22}
$$

Large genus excludes degree one, and the already established nonhyperellipticity excludes degree two. Thus $h^0(F)=1$, and (15) proves the surjectivity in (7).

## The normal character leaves no bottom obstruction

Put $A_E=2K_Y|_E$, and retain the actual normal character $T=K_Y|_E\otimes\mathcal O_E(-p)$. The two-dimensional section space of $A_E$ acts on the bottom mixed quotient through its restriction to the first jet at $p$. If

$$
A_E\not\cong\mathcal O_E(2p),
\tag{23}
$$

the evaluation onto that length-two jet is an isomorphism: the kernel and cokernel are the cohomology of a nontrivial degree-zero line bundle. The pencil therefore supplies both a unit and an independent linear term in $x$. Global canonical generation supplies the two classes modulo $xB_0$, and multiplication by that linear term supplies $xe_2$. Thus this pencil action already fills the bottom mixed module.

If $A_E\cong\mathcal O_E(2p)$, the pencil is ramified at $p$: one section vanishes to order two, and its evaluation modulo $x^2$ is zero. Its image acts by multiples of a unit on (6). Nevertheless (7) already supplies every class of $B_0$, so the bottom mixed target is filled in this case as well. Since

$$
A_E=\mathcal O_E(2p)\otimes T^2,
\tag{24}
$$

this includes the nontrivial two-torsion character, despite its ramification at the attachment point.

These assertions concern the canonical evaluation and the action of the elliptic pencil on its bottom module. They do not prove that every higher mixed layer is filled for $m>N$, nor identify the full quartic quotient. The degree-one-by-three products and the transgression of quadratic relations on the fixed scheme remain separate global maps. No surface or ambient pencil is produced: the hypothetical degree-three inverse-ideal pencil is excluded by its exact nonfree correction before such a transfer is needed.
