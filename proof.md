# The bulk speed limit for quantum state transfer

**Proposed computer-assisted proof for [Physics Commons PC-90244](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90244).** The question is due to Xinglang Zhang and Zhiqing Cui, [issue 2414](https://github.com/OpenRSI-Foundation/physics-commons/issues/2414). This manuscript and its supporting calculations await independent review.

## Statement and strategy

On sites $0,\ldots,n$, let $\dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1}$ with absent terms omitted, real unit state, and real square-integrable controls. Cost is $\int_0^1\|u(t)\|_2\,dt$. Write $d_n$ for the cost infimum from $e_0$ to $e_n$ and $\ell=\inf_{n\ge1}d_n/n=\lim d_n/n$ by concatenation. Let $W$ be the infimum over all finite widths and unit vectors $a$ of the cost of taking $(a,0)$ to $(0,a)$.

**Claim.** There is a constant $L$ such that

$$
d_n\ge nL,\qquad \ell=W=L,\qquad
1.13030701345699353125<L<1.13030701345699353126.
$$

The numerical interval locates the constant. Equality follows from a common analytical construction for the two bounds. A translating solution on the infinite chain supplies a weight for every cumulative probability cut. A three-variable inequality makes the sum of the weighted cuts a speed bound even for unrelated paths. At the end, two small rotations convert the translating solution into exact open-chain shifts.

The coupled equations below are motivated by the translating profiles in [Stepanenko et al., Fig. 3](https://arxiv.org/abs/2511.11508). The speed estimate extends the cumulative-cut method in [Román-Cortés et al., Supplement II.B](https://arxiv.org/abs/2612.22884). No numerical optimality assumption from either paper is used.

The [interval calculation](verification.md) starts from an untrusted decimal seed. The [tail estimates](tails.md) extend it to the infinite chain.

## 1. The profile

For a scalar function of $v$, a subscript $i$ means evaluation at $v+i$, and $+$ and $-$ mean shifts by one. Use the smooth functions $x,y$ constructed in the two appendices. They satisfy

$$
u=yx_+-xy_+,\quad x'=u x_+-u_-x_-,\quad y'=u y_+-u_-y_- . \tag{1}
$$

Here $x$ is positive and even, $y$ odd and positive sufficiently far to the left, and $u>0$. The reflection gives $u(v)=u(-1-v)$. The amplitudes decay at least geometrically in both tails, $x(v-1)/x(v)\to0$ on the left, and $y$ is bounded. We have $\sum_{j\in\mathbb Z}x(v+j)^2=1$. Put

$$
L^2=\sum_j u(v+j)^2,\qquad b(v)=\sum_{j\le0}x(v+j)^2.
$$

The direction in (1) corresponds to leftward motion. We reverse the parameter for a rightward shift in Section 5. The sum for $L^2$ is constant. Indeed if $V_j=y_jx_{j+2}-x_jy_{j+2}$, differentiation gives $u_j'=u_{j+1}V_j-u_{j-1}V_{j-1}$, so the terms cancel in pairs. All sums and differentiated sums here converge locally uniformly by decay and (1). The numerical enclosure of $L$ is proved in the shooting appendix.

Then $b'=2uxx_+>0$, $b(-1-v)=1-b(v)$, and $b$ runs from 0 to 1. For $s=b(v)$ put

$$
S(s)=b(v-1),\quad T(s)=b(v+1),\quad
w(s)=\left(\frac{u}{xx_+}\right)^2,\quad
k(s)=\left(\frac{u_-}{x}\right)^2,\quad
h(s)=\left(\frac{u_+}{x_+}\right)^2=k(1-s).
$$

In particular $w(1-s)=w(s)$. The appendices prove two shape properties.

* $k'(s)>0$ and $(s k'(s))'>0$ for $0<s\le1/2$.
* $h'(s)<0$ and $(\log h(s))''>0$ for $0<s\le1/2$.

By reflection, on the upper half $k'>0$ and $k''>0$, so $(s k')'>0$ on the whole interval. Both $h,k$ are integrable. On the left $u=O(x_+)$, $u_-=O(x)$ and $u_+=O(x_{+2})$ by boundedness and the tail ratios. Thus $k$ stays bounded and $h(b(v))b'(v)=O(x x_{+2}^2)$. Reflection handles the right.

## 2. An exact identity along the profile

We first prove equality at $a=S(s),c=T(s)$ in the desired inequality

$$
w(s)(s-a)(c-s)\ \le\ \int_a^s h(z)\,dz+\int_s^c k(z)\,dz,
\qquad 0\le a\le s\le c\le1,\quad 0<s<1. \tag{2}
$$

Let $l=s-S(s)=x^2$ and $r=T(s)-s=x_+^2$. By definition $h(S(s))=wr$ and $k(T(s))=wl$. Thus at these endpoints the partial derivatives in $a,c$ of the difference in (2) vanish. To compare the derivatives in $s$, write $\lambda=y/x$. Equation (1) gives

$$
\lambda'=-\frac{u^2+u_-^2}{x^2},\qquad
\sqrt{w(b(v))}=\lambda-\lambda_+ .
$$

