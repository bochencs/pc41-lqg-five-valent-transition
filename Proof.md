# A seven-term transition at valence five

Let $A$ be the real multiplier of $\mathrm iN_vV_\star/(3\ell_0^2)$ in the PC-41 `five` matrix element. With positive fourth roots, the answer is $A=\sum c\lambda^{1/4}$ over these rows, taking both matched signs in each paired row:

| $\lambda$ | $c$ |
|---|---|
| $63/16$ | $-2/9$ |
| $65/16\pm5\sqrt{41}/8$ | $-3/5\pm13\sqrt{41}/205$ |
| $(279\pm\sqrt{75489})/32$ | $-1/4\pm261\sqrt{75489}/100652$ |
| $(303\pm\sqrt{90609})/32$ | $1/4\mp429\sqrt{90609}/120812$ |

The computation below uses only the action on vectors generated from the two singlets. No choice of eigenvectors in degenerate eigenspaces is needed.

## Rational spin coordinates

Use doubled degrees $n=2j$ and monomials $e_{n,r}=x^r y^{n-r}$, $0\le r\le n$, of magnetic weight $r-n/2$. Make them orthogonal with squared norms $1/\binom nr$. Then $J_+=x\partial_y$, $J_-=y\partial_x$ are adjoints and $J_z$ gives the weight. Tensor products use the product metric.

The source and target degrees are $I=(1,1,1,1,4)$ and $F=(1,2,0,1,4)$. In either case the first four legs must couple to their maximal spin 2 to cancel the fifth, so every partial coupling is maximal. For $R=\sum_{i=1}^4 r_i$ define the unnormalized vector

$$
S_n=\sum_{r_1,\ldots,r_4}(-1)^R\left(\prod_{i=1}^4\binom{n_i}{r_i}\right)e_{n,(r_1,r_2,r_3,r_4,4-R)}.
$$

Here $e$ with tuple indices denotes a tensor product. Indeed the maximal-spin vector at fixed $R$ comes from lowering the all-up state; in the first four monomial factors its coefficients are the binomial product divided by $\sqrt{\binom4R}$. The normalized fifth factor cancels this denominator. The Condon–Shortley singlet phase is $(-1)^{4-R}$, so the required unit vector is $S_n/\sqrt5$.

## Auxiliary and loop maps

Write $a,b\in\{-1,+1\}$ for doubled fundamental indices. For an ordinary coupling to the upper branch the two maps for $+,-$ are multiplication by $x,y$ respectively. For the lower branch they are $-\partial_y,\partial_x$ divided by $\sqrt{n(n+1)}$. To see the normalization, on normalized monomials the upper amplitudes are $\sqrt{(r+1)/(n+1)},\sqrt{(n-r+1)/(n+1)}$ and the lower ones are $-\sqrt{(n-r)/(n+1)},\sqrt{r/(n+1)}$, with the highest first-leg weight positive in the lower highest-weight state.

The dual map multiplies the ordinary map at $-a$ by $a$. Thus on leg $k=1,4,5$ its numerator $D_a$ is $(y,-x)$ for the upper branch and $(\partial_x,\partial_y)$ for the lower, in $+,-$ order. The squared denominator $h$ is respectively $1$ or $n_k(n_k+1)$.

Define $M_{ba}$ as the prescribed central loop tensor multiplied by $\sqrt2$ to clear the leg-3 lower denominator. With $X_+=x_2$, $X_-=y_2$, $P_+=-\partial_{y_3}$, $P_-=\partial_{x_3}$, it is

$$M_{ba}=-a(X_b P_{-a}+X_{-a}P_b).$$

Equivalently, for $s=2r_3-1$ the two summands act when $s=a$ and $s=-b$ respectively, each with coefficient $-as$. Both set $r_3$ to zero and add one to $r_2$ if the corresponding multiplier is $x_2$. This keeps both contributions when the conditions coincide.

The two ordered arc orientations give the same signed contribution since both the determinant and loop difference reverse. Their factor 2 cancels the two $1/\sqrt2$ factors from the arc Haar projection and the leg-3 coupling. Other arcs are orthogonal by integration of an unpaired fundamental matrix; the spectator has unit overlap. The residual factor is $w=\sigma_{23k}/(5h)$ with signs $-,+,-$ for $k=1,4,5$.

## Integer grasp and moments

For each modified degree list form $G=4Q/\mathrm i$ and $B=-G^2=16Q^2$. For each increasing triple and its three cyclic orders $(i,j,l)$, add to $G e_r$ the following two terms:

