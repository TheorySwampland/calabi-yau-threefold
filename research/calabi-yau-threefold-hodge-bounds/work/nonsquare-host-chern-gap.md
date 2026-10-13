# Nonsquare host Chern gap

## Status

Exploration result, 2026-10-14; pending human or separately commissioned review. This note identifies exactly what the normal-bundle Chern identities and two global-generation inequalities control for ordinary nonsquare degeneracy loci. It does not construct an unbounded family or prove that stronger positivity cannot close the remaining route. The final estimates bound the host degree, and hence the threefolds, for fixed residual ranks whose difference is one or two. They do not bound the residual ranks themselves.

## Character identity

Let a map of arbitrary vector bundles $E\to F$ on $\mathbf P^N$ have an entire smooth connected expected-rank locus $X=D_k(E\to F)$ that is a strict Calabi–Yau threefold. After transposition if necessary, write

$$
a=\operatorname{rk}E-k,\qquad b=\operatorname{rk}F-k>a,\qquad t=b-a,\qquad \mu=a+b,
$$

$$
c=ab=N-3,\qquad n=N+1=ab+4,\qquad H=\mathcal O_X(1).
$$

As in [the nonsquare obstruction note](nonsquare-determinantal-chern-obstruction.md), the map has constant rank $k$ along $X$. Put $U=K^*$ and $V=\operatorname{coker}(E|_X\to F|_X)$. Then

$$
N_{X/\mathbf P^N}=U\otimes V,\qquad [V]-[U^*]=[F-E]|_X.
$$

Write $c_1(F-E)=DH$. Formally tensor both ambient bundles by $\mathcal O(-D/t)$ and tensor $U,V$ by the opposite induced twists. This does not change the rank loci or their normal bundle. It is only a rational Chern-character calculation: an actual fractional line bundle is not assumed. For the resulting virtual ambient difference $\mathcal A$, set

$$
\operatorname{rk}\mathcal A=t,\qquad \operatorname{ch}_1\mathcal A=0,\qquad
\operatorname{ch}_2\mathcal A=BH^2,\qquad
\operatorname{ch}_3\mathcal A=CH^3.
$$

Adjunction now gives, with $p=n/t$,

$$
c_1(U)=pH,\qquad c_1(V)=-pH.
$$

Let $x=\operatorname{ch}_2U$ and $w=\operatorname{ch}_3U$. The difference identity gives $\operatorname{ch}_2V=x+BH^2$ and $\operatorname{ch}_3V=CH^3-w$. Multiplying Chern characters therefore yields

$$
\operatorname{ch}_2(N)=\mu x+(aB-p^2)H^2
=\frac n2H^2+c_2(X),
\tag{1}
$$

$$
\operatorname{ch}_3(N)=tw+(aC+pB)H^3
=\frac n6H^3-\frac12c_3(X).
\tag{2}
$$

In particular, put $d=H^3>0$, $q=c_2(X)H$, $e=\chi_{\mathrm{top}}(X)$, and $\eta=\int_Xw$. Equation (2) becomes

$$
\boxed{e=\left(\frac n3-2aC-2pB\right)d-2t\eta.}
\tag{3}
$$

## Maximal-minor host

