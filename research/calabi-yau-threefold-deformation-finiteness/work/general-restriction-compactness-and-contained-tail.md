# Restriction compactness and a contained wall tail

Date: 2026-10-27. Status: new consequences of the explicit moment hypotheses for the actual selected divergent-energy history. The negative parts of the changing normalization restrictions converge strongly to zero. A persistent restriction kernel excludes a tail supported in one prime that initially has a primitive divisorial contraction, and separates the energy of contained and disjoint steps. General attainment remains unresolved. These deductions await independent mathematical review.

## Result and standing hypothesis

Use the actual selected sequence of smooth marked Calabi–Yau models

\[
X_0\dashrightarrow X_1\dashrightarrow X_2\dashrightarrow\cdots
\]

for \(D+tH\), with \(D\) closed movable, \(H\) an integral ample class on the initial model, and \(t\downarrow0\). Every wall is \(D\)-negative. Write

\[
a_j=-D\beta_j>0,\qquad h_j^{\mathrm{wall}}=H\beta_j>0,
\qquad \tau_j=\frac{a_j}{h_j^{\mathrm{wall}}},
\]

where \(\beta_j\) is the primitive integral wall functional. The usual positive flop weights are

\[
w_j=\sum_d d\,n_{j,d},\qquad W_j=\sum_d d^3n_{j,d}.
\]

Fix a prime \(E\) in the previously selected exceptional face, and put \(e_j=E\beta_j\). The results below use the following established inputs from the selected zero-limit branch:

\[
\begin{gathered}
\sum_j w_ja_j<\infty,\qquad
\sum_jW_ja_j^3<\infty,\qquad
\sum_jW_ja_j^2h_j^{\mathrm{wall}}<\infty,\\
\sum_jW_ja_j e_j^2<\infty,\qquad
\sum_jW_ja_j(h_j^{\mathrm{wall}})^2=\infty,
\qquad |e_j|\le C_Eh_j^{\mathrm{wall}}.
\end{gathered}
\tag{RC1}
\]

The finite-energy subspace

\[
\mathcal H=
\left\{U:\sum_jW_ja_j(U\beta_j)^2<\infty\right\}
\tag{RC2}
\]

is assumed to be the codimension-one hyperplane obtained in that branch, and \(D,E\in\mathcal H\). The restriction-square limits and the exact signed tail are

\[
\begin{gathered}
L_t^2E_t\longrightarrow0,\qquad
D_j^2E_j=\sum_{\ell\ge j}W_\ell a_\ell^2 e_\ell
\longrightarrow0,\\
D_jE_j^2=-\sum_{\ell\ge j}W_\ell a_\ell e_\ell^2,\qquad
c_2(X_j)D_j=2\sum_{\ell\ge j}w_\ell a_\ell\longrightarrow0.
\end{gathered}
\tag{RC3}
\]

Here \(L_t=(D+tH)_{X(t)}\) is nef, and ample away from a wall. These hypotheses are stated explicitly: the arguments in this note do not supply a new general prime-divisor Chern lower bound. The separate [Euler-characteristic correction](general-type-iii-euler-correction.md) records the newly identified limitation in an earlier proof of such a bound.

The new conclusions are as follows.

* On the fixed function field \(K(E)\), let \(u_j=\nu_j^*(D_j|_{E_j})=P_j+N_j\) be the surface Zariski decomposition on any smooth resolution of the changing normalization. Then \(N_j\to0\) strongly in the Picard–Manin Hilbert space, and \(u_j,P_j\) converge strongly to the same nef class \(\alpha_0\), with \(\alpha_0^2=0\). The selected nef restrictions \(L_t|_{E_t}\) have the same limit.
* Suppose \(E\) has an actual primitive type-III contraction on a tail's starting model, and every subsequent old flopping locus has a component contained in \(E\). Such an infinite tail is impossible under (RC1)–(RC2). The proof does not require normality of \(E\), smoothness of its image curve, or preservation of the contraction.
* If every subsequent step is instead either contained in \(E\) in this sense or disjoint from \(E\), the contained subsequence has finite second height energy. Thus the divergent energy must come from the disjoint subsequence.
* If the starting contraction is normal type III, cofinally recurring normal horizontal escapes require infinitely many steps whose old locus meets \(E\) but has no component contained in it.

