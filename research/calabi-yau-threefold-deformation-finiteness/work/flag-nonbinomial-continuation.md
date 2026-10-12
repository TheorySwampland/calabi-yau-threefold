# A coefficient continuation with three-term equations

## Result

The normalized two-complete-intersection fiber in [flag-escape-merger.md](flag-escape-merger.md) admits a flat three-parameter continuation with explicit three-term quadratic equations. The continuation remains reducible because several quadratic monomials persist. No claim is made that all three-term presentations are inequivalent to binomial presentations after coordinate changes, or that this family gives a smoothing.

This is a bounded coefficient construction. Its flatness follows from the same original Stanley–Reisner initial ideal, with the additional central reductions displayed below; no new enumeration or computer-algebra calculation is needed.

## Equation

Retain the notation
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
with preparation vertices \(p,q\) and recurrence vertex \(T\). Introduce degree-zero parameters \(\delta,\sigma,\rho\). Replace the following old nonedge equations:
\[
\begin{aligned}
ab&=up-\delta\sigma vp,&pd&=va,\\
cd&=-\rho uq-\sigma vq,&bq&=\delta vc,\\
bd&=-\delta\sigma v^2,&Tx&=up,&Ty&=va.
\end{aligned}
\tag{1}
\]
Leave every other nonedge equation unchanged. In particular,
\[
ac=pc=aq=pq=uv=uy=vx=0.
\tag{2}
\]
At \(\delta=\sigma=\rho=0\), these are exactly the normalized four-parameter merger equations \(ab=up\), \(pd=va\), \(Tx=up\), \(Ty=va\), with all other old nonedges zero. Thus (1) is a continuation through that actual fiber.

When \(\delta\sigma\ne0\), the first equation has three terms. When \(\rho\sigma\ne0\), the third displayed relation does as well.

## Flatness

Give the six link coordinates \(a,p,b,c,q,d\) weight two, give \(u,v,x,y\) weight one, and give \(T\) weight four. Positive weights on the remaining variables can be chosen arbitrarily. The leading monomials in (1) are the original nonedges \(ab,pd,cd,bq,bd,Tx,Ty\).

The nine central link relations have leading monomials
\[
ac,pc,ab,aq,pq,pd,cd,bq,bd.
\]
Their nontrivial changed reductions reduce to the following identities; all other shared-factor reductions contain one of \(ac,pc,aq,pq\):
\[
\begin{aligned}
d(ab)-a(bd)
&\rightsquigarrow up d-\delta\sigma vp d+\delta\sigma av^2
\rightsquigarrow uva,\\
b(pd)-p(bd)
&\rightsquigarrow vab+\delta\sigma pv^2
\rightsquigarrow uvp,\\
d(bq)-q(bd)
&\rightsquigarrow\delta vcd+\delta\sigma qv^2
\rightsquigarrow-\delta\rho uvq,\\
b(cd)-c(bd)
&\rightsquigarrow-\rho ubq-\sigma vbq+\delta\sigma cv^2
\rightsquigarrow-\delta\rho uvc.
\end{aligned}
\tag{3}
\]
These vanish by the unchanged \(uv\). The two rolling relations \(Tx=up\), \(Ty=va\) have leading monomials coprime to all central leading monomials. Their mutual shared-factor reduction is \(-upy+vax\), killed by \(uy,vx\).

For a central relation and an unchanged outside nonedge, each correction term is killed by an unchanged outside relation. The required terms are \(up,vp,uq,vq,va,vc,v^2\); their outside-neighbor intersections are contained in those of the corresponding leading pair, as follows directly from the prepared six-cycle link. The recurrence vertex \(T\) is adjacent to every central coordinate, so no shared-factor pair of this kind has outside coefficient \(T\). For every other outside coefficient, the central correction has no \(T\), so its reduction cannot use \(Tx\) or \(Ty\).

The rolling relations require a separate check. For \(K=Tx-up\), a pair with an unchanged \(xw\) leaves \(-upw\). The only changed central relation that can enter is \(pd\), when \(w=d\); it gives \(upd=uva=0\). For \(w=q\) or \(w=v\), the unchanged relations \(pq\) or \(uv\) kill the remainder. The pairs \(xa,xb,xc\) are faces, so they create no S-pair. All remaining \(xw\) pairs use unchanged outside annihilators of \(up\).

For \(L=Ty-va\), a pair with an unchanged \(yw\) leaves \(-vaw\). At \(w=c,q,u\), this is killed by \(ac,aq,uv\), respectively. The pairs \(yb,yd,yp\) are faces, so the altered \(ab,pd,bq,cd,bd\) relations cannot enter here. Every remaining \(yw\) pair uses an unchanged outside annihilator of \(va\). Finally, pairing \(K\) or \(L\) with an unchanged \(Tw\) gives \(upw\) or \(vaw\); the link formulas in the preceding merger note kill these through unchanged \(uw,pw\) or \(vw,aw\). The sole opposite rolling pair is \(K,L\), already reduced above through \(uy,vx\). This checks the changed rolling interactions explicitly.

Thus the equations form a monic Gröbner basis over \(\mathbf k[\delta,\sigma,\rho]\), with initial ideal \(I_{\Delta_{30}}\). The original standard monomials form a free parameter-module basis, proving exact flatness. Every fiber has degree 198, is reduced and Cohen–Macaulay, and has the same Hilbert series as the original sphere ring.

## Format limitation

Every fiber retains \(ac=0\), while \(a\) and \(c\) are nonzero degree-one classes. The unchanged squarefree initial ideal also implies that the homogeneous ring is Cohen–Macaulay of dimension four, so its homogeneous ideal is saturated. Consequently these projective fibers remain reducible; this family cannot produce an integral Calabi–Yau threefold.

There is a related limitation on the enlarged flag-center coefficient format. With leading replacements
\[
\begin{array}{lll}
ac=-tr u^2,&pc=tu b,&ab=-r up-svp,\\
aq=tu d,&pq=0,&pd=t'va,\\
cd=-r'uq-s'vq,&bq=t'vc,&bd=-t'sv^2,
\end{array}
\tag{4}
\]
and \(uv=0\), two central S-polynomials force
\[
t(r-r')=0,\qquad t'(s-s')=0.
\tag{5}
\]
The first follows from \(a(cd)-d(ac)\), after using \(aq=tu d\); its surviving coefficient is \(t(r-r')u^2d\). The second follows from \(b(cd)-c(bd)\), after using \(bq=t'vc\); its surviving coefficient is \(t'(s-s')v^2c\). Both target monomials are standard monomials of the proposed initial ring.

When \(t,t'\ne0\), equality of the two pairs of coefficients recovers the ordinary determinantal format. When a coefficient mismatch is allowed by setting \(t=0\) or \(t'=0\), a central monomial such as \(ac\) or \(bd\) persists, precluding integrality within this format. This conclusion concerns only the displayed equations and their unchanged monomial exterior; it does not constrain arbitrary nonbinomial deformations outside the format.

The first identity in (5) gives a sharper formal restriction at the actual continuation point. Its derivation uses only the three equations for \(ac,aq,cd\), and remains valid if the coefficients of \(pd\) and \(bq\) are allowed to vary separately, as in (1). In this larger coefficient format, (1) has \(r=-1\) and \(r'=\rho\). Near \(\rho=0\), the difference \(r-r'=-1-\rho\) is a unit. Hence any compatible formal coefficient deformation obeying these same displayed equations must have \(t=0\) to every order. In particular it cannot activate \(ac\) by introducing the diagonal entry \(U=tu\). This is an all-order restriction inside the coefficient format, not a restriction on the full deformation hull.