Consider the maximal-minor locus $Y=D_{\operatorname{rk}E-1}(E\to F)$. If it has its expected codimension $t+1$, the Thom–Porteous formula gives $[Y]=c_{t+1}(F-E)$; see [Fulton, Intersection Theory, Chapter 14](https://doi.org/10.1007/978-1-4612-1700-8_15). This class is unchanged by the common formal twist. Indeed, in the twist formula for $c_{t+1}$ of a virtual rank-$t$ bundle, every coefficient except that of $c_{t+1}$ itself vanishes.

For the two small differences this gives

$$
\boxed{t=1:\quad \delta_2:=\deg Y=-B,}
\qquad
\boxed{t=2:\quad \delta_3:=\deg Y=2C.}
\tag{4}
$$

In the present whole-locus setting, these hosts do have the expected codimension for $t=1,2$. The Schur complement near $X$ identifies their germs with the maximal-minor locus of a matrix of $ab$ independent normal coordinates, hence an irreducible codimension-$(t+1)$ determinantal germ. Every irreducible component of the global maximal-minor locus has codimension at most $t+1\le3$, so projective dimension intersection forces it to meet $X$. The local calculation excludes excess components. Connectedness of $X$ and local irreducibility also identify a unique global component. The expected-height determinantal ideal is Cohen–Macaulay and generically reduced, so the host is integral.

## Obstruction to eliminating the host degree

The globally generated bundle $N_{X/\mathbf P^N}(-1)$ gives the two upper bounds

$$
e\le20d-6q,\qquad e\le4d+2q.
\tag{5}
$$

The first comes from $c_3(N(-1))\ge0$, and the second from the degree-three Schur class $c_1^3-2c_1c_2+c_3\ge0$. Substitution of (3) gives only

$$
\eta\ge\frac{(n/3-2aC-2pB-20)d+6q}{2t},
$$

$$
\eta\ge\frac{(n/3-2aC-2pB-4)d-2q}{2t}.
\tag{6}
$$

For $a\ge3$, the third Chern class of $U$ is not determined by its first two Chern classes. Thus (1) does not determine $\eta$, and (6) does not eliminate it to give an upper bound for either host degree in (4). This is an underdetermination of these particular identities and inequalities. It does not assert realizability of arbitrary numerical Chern data.

There is a useful explicit boundary case. If $(a,b)=(2,4)$, then $t=2$, $\mu=6$, $n=12$, and $p=6$. Since $U$ has rank two,

$$
w=\frac p2Hx-\frac{p^3}{12}H^3=3Hx-18H^3.
$$

Eliminating $x,w$ from (1) and (2) gives

$$
\boxed{e=-2q-(8B+2\delta_3+8)d.}
\tag{7}
$$

Consequently the two inequalities in (5) give

$$
\delta_3+4B\ge\frac{2q}{d}-14,
\qquad
\delta_3+4B\ge-6-\frac{2q}{d}.
\tag{8}
$$

These are lower bounds for a combination containing another ambient Chern coefficient, not upper bounds for $\delta_3$. For $(a,b)=(2,3)$ the rank-two identity likewise leaves the ambient third-character coefficient $C$ in (3). Residual rank one is subject to the stronger integral obstruction already recorded in the linked note.

## Additional factor positivity

It would be too strong to infer that actual globally generated normal bundles permit arbitrary host degree in a fixed residual format. Their tensor structure supplies additional constraints beyond (5).

Define the determinant-normalized formal bundles

$$
U_0=U\otimes(\det U)^{-1/a},\qquad
V_0=V\otimes(\det V)^{-1/b}.
$$

Then $c_1(U_0)=c_1(V_0)=0$ and

$$
N(-1)=U_0\otimes V_0\otimes\mathcal O_X\left(\frac4{ab}H\right).
$$

Both $U_0(4H/(ab))$ and $V_0(4H/(ab))$ are nef as rationally twisted bundles. To see this, pull back to any smooth projective curve. The two normalized bundles have minimum Harder–Narasimhan slope at most zero. Tensor-product minimum slopes add in characteristic zero, while nefness of $N(-1)$ makes their sum plus $4\deg H/(ab)$ nonnegative. Each individual minimum slope is therefore at least $-4\deg H/(ab)$, which is precisely the claimed nefness after twisting.

Put

$$
\xi=\frac{\int_X\operatorname{ch}_2(U_0)H}{d},\qquad
\upsilon=\frac{\int_X\operatorname{ch}_2(V_0)H}{d}.
$$

The nef bundles just obtained have first Chern classes $4H/b$ and $4H/a$. We use nef Schur positivity as proved in [Demailly–Peternell–Schneider, Theorem 2.5 and Corollary 2.6](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/dps1.pdf#page=21). For rational twists, one can clear the line-bundle roots on a finite cover and divide the resulting intersection numbers by its degree; the finite-cover root construction is recalled in [Fulton–Lazarsfeld, Appendix B](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf). The inequalities $0\le c_2\le c_1^2$ after intersection with $H$ give

$$
|\xi|\le\frac{8(1+1/a)}{b^2},\qquad
|\upsilon|\le\frac{8(1+1/b)}{a^2}.
\tag{9}
$$

For $t=1$, rewriting $B=\operatorname{ch}_2V-\operatorname{ch}_2U$ in this normalization gives the exact identity

$$
\boxed{\delta_2=\frac{ab}{2}+4+\frac8{ab}+\xi-\upsilon.}
\tag{10}
$$

Hence

$$
\left|\delta_2-\left(\frac{ab}{2}+4+\frac8{ab}\right)\right|
\le\frac{8(1+1/a)}{b^2}+\frac{8(1+1/b)}{a^2}.
\tag{11}
$$

For $b=a+1$, the right side of (11) simplifies to $16/a^2$. Since $ab/2+4$ is an integer, for $a\ge5$ the interval in (11) contains just that integer: its upper displacement is $8/(a(a+1))+16/a^2<1$, and its lower displacement is greater than $-1$. Thus there is an exact necessary degree constraint

$$
\boxed{b=a+1,\quad a\ge5\quad\Longrightarrow\quad\delta_2=\frac{a(a+1)}2+4.}
\tag{12}
$$

For completeness, a fixed-format bound is also available when $t=2$. Put

$$
\zeta=\frac{\int_X\operatorname{ch}_3(U_0)}d,\qquad
\theta=\frac{\int_X\operatorname{ch}_3(V_0)}d.
$$

Expanding the third characters of the two factors, with $p=(ab+4)/2$, gives

$$
\delta_3=\frac{(a+b)(ab+4)^3}{12a^2b^2}
+2\zeta+2\theta+2p\left(\frac\xi a-\frac\upsilon b\right).
\tag{13}
$$

Nef Schur positivity gives $|\int_X\operatorname{ch}_3(R)|\le\int_Xc_1(R)^3/6$ for each of the nef factors $R$ above. Explicitly, write $A=\int c_1^3$, $B=\int c_1c_2$, and $C=\int c_3$ for such a factor. Schur positivity gives $0\le B\le A$ and $\max(0,2B-A)\le C\le B$. Hence $-A/2\le A-3B+3C\le A$, which proves the asserted bound for $\operatorname{ch}_3=(c_1^3-3c_1c_2+3c_3)/6$. Expanding its inverse twist and using the second-character bound yields

$$
|\zeta|\le\frac{32}{3b^3}\left(1+\frac3a+\frac4{a^2}\right),\qquad
|\theta|\le\frac{32}{3a^3}\left(1+\frac3b+\frac4{b^2}\right).
\tag{14}
$$

Equations (9), (13), and (14) bound the codimension-three host degree for every fixed pair $(a,b)$. When $b=a+2$ and $a$ grows, the leading term in (13) is asymptotic to $a^3/6$, whereas its correction tends to zero.

For each fixed $(a,b)$ with $t=1$ or $2$, the ambient projective space is fixed and these integral hosts have bounded degree, hence form a bounded family. They recover $X$ intrinsically. At a host point where the residual source rank is $j$, the maximal-minor ideal has exactly $\binom{j+t}{t}$ minimal generators: its residual determinantal resolution is minimal. This number increases strictly with $j$. Consequently, with $M=\binom{a+t}{t}$,

$$
X=\left(V\!\left(\operatorname{Fitt}_{M-1}(\mathcal I_Y)\right)\right)_{\mathrm{red}}.
$$

The bounded-host/Fitting argument therefore bounds the threefolds and their Hodge numbers for each fixed residual format of these two differences. Equivalently, uniform global generation of the bounded hosts' ideals supplies bounded-degree equations, whose order-$(a-1)$ polars detect every normal entry of the residual matrix along $X$.

These estimates leave a growing residual-rank parameter: neither (12) nor (13) supplies an upper bound for $a$. For $t\ge3$, the maximal-minor host has expected codimension at least four; its degree involves Chern data beyond degree three, and the threefold character equations do not determine those ambient classes. Moreover, the preceding ambient intersection argument no longer forces every host component to meet $X$. The estimates must not be treated as actual unbounded Calabi–Yau constructions. A further geometric input is needed to close this ordinary nonsquare route, and the present branch stops at these explicit limitations.