The strong limit need not be Cartier, and its trace on a fixed surface can have positive square even though its Picard–Manin square is zero. No conclusion about finitely many normalization valuations follows.

## One decreasing restriction on the fixed function field

Choose an effective rational divisor representing \(H\), obtained from a sufficiently divisible multiple, that does not contain \(E\). Its strict transform avoids every \(E_j\) as a component, so its pullback to each normalization resolution is effective. Denote the resulting numerical Cartier b-class by \(v_j\), reserving \(h_j^{\mathrm{wall}}\) for the scalar wall height. Each \(u_j\) is pseudoeffective as well: approximate the closed movable class by movable rational classes and restrict representatives having no \(E_j\)-component.

On a common smooth surface resolving the two boundary normalizations at a rank-one flop, ambient negativity and the wall identity give

\[
u_j-u_{j+1}=a_jR_j,\qquad
v_{j+1}-v_j=h_j^{\mathrm{wall}}R_j,\qquad R_j\ge0.
\tag{RC4}
\]

Indeed, the common ambient pullback difference of \(D\) is an effective exceptional divisor. Its restriction to the strict transform of \(E\) is effective, since that transform is not an exceptional component. The pullbacks of \(D+\tau_jH\) agree, giving the second identity. This applies to arbitrary smooth rank-one flops, including reducible loci.

The normalizations need not be identified as surfaces. Only their function field is fixed. Pullback to common resolutions defines the numerical Cartier b-classes in (RC4).

For \(t\) in the chamber carried by \(X_j\), put

\[
\alpha_t=u_j+t v_j.
\tag{RC5}
\]

This is nef, and (RC4) makes it continuous across a wall. On every fixed smooth projective model \(S\) of \(K(E)\), its trace \(\alpha_{t,S}\) is nef. A pushforward of a nef class under a birational surface morphism is nef; the assertion follows by taking a common resolution.

Let \(A_S\) be ample on \(S\). The function

\[
f_S(t)=A_S\alpha_{t,S}
\]

is increasing and concave. Its chamberwise derivative is \(A_Sv_{j,S}\ge0\), and these derivatives increase as \(t\) decreases, by (RC4). It has a finite nonnegative limit as \(t\downarrow0\). Concavity gives, within each chamber and by one-sided limits at walls,

\[
0\le tA_Sv_{j,S}
\le2\bigl(f_S(t)-f_S(t/2)\bigr)\longrightarrow0.
\tag{RC6}
\]

The ample degree controls a compact slice of the pseudoeffective cone on \(S\). Hence

\[
t v_{j,S}\longrightarrow0,\qquad
u_{j,S}\longrightarrow\alpha_{0,S},
\tag{RC7}
\]

where \(\alpha_{0,S}\) is nef. The traces are compatible under pushforward, so they define a nef numerical Weil b-class \(\alpha_0\). This construction does not assert that it is determined on one finite model.

## The negative part vanishes strongly

First prove vanishing on each fixed trace. On the carrier \(S_j\) of \(u_j=P_j+N_j\), monotonicity in (RC4) and (RC7) imply

\[
u_j-\alpha_{0,S_j}\ \text{is pseudoeffective}.
\tag{RC8}
\]

For a pseudoeffective surface class \(b\) and a nef class \(a\), subadditivity of the divisorial negative part gives \(N_\sigma(b+a)\le N_\sigma(b)\). Consequently

\[
P(b+a)-a=P(b)+N_\sigma(b)-N_\sigma(b+a)
\]

