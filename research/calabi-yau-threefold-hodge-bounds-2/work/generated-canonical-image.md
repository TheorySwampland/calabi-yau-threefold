# Birationality of the generated canonical image

Date: 2026-10-28. Starting state: `7c2b350`. Status: new applications of classical adjoint birationality and vanishing to the actual generated model; pending separate mathematical review. The point positivity and effective generation construction are inherited inputs, used with their recorded evidence status. No independent audit of those inputs or of the supplied papers is asserted.

## Result

Use the actual generated construction in [the crepant-volume recovery note](crepant-volume-recovery.md#an-actual-generated-pencil). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is its stated nef-big minimum selector, $V=H^3\ge27^4$, and

$$
a:T=\operatorname{Bl}_{Q}X\longrightarrow X,\qquad
E=\sum_{i=1}^N E_i,\qquad E_i\simeq\mathbf P^2,
$$

with

$$
K_T=2E,\qquad
P=a^*H-mE\text{ nef and big},\qquad
A_0=a^*H-(m-2)E=P+K_T\text{ nef and big}.
$$

Put

$$
k=1536,\qquad D=kA_0,\qquad b=k(m-2),\qquad
A=K_T+D=ka^*H-(b-2)E.
\tag{1}
$$

The inherited construction proves that $|D|$ is free. Let $S\in|D|$ be general, so $S$ is a smooth connected minimal surface of general type.

**Theorem.** Both $|A|$ on $T$ and $|K_S|$ on $S$ are free and birational. In particular,

$$
\boxed{\deg\phi_{|K_S|}=1.}
\tag{2}
$$

The same holds for the geometric generic surface of a general pencil in $|D|$. If $\pi:W'\to T$ resolves that pencil, $F'$ is its fiber class, and $L'=K_{W'/\mathbf P^1}$, then