$$
\sigma_{ijl}(2r_i-n_i)\left[(n_j-r_j)r_l e_{r+u_j-u_l}-(n_l-r_l)r_j e_{r-u_j+u_l}\right],
$$

where $u_j$ is a unit coordinate vector. This follows by writing the cross product in ladder operators. The signs are $\sigma_{ijl}=\operatorname{sgn}\det(t_i,t_j,t_l)$ for the ordered tangents $(1,0,0),(0,1,0),(0,0,-1),(-1,-1,1),(1,2,3)$. In the product metric $G$ is skew-adjoint, hence $B$ is positive semidefinite.

For a fixed leg and branch put $v_b=D_b S_I$, $z_a=D_a S_F$. Each lies in total spin $1/2$ because coupling the singlet to a fundamental and projecting the selected leg is equivariant. The scalar grasp preserves this sector. The two volume locations have moments

$$
m_d^I=w\sum_{a,b}\langle z_a,M_{ba} B_I^d v_b\rangle,\qquad
m_d^F=w\sum_{a,b}\langle B_F^d z_a,M_{ba}v_b\rangle.
$$

Subscripts on $B$ refer to the corresponding degree list **after** the branch change. These formulas use commutation of the auxiliary map with the loop on disjoint legs and self-adjointness on the final side. In particular the ket index is $b$, not $a$.

For each side take $u=v_b$ or $z_a$, respectively. Applying the displayed integer rule twice per power gives $B^2u=TBu-Pu$ for both choices of the free index. The following are the full nontrivial blocks; $+$ and $-$ raise and lower the doubled degree by one.

| Leg | Branch | Side | $T$ | $P$ | $m_0$ | $m_1$ | $m_2$ |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | + | I | 279 | 588 | −1/2 | 126 | 35448 |
| 1 | + | F | 140 | 0 | −1/2 | 80 | 11200 |
| 4 | + | I | 303 | 300 | 1/2 | −246 | −74688 |
| 4 | + | F | 140 | 0 | 1/2 | −80 | −11200 |
| 5 | − | I | 130 | 125 | −6/5 | −26 | −3230 |
| 5 | − | F | 63 | 0 | −6/5 | −14 | −882 |

For the opposite branch on each leg, $Bu=0$ on both sides. To reproduce the table, `powers` in `verify.py` constructs $(u,Bu,B^2u)$ as integer dictionaries. `recurrence` solves two independent coordinate equations for $T,P$ when available and checks **every** coordinate, including those absent from $u$. `block` pairs monomials with reciprocal binomial weights. Thus the reduction is a vector identity, not an extrapolation from three scalar moments.

## Spectral reduction and sign

By the spectral theorem only roots of $t^2-Tt+P$ can contribute on these vectors. For $P=0$ the zero root has zero volume and the coefficient at $T/16$ is $m_1/T$. The two $T=140$ terms cancel; $T=63$ gives $-14/63$. For $P>0$ let $\Delta=T^2-4P$. Solving the zeroth and first moment equations gives

$$
\lambda_\pm=\frac{T\pm\sqrt\Delta}{32},\qquad
c_\pm=\frac{m_0}{2}\pm\frac{m_1-Tm_0/2}{\sqrt\Delta}.
$$

The three discriminants are $75489,90609,16400$, the last equal to $20^2\cdot41$. This yields the seven terms stated above.

For an integer radicand $d$, bracket its square root by consecutive multiples of $10^{-24}$ beginning at $\lfloor\sqrt{10^{48}d}\rfloor/10^{24}$. Apply signed rational interval arithmetic to each coefficient and eigenvalue. For each positive eigenvalue endpoint $q$, the lower grid index for its fourth root is $\operatorname{isqrt}(\operatorname{isqrt}(\lfloor10^{72}q\rfloor))$ at spacing $10^{-18}$. Increment the upper index by one. Summing the minima and maxima of the four endpoint products per term gives, with outward rounding,

$$-1.825148265736307 < A < -1.825148265736306.$$

The interval excludes zero. The result is specific to the fixed graph, ordering and phases of the PC-41 Euclidean benchmark.

Background: T. L. M. Guedes, G. A. Mena Marugán, M. Müller and F. Vidotto, *Taming Thiemann's Hamiltonian constraint in canonical loop quantum gravity: reversibility, eigenstates and graph-change analysis*, arXiv:2412.20272v2 (2025), Sections III, VII and VIII.
