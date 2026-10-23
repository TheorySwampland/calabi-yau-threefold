# A linear sextic tangent outside the top tangent span

Date: 2026-10-23. Status: explicit algebraic counterexample with a flat family. A socle-five Artin Gorenstein algebra can have no linear annihilator and no weight-minus-six tangent, while possessing a nonzero weight-minus-five tangent that fixes every relation of degree at most five. Thus those Artin conditions do not imply generation of the latter tangents by linear multiples of weight-minus-six tangents. No normal-domain or Calabi–Yau section-ring realization is claimed.

## The algebra

Over $\mathbf C$, let

$$
P=\mathbf C[x_1,x_2,u,z,w],
\qquad \deg x_1=\deg x_2=1,\quad\deg u=2,\quad\deg z=\deg w=3,
\tag{1}
$$

and put $Q=P/I$, where

$$
\begin{aligned}
I=(\,&x_1^2,x_2^2,\ x_1u,x_2u,\ u^2,x_1w,x_2w,\ uz,\ uw-x_1x_2z,\\
&z^2,zw,w^2\,).
\end{aligned}
\tag{2}
$$

This is the connected sum of $\mathbf C[x_1,x_2,z]/(x_1^2,x_2^2,z^2)$ and $\mathbf C[u,w]/(u^2,w^2)$, identifying their degree-five socles $x_1x_2z=uw=s$. A graded vector-space basis is

$$
1;\quad x_1,x_2;\quad x_1x_2,u;\quad z,w;\quad x_1z,x_2z;\quad s.
\tag{3}
$$

In particular, $Q$ has Hilbert function $(1,2,2,2,2,1)$. Multiplication gives perfect pairings in complementary degrees: $x_1$ pairs with $x_2z$, $x_2$ with $x_1z$, $x_1x_2$ with $z$, and $u$ with $w$. Hence $Q$ is Artin Gorenstein with socle degree five. Both cubic generators are primitive.

For $v=ax_1+bx_2$, one has $vx_1=b x_1x_2$ and $vx_2=a x_1x_2$. Consequently

$$
(\operatorname{ann}_Q Q_1)_1=0,
\qquad
(\operatorname{ann}_Q Q_1)_2=\langle x_1x_2,u\rangle,
\qquad Q_1^2=\langle x_1x_2\rangle.
\tag{4}
$$

Thus the example also has a primitive quadratic annihilator, as in the [top-tangent vanishing criterion](indecomposable-annihilator-top-tangent-vanishing.md#the-algebraic-criterion).

## The top tangent vanishes

The only displayed relations of degree six are $z^2,zw,w^2$; all others have degree at most five. A degree-minus-six conormal homomorphism therefore has possible values only

$$
z^2\longmapsto a,\qquad zw\longmapsto b,\qquad w^2\longmapsto c,
\qquad a,b,c\in\mathbf C.
\tag{5}
$$

The polynomial syzygies $uz^2=z(uz)$, $x_1zw=z(x_1w)$, and $x_1w^2=w(x_1w)$ force $ua=x_1b=x_1c=0$ in $Q$. Since $u$ and $x_1$ are nonzero, all three constants vanish. There are no degree-minus-six derivations $P\to Q$, because the variable weights are at most three. Hence

$$
\boxed{T_Q^1(-6)=0.}
\tag{6}
$$

## The flat family

Choose any $\ell\in\langle x_1,x_2\rangle$, and give a parameter $t$ weight five. Replace only the relation $z^2$ in (2) by

$$
z^2-t\ell.
\tag{7}
$$

The resulting algebra is flat over $D=\mathbf C[t]$. To verify this directly, first form

$$
A_t=D[x_1,x_2,z]/(x_1^2,x_2^2,z^2-t\ell),
\qquad B_D=D[u,w]/(u^2,w^2).
\tag{8}
$$

The first algebra is free over $D$ of rank eight: the monic quadratic relation in $z$ makes it free of rank two over the free rank-four algebra $D[x_1,x_2]/(x_1^2,x_2^2)$. The second is free of rank four. Both have augmentations to $D$ sending the displayed variables to zero. The element $s_A=x_1x_2z$ still annihilates the augmentation ideal of $A_t$, since $zs_A=t x_1x_2\ell=0$; the analogous element of $B_D$ is $s_B=uw$.

The fibre product $A_t\times_D B_D$ is free of rank eleven. Quotient by the relation $s_A-s_B$ identifies two basis elements, and its generated ideal is exactly the free rank-one module $D(s_A-s_B)$, because both socles annihilate the respective augmentation ideals. The quotient is therefore free of rank ten, with the basis (3). Its presentation is precisely (2) with the single replacement (7). Every relation of degree at most five remains unchanged.

The first-order restriction of this family gives a conormal homomorphism $z^2\mapsto\ell$, with all other displayed relations sent to zero. It is nonzero when $\ell\ne0$, and degree-minus-five ambient derivations vanish. Therefore it defines a nonzero class in $T_Q^1(-5)$.

## The exact failure of generation

Let $E_5(Q)$ be the subspace of $T_Q^1(-5)$ whose conormal maps kill every relation of degree at most five. This condition is unambiguous because the ambient derivations in this degree vanish. The flat family realizes every assignment $z^2\mapsto\ell\in Q_1$, with $zw,w^2\mapsto0$.

Conversely, the identities $x_i zw=z(x_iw)$ and $x_iw^2=w(x_iw)$, for $i=1,2$, force the images of $zw$ and $w^2$ under any element of $E_5(Q)$ to annihilate $Q_1$. Equation (4) makes both images zero. There are no other possible generator values. Consequently

$$
\boxed{E_5(Q)\simeq Q_1\simeq\mathbf C^2,
\qquad Q_1\,T_Q^1(-6)=0.}
\tag{9}
$$

This example has two primitive cubic generators. It does not contradict a generation result using the domain property when the actual section ring has only one sextic relation. It shows that socle-five duality, generation in degrees at most three, vanishing of $(\operatorname{ann}_Q Q_1)_1$, and the presence of a primitive quadratic annihilator do not by themselves prove the proposed generation statement. Additional geometry or a property of the full normal section ring is needed.
