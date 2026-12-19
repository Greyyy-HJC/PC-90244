# No finite packet attains the bulk cost

Supplement to [PC-90244, v1](https://github.com/Greyyy-HJC/PC-90244/blob/v1/proof.md) concerning the question recorded in [Schuture's reply of 19 December 2026](https://github.com/OpenRSI-Foundation/physics-commons/issues/2549#issuecomment-7857752048).

**Theorem.** On the open chain $0,\ldots,m$, let $W_m$ be the infimum of $\mathcal L(u)=\int_0^1\|u(t)\|_2\,dt$ over real unit packets $a\in\mathbb R^m$ and signed $L^2$ controls carrying $(a,0)$ to $(0,a)$. Let $d_m$ denote the infimum from $e_0$ to $e_m$ on the same chain. Under the profile estimates of v1, both infima are attained for each $m\ge1$, and there is a number $0<\delta_m<L^2$ such that

$$
\min\{W_m,d_m/m\}\ \ge\ \frac{L^2}{\sqrt{L^2-\delta_m}}\ >\ L. \tag{1}
$$

Appending a zero to the packet and a zero control at the right gives $W_{m+1}\le W_m$. Since $\inf_m W_m=L$ by v1, we have $W_m\downarrow L$. Every sequence of exact shifts whose costs tend to $L$ must have widths tending to infinity.

**Inputs.** We use the notation and profile identities of v1, Sections 1–2, which rely on [Appendix A](https://github.com/Greyyy-HJC/PC-90244/blob/v1/verification.md) and [Appendix B](https://github.com/Greyyy-HJC/PC-90244/blob/v1/tails.md). In particular $h,k,w$ are smooth and positive on $(0,1)$, $h(s)=k(1-s)$, $w(s)=w(1-s)$, $k'>0$, and $\int_0^1(h+k)=\tfrac12\int_0^1\sqrt w=L^2$. No new interval estimates are needed.

## 1. All equality cases in the three-cut inequality

Write $H(t)=\int_0^t h$ and $K(t)=\int_0^t k$. These primitives are continuous on $[0,1]$. For $0\le a\le s\le c\le1$ put

$$
D(a,s,c)=H(s)-H(a)+K(c)-K(s)-w(s)(s-a)(c-s). \tag{2}
$$

At $s=0,1$ define the entire product term to be zero. We claim $D\ge0$, with equality exactly when

$$
a=s=c,\qquad\text{or}\qquad 0<s<1,\quad (a,c)=(S(s),T(s)). \tag{3}
$$

For $s=b(v)$ the adjacent profile cuts are $S(s)=b(v-1)$ and $T(s)=b(v+1)$, with $0<S(s)<s<T(s)<1$. At $s=0$ the difference is $K(c)$, and at $s=1$ it is $H(1)-H(a)$. Positivity of $h,k$ gives (3) there. Reflection sends $(a,s,c)$ to $(1-c,1-s,1-a)$, preserves $D$ and exchanges the two ends of the contact triple. It suffices to treat $0<s\le1/2$.

Fix $w=w(s)$, $X=s-a$, $Y=c-s$, $l=s-S(s)$ and $r=T(s)-s$. As in v1, Section 3, minimize

$$
A(X)+B(Y)-wXY,\qquad A(X)=H(s)-H(s-X),\quad B(Y)=K(s+Y)-K(s)
$$

over $0\le X\le s$ at fixed $0\le Y\le1-s$. Since $A'(X)=h(s-X)$ is strictly increasing in the interior, $A$ is strictly convex on the closed interval. The minimizer $X(Y)$ is continuous by compactness and uniqueness. It is zero up to $Y_0=h(s)/w$, then solves $h(s-X)=wY$ on the interior branch, and stays at $s$ if it reaches that boundary. Write $G(Y)$ for the minimum. For $Y<Z$ the quotient of $G-B$ between them lies between $-wX(Z)$ and $-wX(Y)$ by minimality. Thus

$$
G'(Y)=k(s+Y)-wX(Y),\qquad 0<Y<1-s,
$$

also at switches. The contact identities of v1 give $h(S)=wr$, $k(T)=wl$, $X(r)=l$ and $G(r)=G'(r)=0$. Thus $0<Y_0<r<1-s$, with $r$ on the interior branch.

There, writing $a=s-X(Y)$, we have

$$
G''=k'(s+Y)-\frac{w^2}{-h'(a)},\qquad
\frac{d}{dY}\log\!\left((-h'(a))k'(s+Y)\right)
=w\frac{h''(a)}{h'(a)^2}+\frac{k''(s+Y)}{k'(s+Y)}
>\frac1Y-\frac1{s+Y}>0 .
$$

The strict estimate uses $(\log h)''>0$ at $a$, $h(a)=wY$, and $(z k'(z))'>0$ at $z=s+Y$. Hence $G''$ can change sign only from negative to positive, with at most one zero on that branch. On a terminal branch $G''=k'(s+Y)>0$.

Now $G(0)=0$, $G'>0$ through $Y_0$, and $G(r)=0$, so $G'$ is negative somewhere in $(Y_0,r)$. After $Y_0$ it must therefore first strictly decrease and then strictly increase, since it returns to zero at $r$. Its only zeros are a first crossing in $(Y_0,r)$ and the second crossing at $r$. Consequently $G>0$ on $(0,r)$ and on $(r,1-s]$, the last endpoint following by continuity and strict increase after $r$. Uniqueness of $X(Y)$ at $0$ and $r$ proves (3).

## 2. Boundary cuts and a uniform gap at fixed width

Let $p=(p_0,\ldots,p_m)$ belong to the closed probability simplex $\Delta_m$. Set $P_{-1}=0$, $P_j=\sum_{i=0}^j p_i$ and $P_m=1$. With the endpoint convention in (2), define

$$
E(p)=\sum_{j=0}^{m-1} w(P_j)p_jp_{j+1}.
$$

Summing (2) and using $H(1)+K(1)=L^2$ gives the exact identity

$$
L^2-E(p)=K(p_0)+H(1)-H(P_{m-1})+
\sum_{j=0}^{m-1}D(P_{j-1},P_j,P_{j+1}). \tag{4}
$$

In particular the two uncovered integrals must be retained. Repeated partition points contribute intervals of length zero.

**Pointwise strictness.** Let $i$ and $j_*$ be the first and last indices with positive mass. If $i=j_*$, then $E=0$. Otherwise the cut $j=i$ has $a=0<s=p_i<1$, excluding both alternatives in (3). The cut $j=j_*-1$ has $s<1=c$ and $s>0$, again excluding both. These cuts can coincide. A gap in the support can give $c=s$ at the first cut or $a=s$ at the last, without restoring equality. Thus $E(p)<L^2$ everywhere.

**The endpoint limit.** Put $k_0=\lim_{z\downarrow0}k(z)$, finite by positivity and monotonicity. We will use

$$
\lim_{s\downarrow0}s w(s)=k_0,\qquad
\lim_{s\uparrow1}(1-s)w(s)=k_0. \tag{5}
$$

Indeed $s w(s)\ge (s-S(s))w(s)=k(T(s))\to k_0$ since $T(s)\to0$. For fixed $0<t<1$, apply (2) with $(a,s,c)=(0,s,t)$ and $0<s<t$ to obtain

$$
s w(s)\le\frac{H(s)+K(t)-K(s)}{t-s}.
$$

Thus $\limsup_{s\downarrow0}s w(s)\le K(t)/t$. Letting $t\downarrow0$ gives the upper bound $k_0$. Reflection proves the second limit. In fact $k_0>0$ by the bound on $e$ in v1, Appendix B3. Thus $E(\varepsilon,1-\varepsilon,0,\ldots)\to k_0$ while $E(0,1,0,\ldots)=0$. Pointwise strictness and compactness alone would leave a gap in the argument.

**A continuous lower bound for the deficit.** Put $q(0)=k_0$ and $q(s)=s w(s)$ for $0<s<1$. On $0\le s\le c\le1$ set

$$
R(s,c)=
\begin{cases}
\big[K(c)-K(s)-q(s)(c-s)\big]_+,&s<1,\\
0,&s=1,
\end{cases}
\qquad [z]_+=\max\{z,0\}.
$$

This function is continuous at $s=0$ by (5) and at $s=1$ by $0\le R(s,c)\le K(1)-K(s)$. For $0<s<1$, dropping $H(s)-H(a)\ge0$ and using $s-a\le s$ gives $D(a,s,c)\ge R(s,c)$ because $D\ge0$. This also holds at both endpoints by their explicit values. Crucially,

$$
R(0,c)=\int_0^c (k(z)-k_0)\,dz>0\qquad(c>0)
$$

by strict increase of $k$. This positive remainder persists as the preceding cumulative mass tends to zero.

By (4) we have $L^2-E(p)\ge J_m(p)$, where

$$
J_m(p)=K(p_0)+\sum_{j=0}^{m-1}R(P_j,P_{j+1}).
$$

This continuous function is positive on the entire simplex. If $i=0$, its first term is positive. If $i>0$, its summand at $j=i-1$ is $R(0,p_i)>0$. Hence $\delta_m=\min_{\Delta_m}J_m>0$. Also $\delta_m<L^2$ since $E(1/2,1/2,0,\ldots)>0$. This proves the uniform estimate $E\le L^2-\delta_m$. It uses $D\ge0$ from Section 1 and is independent of the classification of equality cases.

## 3. Exact shifts and arbitrary admissible controls

For a real unit state satisfying $\dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1}$ with missing end terms omitted, put $p_j=x_j^2$. The state and the cuts are absolutely continuous, and cancellation gives $\dot P_j=-2u_jx_jx_{j+1}$ almost everywhere. No division by an amplitude is needed.

Take continuous cutoffs $0\le\chi_\nu\le1$ supported compactly in $(0,1)$ and increasing to one there. Let $f_\nu=\chi_\nu\sqrt w/2$ in the interior, extend it by zero at both endpoints, and set $F_\nu(s)=\int_0^s f_\nu$. For $\Phi_\nu=\sum_{j=0}^{m-1}F_\nu(P_j)$ the ordinary chain rule and Cauchy–Schwarz give almost everywhere

$$
|\dot\Phi_\nu|
\le \|u\|_2\left(\sum_{j=0}^{m-1}4f_\nu(P_j)^2p_jp_{j+1}\right)^{1/2}
\le \sqrt{L^2-\delta_m}\,\|u\|_2. \tag{6}
$$

This includes cuts at $0$ and $1$, and allows arbitrary signs, zeros and changes of support over time.

For a shift let $A_{-1}=0$ and $A_j=\sum_{i=0}^j a_i^2$, so $A_{m-1}=1$. The initial and final cuts are $A_j$ and $A_{j-1}$. Therefore

$$
\Phi_\nu(0)-\Phi_\nu(1)
=\sum_{j=0}^{m-1}\big(F_\nu(A_j)-F_\nu(A_{j-1})\big)=\int_0^1 f_\nu.
$$

For $e_0\to e_m$ the change is $m\int_0^1 f_\nu$. Integrate (6) first. Then monotone convergence and v1, equation (3), give $\int_0^1 f_\nu\to\frac12\int_0^1\sqrt w=L^2$. This proves (1) for the infima directly, without assuming a minimizing path or applying a chain rule to a singular primitive.

## 4. Existence of a minimizer at each fixed width

We give a separate compactness argument. Both admissible sets are nonempty by adjacent rotations, taking $a=e_0$ for a shift. Choose a minimizing sequence $(x^q,u^q)$ with lengths $C_q\le C$. A length bound alone need not bound the $L^2$ norms of the controls. Use the time change

$$
\tau_q(t)=\frac{t+\int_0^t\|u^q(r)\|_2\,dr}{1+C_q},\qquad t_q=\tau_q^{-1}.
$$

This absolutely continuous bijection has derivative at least $1/(1+C_q)$ almost everywhere, so its inverse is Lipschitz. Set $y^q=x^q\circ t_q$ and $v^q=(u^q\circ t_q)t_q'$. Change of variables in the integral state equation and the length preserves feasibility and cost. Almost everywhere,

$$
\|v^q(s)\|_2=(1+C_q)\frac{\|u^q(t_q(s))\|_2}{1+\|u^q(t_q(s))\|_2}\le1+C.
$$

Indeed $\tau_q$ maps null sets to null sets, so the inverse derivative formula applies almost everywhere, including the images of intervals of zero control.

Write the state equation as $\dot y=M(v)y$. The skew matrix $M$ is linear in $v$ and has Frobenius norm $\sqrt2\|v\|_2$. Thus $y^q$ are uniformly Lipschitz and unit valued. Arzelà–Ascoli and weak compactness in $L^2$ give a subsequence with $y^q\to y$ uniformly and $v^q\rightharpoonup v$ in $L^2$. The endpoint pairs form a compact set, the continuous image of the packet sphere for shifts or a singleton for transfers. Thus the limiting pair is admissible, even if some packet coordinates vanish.

For every $t$, the integral of $M(v^q)(y^q-y)$ over $[0,t]$ tends to zero by uniform convergence and the uniform $L^1$ bound. The integral of $M(v^q-v)y$ tends to zero by weak convergence, testing against components of $y$ times $\mathbf 1_{[0,t]}$. Hence the limit solves the integral state equation. Finally

$$
\mathcal L(v)=\sup_{\|\varphi(t)\|_2\le1\ {\rm a.e.}}\int_0^1\varphi(t)\cdot v(t)\,dt
\le\liminf_q\mathcal L(v^q),
$$

since each measurable test belongs to $L^2$ and the pointwise unit direction of $v$ (zero where $v=0$) realizes the supremum. The limit attains the infimum. By (1) its cost is strictly above the bulk bound.