Consequently $w'(s)lr=(\lambda-\lambda_+)'=h(s)-k(s)-w(r-l)$, using $b'=2\sqrt w\,lr$. This makes the partial derivative in $s$ of the difference zero as well. The difference is constant along the curve, and tends to zero as $v\to-\infty$ by integrability and $wlr=u^2$. This proves contact.

Summing the identities over all integer translates of $v$ counts each interval of the partition once for each budget. A change of variables also gives

$$
\int_0^1(h+k)\,ds=L^2,\qquad
\frac12\int_0^1\sqrt{w(s)}\,ds=\int_{\mathbb R}u(v)^2\,dv=L^2 . \tag{3}
$$

## 3. Why contact is a global bound

By reflection take $s\le1/2$. Freeze $w=w(s)$, and write $X=s-a,\ Y=c-s$. Put $A(X)=\int_{s-X}^{s}h$ and $B(Y)=\int_s^{s+Y}k$. We need $A(X)+B(Y)-wXY\ge0$.

For fixed $Y$, $A$ is strictly convex. Its minimizing choice in $A(X)-wXY$ is $X=0$ up to $Y_0=h(s)/w$, then it is determined by $h(s-X)=wY$ as long as the solution is interior. Beyond that it stays at $X=s$ if the boundary is reached. Call this choice $X(Y)$ and the minimized difference $G(Y)$. We have $G(0)=0$ and $G'=k(s+Y)-wX(Y)$ in the open interval, including the switches by continuity. At the contact point $Y=r$ we have $X=l$, $G(r)=G'(r)=0$, and $r>Y_0$.

On the interior branch, with $a=s-X(Y)$,

$$
G''=k'(s+Y)-\frac{w^2}{-h'(a)}.
$$

The product $[-h'(a)]k'(s+Y)$ is strictly increasing there. Indeed, differentiating its logarithm with respect to $Y$ gives

$$
w\frac{h''(a)}{h'(a)^2}+\frac{k''(s+Y)}{k'(s+Y)}
> \frac1Y-\frac1{s+Y}>0 .
$$

Here we used $h(a)=wY$ and the two shape properties. Hence after $Y_0$, $G'$ can only decrease then increase, allowing either phase to be empty. On any terminal boundary branch $G''=k'>0$. Before $Y_0$ we have $G'>0$. Since $G$ returns to zero at $r$ with zero derivative, $G'$ must be negative somewhere before $r$. Its only possible return from negative to zero is on the increasing branch. Thus $G$ never goes below zero, also at the endpoints by continuity. This proves (2).

## 4. A bound for every finite protocol

Now $x_j(t)$ denotes an arbitrary finite trajectory, with no sign or monotonicity assumptions. Set $p_j=x_j^2$, $P_j=\sum_{i=0}^j p_i$, $P_{-1}=0$, $P_n=1$. Sum (2) with $(a,s,c)=(P_{j-1},P_j,P_{j+1})$. For $s=0,1$ take the left term as zero. The two families of intervals have disjoint interiors within each family. By (3),

$$
\sum_{j=0}^{n-1} w(P_j)p_jp_{j+1}\le L^2 .
$$

For full endpoint rigor, let $f$ be a nonnegative continuous function compactly supported in $(0,1)$ with $f\le\sqrt w/2$, and $F(s)=\int_0^s f$. Since $\dot P_j=-2u_j x_jx_{j+1}$, Cauchy–Schwarz gives $|d(\sum_{j<n}F(P_j))/dt|\le L\|u\|_2$ almost everywhere. From $e_0$ to $e_n$ the absolute change is $n\int f$. Let continuous cutoffs increase to one in the interior. Equation (3) gives $nL^2\le L\mathcal L$, hence $\ell\ge L$.

## 5. An exact finite shift with vanishing overhead

The infinite state $x(j-t)$ moves right under controls $u(j-t)$ and has length $L$ for one step. Restrict to $-N,\ldots,N$, $N\ge2$, by adding all probability outside the window to the nearer endpoint and taking positive square roots. For each surviving internal cut the cumulative probability is still $b(j-t)$. Choose the finite control by dividing its negative time derivative by twice the product of the two new adjacent amplitudes. Neither amplitude decreased, so the control magnitudes are bounded by the corresponding original ones. Subtracting successive cut equations recovers the finite state equation, including at the ends.

At time zero, first consider the compressed state with the last site also folded into its predecessor, leaving the last site zero. Rotate this final pair to undo that fold. Run the compressed path. At time one, rotate the first pair to fold the first site into the second. Now the end vector is exactly the right shift of the starting vector. In both vectors the two folded blocks correspond to exactly the same original index ranges, translated by one. The rotations cost

$$
\arctan\frac{\sqrt{\sum_{j\ge N}x(j)^2}}{x(N-1)}
\quad\text{and}\quad
\arctan\frac{\sqrt{\sum_{j\le-N-1}x(j)^2}}{x(-N)} .
$$

Both vanish by the tail ratio and reflection. Each finite concatenation can be rescaled piecewise linearly to the unit time interval with square-integrable controls and unchanged length. Thus $W\le L$.

Finally, preparing any one finite packet from its left endpoint and unpacking it at the right after $q$ steps costs a bounded amount independent of $q$, by successive adjacent rotations. Dividing by the distance and letting $q$ grow gives $\ell\le W$. Together the inequalities yield $\ell=W=L$. No finite-width minimizer is asserted.
