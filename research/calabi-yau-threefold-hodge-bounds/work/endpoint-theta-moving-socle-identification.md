# Endpoint theta moving socle identification

Date: 2026-10-25. Status: proved identification inside the actual theta section ring, pending separate mathematical review. It translates the moving-gonality annihilator into two simultaneous socle conditions. It does not bound their intersection.

## Result

Use the endpoint curve $C$ with

$$
K_C=2A,\qquad \deg A=3b+6,\qquad h^0(A)=b+2.
$$

Assume $F=\varepsilon=0$ for the chosen gonality pencil $E$, and put

$$
M=A-E,\qquad T=H^0(M),\qquad n=\dim T,
\qquad 2n+k=2b+4,
\tag{1}
$$

where $k=\deg E$. Thus $E$ and $M$ are basepoint-free, $h^0(E)=2$, and $\deg(M-E)>0$. Choose generating sections $f,g$ of $E$ and a basepoint-free pencil $\langle u,v\rangle\subset T$. Define

$$
W_0=\langle uf,ug,vf,vg\rangle\subset H^0(A),
\qquad U=T/\langle u,v\rangle.
\tag{2}
$$

Let

$$
S_A=\bigoplus_{j\ge0}H^0(jA),\qquad
N=\bigoplus_{j\ge0}H^0(E+jM),\qquad
\overline N=N/(u,v)N.
\tag{3}
$$

The established projective normality of $A$ makes $S_A$ generated in degree one. Its quotient by $W_0$ is Artinian, since $W_0$ has no common zero on $C$. There are natural identifications

$$
\overline N_1=H^0(A)/W_0=(S_A/(W_0))_1.
\tag{4}
$$

For $Q_{\mathrm{mov}}$ from the [moving-gonality annihilator](endpoint-theta-moving-gonality-annihilator.md), one has

$$
\boxed{
Q_{\mathrm{mov}}^*
\simeq
\operatorname{Soc}_U(\overline N)_1
\cap\operatorname{Soc}(S_A/(W_0))_1
\ \subset H^0(A)/W_0.
}
\tag{5}
$$

The first socle means annihilation by the degree-one space $U$ of the residual section ring. The second is the ordinary socle of the actual theta section-ring quotient. In particular, it uses multiplication by all sections of $A$, rather than only products built from $T$.

When $E$ is selected from the dominating relative family specified in the moving-gonality theorem, its two actual normal classes belong to the intersection (5). That selection is needed for this assertion about the normal classes; the algebraic identification (5) itself applies to any pencil satisfying (1).

## The zero-defect multiplication

The basepoint-free pencil sequence for $E$, tensored by $A$, identifies the kernel of

$$
H^0(E)\otimes H^0(A)\longrightarrow H^0(A+E)
$$

with $H^0(M)$. Riemann–Roch and $K_C=2A$ give $h^0(A+E)=n+k$. The cokernel dimension is therefore

$$
(n+k)-\bigl(2b+4-n\bigr)=\varepsilon=0.
$$

Consequently

$$
H^0(A+E)=fH^0(A)+gH^0(A),
\tag{6}
$$

and

$$
uH^0(A+E)+vH^0(A+E)=W_0H^0(A)
\quad\text{in }H^0(2A).
\tag{7}
$$

The four generators in (2) are independent. A dependence would give $au=cv$ for sections $a,c\in H^0(E)$. If they are proportional, so are $u,v$. Otherwise $a,c$ generate $E$, and the pencil trick gives $u=ch$, $v=ah$ for a section $h\in H^0(M-E)$. The positive degree of $M-E$ would then give a common zero of $u,v$, a contradiction. Thus $\dim W_0=4$.

## Both annihilators in one quotient

The residual pencil, tensored by $E$, gives

$$
0\longrightarrow E-M
\longrightarrow E^{\oplus2}
\longrightarrow A\longrightarrow0.
\tag{8}
$$

Its boundary map induces an injection

$$
\delta:H^0(A)/W_0\lhook\joinrel\longrightarrow H^1(E-M).
\tag{9}
$$

Every class annihilated by all of $T$ lies in this image, since it is in particular annihilated by $u,v$. For $z\in H^0(A)/W_0$, compatibility of (8) with multiplication by $t\in T$ gives

$$
t\delta(z)=0\text{ in }H^1(E)
\quad\Longleftrightarrow\quad
tz\in uH^0(A)+vH^0(A).
\tag{10}
$$

Thus the original multiplication-defect condition is precisely $Uz=0$ in $\overline N_2$.

Next multiply (8) by a section $a\in H^0(A)$. The resulting pencil sequence has left term $2E$, middle term $(A+E)^{\oplus2}$, and right term $2A$. Hence

$$
a\delta(z)=0\text{ in }H^1(2E)
\quad\Longleftrightarrow\quad
az\in uH^0(A+E)+vH^0(A+E).
\tag{11}
$$

By (7), the latter condition for every $a$ is exactly

$$
zH^0(A)\subset W_0H^0(A).
\tag{12}
$$

Since $S_A$ is generated in degree one, (12) says that the degree-one class of $z$ is in the socle of $S_A/(W_0)$. The dual definition of $Q_{\mathrm{mov}}$ requires both (10) and (11), proving (5).

No estimate on the dimension of (5), and no dependence of the two actual normal classes, follows solely from this identification. Its purpose is to retain the full multiplication of the actual theta section ring in the remaining annihilator problem.