is pseudoeffective. This is the surface instance of [Boucksom, Proposition 3.9](https://www.numdam.org/article/ASENS_2004_4_37_1_45_0.pdf#page=13). Apply it to (RC8):

\[
P_j-\alpha_{0,S_j}\ \text{is pseudoeffective}.
\tag{RC9}
\]

If \(\pi:T\to S_j\) is a higher smooth model, compatibility of the traces and negativity imply

\[
\pi^*\alpha_{0,S_j}-\alpha_{0,T}\ge0.
\tag{RC10}
\]

The difference is exceptional, and its negative is \(\pi\)-nef. Pulling (RC9) to \(T\) and then pushing to any fixed \(S\) gives

\[
P_{j,S}-\alpha_{0,S}\ \text{pseudoeffective},\qquad
0\le A_SN_{j,S}
\le A_S(u_{j,S}-\alpha_{0,S})\longrightarrow0.
\tag{RC11}
\]

Thus every fixed trace of the negative part tends to zero.

The two relevant self-intersections also tend to zero. Since

\[
\alpha_t-P_j=N_j+t v_j
\]

is pseudoeffective and both \(\alpha_t\) and \(P_j\) are nef,

\[
0\le P_j^2\le\alpha_t^2=L_t^2E_j\longrightarrow0.
\tag{RC12}
\]

Moreover \(u_j^2=D_j^2E_j\to0\) by (RC3). Absolute convergence of the signed sum there follows from \(|e_\ell|\le C_Eh_\ell^{\mathrm{wall}}\) and (RC1). Surface Zariski orthogonality now gives

\[
-N_j^2=P_j^2-u_j^2\longrightarrow0.
\tag{RC13}
\]

Fix an ample Cartier b-class \(A\), determined on one smooth model, and use the Hilbert norm

\[
\|z\|_A^2=\frac{2(Az)^2}{A^2}-z^2.
\tag{RC14}
\]

This is the usual Picard–Manin completion of the numerical Cartier classes; [Dang–Favre, §1.2](https://arxiv.org/pdf/2007.04549#page=5) gives the numerical b-class framework. Equations (RC11) and (RC13) prove

\[
\|N_j\|_A\longrightarrow0.
\tag{RC15}
\]

For \(k>j\), the common-resolution difference \(u_j-u_k\) is effective. Maximality of the nef part in surface Zariski decomposition gives \(P_j-P_k\ge0\) there. Put \(\Delta=P_j-P_k\). Nefness yields

\[
-\Delta^2\le P_j^2-P_k^2,
\]

and therefore

\[
\|\Delta\|_A^2
\le\frac{2(A\Delta)^2}{A^2}+P_j^2-P_k^2
\longrightarrow0\qquad(j,k\to\infty).
\tag{RC16}
\]

Here \(AP_j\) is decreasing and nonnegative, and \(P_j^2\to0\). Thus \(P_j\) is strongly Cauchy. Its trace limit is \(\alpha_0\), so

\[
P_j\longrightarrow\alpha_0,\qquad
u_j\longrightarrow\alpha_0,\qquad
\alpha_0^2=0
\tag{RC17}
\]

strongly.

For \(0<s<t\), the difference \(\alpha_t-\alpha_s\) is pseudoeffective: it is the integral of the effective chamberwise classes \(v_j\) across finitely many walls. Both endpoints are nef. The same estimate as (RC16), using \(\alpha_t^2\to0\), proves strong convergence of \(\alpha_t\). Its trace limit is again \(\alpha_0\). Subtracting (RC17) from (RC5) gives the additional conclusion

\[
t v_j\longrightarrow0
\tag{RC18}
\]

strongly.

### Consequence for an ordinary contained wall

For an ordinary flop with both centers in the corresponding prime, let \(m_j,m_j^+\) be the old and new generic multiplicities. The [normalization-ideal identity](general-ruling-height-and-normalization-ideal.md#the-residual-ideal-at-an-ordinary-contained-flop) gives

\[
R_j^2=-(m_j+m_j^+),\qquad
\sum_s\ell(\mathcal O/J_{j,s})\le m_j+m_j^+-1.
\tag{RC19}
\]

The strong convergence of \(u_j\) forces \(\|u_j-u_{j+1}\|_A\to0\). Consequently

\[
a_j^2(m_j+m_j^+)\longrightarrow0,\qquad
a_j^2\sum_s\ell(\mathcal O/J_{j,s})\longrightarrow0.
\tag{RC20}
\]

This is a global restriction on the actual compact history, including negative-part movement. It is per-wall vanishing, not a proof that either series is summable. The previously constructed local zero-charge examples therefore do not contradict it.

## A persistent restriction kernel

At a model \(X_*\), let \(S_*\to E_*\) resolve the normalization, and define the rational kernel

\[
\mathcal R=
\ker\!\left[N^1(X_*)_{\mathbb Q}\longrightarrow N^1(S_*)_{\mathbb Q}\right].
\tag{RC21}
\]

Use the same symbol for the real span of this rational kernel.

If a rank-one flop has an old component \(C\subset E_*\), every \(U\in\mathcal R\) satisfies \(UC=0\), hence \(U\beta=0\). The common ambient pullbacks of \(U\) agree. Their restrictions to a common boundary resolution show that \(U\) remains numerically trivial on the new normalization. This argument uses just one contained component; rank one makes all contracted components \(U\)-trivial.

A step whose entire old locus is disjoint from \(E_*\) also preserves \(\mathcal R\), since it is an isomorphism near \(E_*\). Thus:

\[
\begin{gathered}
\text{every later step has an old component in \(E\), or is disjoint from \(E\)}
\\
\Longrightarrow\quad
\mathcal R\subseteq
\ker[N^1(X_j)_{\mathbb Q}\to N^1(S_j)_{\mathbb Q}]
\quad\text{for all later \(j\)}.
\end{gathered}
\tag{RC22}
\]

No assertion is made that the contractions of \(E_j\) have comparable targets.

If \(E_*\) is exceptional for a primitive type-III contraction \(f_*:X_*\to T_*\), the image of restriction has dimension exactly two. Classes modulo \(f_*^*N^1(T_*)\) have dimension one, while pullbacks restrict through the image curve. A pullback of an ample divisor from \(T_*\) and \(E_*\) itself are independent on \(S_*\), because the former has degree zero on a contracted fiber and the latter has negative degree. In particular,

\[
\operatorname{codim}\mathcal R=2,\qquad E\notin\mathcal R.
\tag{RC23}
\]

This proof is valid for a nonnormal exceptional divisor and a singular image curve.

### Excluding an entirely contained tail

Assume that (RC23) holds at the starting model of a tail, and that every subsequent old flopping locus has a component contained in \(E\). Then every \(U\in\mathcal R\) annihilates every later wall. Hence \(\mathcal R\subset\mathcal H\), where \(\mathcal H\) is the finite-energy hyperplane in (RC2).

Because \(D,E\in\mathcal H\), \(E\notin\mathcal R\), and \(\mathcal H/\mathcal R\) is one-dimensional, there is a fixed real number \(c\) with

\[
D-cE\in\mathcal R.
\]

Thus on every subsequent wall

\[
D\beta_j=cE\beta_j.
\tag{RC24}
\]

If \(c=0\), the walls are not \(D\)-negative. Otherwise integrality of \(E\beta_j\) gives \(a_j\ge|c|\) at every strict wall. Since \(w_j\ge1\), this contradicts the finite first budget in (RC1) for an infinite tail.

For an initial primitive type-II contraction, the restriction image has dimension one. Then \(\mathcal R=\mathcal H\), which already contradicts \(E\in\mathcal H\) and \(E\notin\mathcal R\). The same exclusion therefore holds.

The statement concerns the selected divergent-energy branch with (RC2). It is not a proof of termination for every arbitrary real directed sequence.

### Allowing disjoint steps

Keep the primitive type-III starting model, but now assume only (RC22). Let \(P=f_*^*A_{T_*}\), with \(A_{T_*}\) ample integral. Modulo \(\mathcal R\), write

\[
D=cE+bP,\qquad H=c_HE+b_HP.
\tag{RC25}
\]

On each contained wall these identities can be evaluated on \(\beta_j\), because \(\mathcal R\beta_j=0\). If \(b=0\), integrality and the first Chern budget show that only finitely many contained strict walls occur. If \(b\ne0\), eliminating \(P\beta_j\) gives

\[
h_j^{\mathrm{wall}}
=\left(c_H-\frac{b_Hc}{b}\right)e_j-\frac{b_H}{b}a_j.
\tag{RC26}
\]

Therefore, for constants depending only on (RC25),

\[
\sum_{\text{contained }j}W_ja_j(h_j^{\mathrm{wall}})^2
\le C_1\sum_jW_ja_je_j^2+
C_2\sum_jW_ja_j^3<\infty.
\tag{RC27}
\]

Under (RC22), the divergent second energy in (RC1) must consequently be carried by the steps disjoint from \(E\).

### Normal horizontal returns require incoming contact

Suppose the starting stage is a normal primitive type-III horizontal escape, with general ruling fiber \(F_*\). The [normal-case proof](general-type-iii-singularity-correction.md#the-normal-case-survives) gives a Du Val conic bundle. On its crepant surface resolution,

\[
E_*|_{S_*}=K_{S_*},\qquad
P|_{S_*}=c_0F_*,\qquad
D|_{S_*}=-\frac{p_*}{2}K_{S_*}+b_0F_*,
\tag{RC28}
\]

where \(c_0>0\) and \(p_*=DF_*>0\).

Under (RC22), the class

\[
U=D+\frac{p_*}{2}E-\frac{b_0}{c_0}P
\]

remains numerically trivial on every later normalization. At any subsequent normal primitive type-III return with ruling \(F_j\), one has \(EF_j=-2\), so

\[
p_j=DF_j=p_*+\frac{b_0}{c_0}n_j,\qquad
n_j=PF_j\in\mathbb Z_{\ge0}.
\tag{RC29}
\]

The nonnegativity holds because \(P\) is a fixed marked movable class and the fibers cover \(E_j\). If \(b_0\ge0\), then \(p_j\ge p_*\). If \(b_0<0\), positivity of \(p_j\) bounds the nonnegative integer \(n_j\), so its possible positive values again have a fixed positive lower bound.

But the [horizontal conic estimate](general-horizontal-conic-escape.md#result) gives at every such escape

\[
0<p_j\le6(-D_jE_j^2)+2c_2(X_j)D_j\longrightarrow0.
\tag{RC30}
\]

Equations (RC29) and (RC30) are incompatible with cofinal recurrence. Hence cofinally recurring normal horizontal escapes require infinitely many steps whose old locus meets \(E\) but has no old component contained in \(E\). Such a step also has positive \(\Psi_E\)-charge, by the zero-charge containment criterion. Its positive charge can still tend to zero.

## A selected upper bound for the ruling height

At an actual normal horizontal wall of parameter \(\tau\), let \(C\subset E\) be the old horizontal component, and use the conic notation

\[
m=F\cdot C>0,\qquad e=E\cdot C,\qquad d=E^3,\qquad k=2e+md>0.
\]

The intersection \(F\cdot C\) is taken on the conic surface resolution. For \(L=D+\tau H\), the equality \(LC=0\) and the two-dimensional restriction formula imply

\[
-LE^2=\frac{k}{2m}LF.
\tag{RC31}
\]

The normal Du Val surface has no codimension-two residue curve. Therefore, writing \(\mathcal C(\tau)=c_2(X_\tau)L\), the [exact logarithmic ledger](general-positive-slope-wall-selection.md) gives

\[
\mathcal C(\tau)-\frac{k}{3m}LF
=\Theta_E(L)\ge\tau\Theta_{E_0}(H).
\tag{RC32}
\]

In particular,

\[
\tau HF\le LF
\le\frac{3m}{k}\bigl[\mathcal C(\tau)-\tau\Theta_{E_0}(H)\bigr].
\tag{RC33}
\]

The conic cases already proved in the horizontal note give \(m/k\le3\), and \(m/k\le1\) when \(e\ge0\). Hence

\[
HF\le9\frac{\mathcal C(\tau)}{\tau}
+9|\Theta_{E_0}(H)|,
\tag{RC34}
\]

with both occurrences of \(9\) replaced by \(3\) for \(e\ge0\).

The initial logarithmic term is retained; no assertion \(\Theta_E(L)\ge0\) is used. In the surviving branch \(\mathcal C(\tau)/\tau\) can diverge, so (RC34) is not a uniform lattice-height bound. Combining it with a conditional number-field lower bound does not by itself improve the earlier volume or Hölder attainment threshold.

## The zero-incidence sector

Assume now that \(E\beta_j=0\) at every step of a tail. The common pullbacks of \(E_j\) agree, so the pairs \((X_j,\epsilon E_j)\) are crepant for every fixed coefficient \(\epsilon\). Choose

\[
0<\epsilon<\operatorname{lct}(X_*,E_*).
\tag{RC35}
\]

The starting smooth compact pair has a positive threshold, and all subsequent pairs remain log canonical with this same coefficient. This is a global statement about one fixed prime along one actual history. It does not assert a uniform threshold for arbitrary nonnormal type-III divisors.

For an ordinary contained center, its blowup has ambient log discrepancy two. Thus

\[
m_j,m_j^+\le\frac2\epsilon,\qquad
\sum_s\ell(\mathcal O/J_{j,s})\le\frac4\epsilon-1.
\tag{RC36}
\]

In particular, the local examples with unbounded residual ideals vary the initial prime and its threshold; they do not contradict (RC36).

The same sector has a useful numerical obstruction. On a normalization resolution put

\[
k_j=\nu_j^*(E_j|_{E_j}).
\]

The exact tails give

\[
u_j^2=u_jk_j=0,\qquad k_j^2=E_j^3=E_*^3.
\tag{RC37}
\]

Exceptional-square rigidity gives \(k_j\ne0\): otherwise \(E_j^2\) would pair to zero with every ambient divisor.

If \(E_*^3>0\), surface Hodge index forces \(u_j=0\). If \(E_*^3=0\), it forces \(u_j\) to be proportional to \(k_j\). Either conclusion excludes a contained curve with \(D_jC<0\) and \(E_jC=0\). Thus any surviving contained zero-incidence tail must have

\[
E_*^3<0.
\tag{RC38}
\]

Let \(\mathcal V_j\subset N^1(S_j)_{\mathbb R}\) be the ambient restriction image. It contains the restriction of an ample ambient class, which has positive square, so its intersection form is nondegenerate Lorentzian. Its dimension equals the rank of

\[
q_{E_j}(B,C)=E_jBC.
\]

If this dimension is at most two, a null \(u_j\) orthogonal to \(k_j\) is again zero or proportional to \(k_j\), contradicting a contained strictly negative \(D_j\)-curve. Therefore a surviving tail also requires

\[
\operatorname{rank}q_{E_j}\ge3.
\tag{RC39}
\]

The form \(q_{E_j}\) is unchanged by an \(E\)-trivial flop. A primitive type-II or type-III contraction of \(E_j\) at any stage of this zero-incidence interval has restriction rank at most one or two, respectively. Its occurrence therefore excludes the proposed contained tail, even if the contraction is later lost. This uses no normality assertion.

Finally, in the ordinary zero-incidence sector there is finite total Hilbert variation. By (RC4), (RC19), and (RC36),

\[
\begin{aligned}
\|u_j-u_{j+1}\|_A
&\le\sqrt{\frac2{A^2}}\,A(u_j-u_{j+1})
+a_j\sqrt{m_j+m_j^+}\\
&\le\sqrt{\frac2{A^2}}\,A(u_j-u_{j+1})
+\frac{2a_j}{\sqrt\epsilon}.
\end{aligned}
\]

The first terms telescope and \(\sum_j a_j<\infty\) by (RC1). Hence

\[
\sum_j\|u_j-u_{j+1}\|_A<\infty.
\tag{RC40}
\]

Infinitely many shrinking steps are compatible with this estimate. Outside the restriction-kernel and low-rank cases above, a discrete termination invariant is still missing.