$$
\boxed{L'=\pi^*A+F',\qquad |L'|\text{ is already free and birational}.}
\tag{3}
$$

Thus this generated construction falls automatically in the birational-canonical case. Its complete relative canonical section field is the original function field $\mathbf C(X)$; it produces no proper lower-degree field by taking the first canonical image.

These assertions concern the actual generated multiple $kA_0$. They make no assertion of canonical birationality or freeness for the original nonfree order-$m$ system $H\otimes I_Q^m$.

## The classical birationality input

[Ein–Küchle–Lazarsfeld, *Local Positivity of Ample Line Bundles*, Corollary 3, printed p. 195](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf#page=3) proves that, for a nef-big line bundle $B$ on a smooth projective $n$-fold, the adjoint system $|K+qB|$ is birational for $q>2n^2$. Apply this directly with

$$
n=3,\qquad B=A_0,\qquad q=k=1536>18.
$$

It follows that $|A|=|K_T+kA_0|$ is birational. The theorem requires neither freeness nor ampleness of $A_0$.

For clarity, the point-separation mechanism is uniform on a complement of a countable union: the same paper's Theorem 1 gives $\epsilon(A_0;x)\ge1/3$ there, and its Lemma 4.1 uses vanishing on the blowup of any two distinct points in that complement. Separation merely for a very general independent pair would not suffice to exclude a finite map of degree greater than one. The published birationality corollary already makes the required stronger argument.

## The adjoint system is generated

Generation in this particular model follows from the exceptional divisor geometry, independently of the birationality corollary. Observe that

$$
D-E=(k-\tfrac12)A_0+\tfrac12P
\tag{4}
$$

is nef and big. Kawamata–Viehweg vanishing therefore gives

$$
H^1(T,A-E)=H^1(T,K_T+(D-E))=0.
$$

The exceptional planes are disjoint and

$$
A|_{E_i}\simeq\mathcal O_{\mathbf P^2}(b-2),
\qquad b-2>0.
$$

The restriction sequence consequently supplies a surjection

$$
H^0(T,A)\longrightarrow
\bigoplus_{i=1}^N H^0(\mathbf P^2,\mathcal O(b-2)).
\tag{5}
$$

This generates $A$ along $E$. Away from $E$, the pulled-back volume form of $X$ is a nowhere-vanishing section of $K_T$; its zero divisor on $T$ is exactly $2E$. Multiplying this form by the generating sections of $D$ generates $A$ at every point outside $E$. Together with (5), this proves that $|A|$ is free everywhere.

In fact its restriction to each $E_i$ is the complete $(b-2)$-uple Veronese system. Thus these marked exceptional planes are not collapsed by the adjoint map. This generation argument uses the half-step positivity (4) and the actual generation of $D$; it does not identify either $A_0$ or $P$ with a generated divisor.

## Restriction to the surface and the pencil

Adjunction identifies $K_S=A|_S$. The restrictions of the generating sections in $H^0(T,A)$ already generate $K_S$, so its complete system is free. Moreover, the birational map defined by $|A|$ is an isomorphism between dense open subsets of its source and image. A general $S\in|D|$ meets this source open subset, and the restricted subsystem is birational on $S$. Its complete canonical system is therefore birational as well. This proves (2).

The restriction is also surjective on sections. Indeed,

$$
0\longrightarrow K_T\longrightarrow A\longrightarrow K_S\longrightarrow0,
\qquad H^1(T,K_T)=H^2(T,\mathcal O_T)^*=0.
\tag{6}
$$

For a general pencil, the inherited graph formula is $L'=\pi^*A+F'$. Both summands are generated, so their tensor product is generated. Fixing one nonzero section of $F'$ embeds the birational subsystem $H^0(W',\pi^*A)$ into $H^0(W',L')$. Hence $|L'|$ is birational, proving (3). This specific generated model needs no further multiple or log-abundance step to obtain a free birational relative canonical system.

Over the pencil field $\mathbf C(t)$, (6) says that the generic canonical sections are the ambient adjoint sections modulo the defining surface equation times the volume form. The ambient adjoint ratios already generate $\mathbf C(T)=\mathbf C(X)$. The pencil parameter is among them, since the products of the volume form with the two pencil sections belong to $H^0(T,A)$. Consequently the relative canonical image field is exactly $\mathbf C(X)$, not a proper subfield.

## The exact surface invariant

Put $c=c_2(X)H$ and let $v'=K_S^2$. The generated surface satisfies

$$
\boxed{
\begin{aligned}
q(S)&=0,\\
\chi(\mathcal O_S)&=\frac{k^3V}{6}+\frac{kc}{12}-N\binom b3,\\
p_g(S)&=\chi(\mathcal O_S)-1,\\
v'&=k^3V-Nb(b-2)^2.
\end{aligned}}
\tag{7}
$$

To obtain $q(S)=0$, use $H^1(T,\mathcal O_T)=0$, the sequence for $\mathcal O_S$, and

$$
H^2(T,\mathcal O_T(-D))=H^1(T,K_T+D)^*=0.
$$

The last equality is nef-big vanishing for $D$. The same vanishing and (6) give $p_g(S)=h^0(T,A)-1$. Under the point blowup,

$$
a_*A=\mathcal O_X(kH)\otimes I_Q^{b-2},\qquad
R^j a_*A=0\quad(j>0).
$$

Riemann–Roch on the strict Calabi–Yau source and the length $\operatorname{length}(\mathcal O_{X,q}/\mathfrak m_q^{b-2})=\binom b3$ give the displayed Euler characteristic. Finally, $v'=A^2D$ gives the intersection formula already recorded in the inherited construction. Equivalently,

$$
\boxed{v'-6\chi(\mathcal O_S)=Nb(b-2)-\frac{kc}{2}.}
\tag{8}
$$

These are invariants of the actual smooth minimal generated surface. They cannot be substituted for the invariants of a normalization or resolution of a general member of the original order-$m$ system.

## The recovery obstruction already occurs in degree one

Since $|L'|$ is free and birational, its actual projective image has degree $(L')^3$. The inherited exact intersection and trace statements become statements about this first relative canonical image:

$$
\boxed{
\deg\phi_{|L'|}(W')=(L')^3=4v'+2N(b-2)^2,\qquad
\operatorname{trace}_X|L'|=2kH.}
\tag{9}
$$

In particular its source-trace volume is $8k^3V$, and the exact recovery identity remains

$$
k^3V=v'+\frac b2\bigl((L')^3-4v'\bigr).
\tag{10}
$$

Thus neither nonbirationality nor a residual base ideal of the generated canonical system explains the critical recovery loss in this model. The marked exceptional multiplicity contribution survives in a free birational first canonical image. The construction offers no canonical-cover degree to lower: that degree is already one. A new source divisor or another geometric restriction on the retained extraction data is still required for a universal Hodge bound.
