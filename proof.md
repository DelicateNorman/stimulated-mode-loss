# Does phase help stimulated photon addition?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. An open question and supporting results for review.

## 1. Problem

An excited two-level atom couples resonantly to a single outgoing channel with no other decay. Send in $n=N-1$ photons in one mode and test whether **all** $N$ emerge in one mode, which can differ from the input. Here $N\ge2$ is an integer. In a frame rotating at resonance, choose any unit vectors $f,h\in L^2(0,\infty)$ as input and output envelopes. Use time $s=N\gamma t$ with population decay rate $\gamma$, and put $q=1/N$.

Here is a scalar definition. First take bounded-support pulses. Set $z=\int\bar h f$ and use a formal variable $x$ in the equations
$$
 a'=-qa/2-x f b,\qquad b'=\bar h a,\qquad (a(0),b(0))=(1,0).
$$
With $B_p=[x^p]b(\infty)$ set
$$
 A_N(f,h)=\sum_{p=0}^{N-1} z^{N-1-p}
          \prod_{j=1}^p(1-jq)\, B_p .
 \tag{1}
$$
Empty products and zeroth powers are one. Extend by norm continuity. Sections 3–4 justify this prescription.

For $\mathbb K=\mathbb R,\mathbb C$ define $P_N^{\mathbb K}$ as the supremum of $|A_N(f,h)|^2$ for pairs of $\mathbb K$-valued unit envelopes. Real functions may change sign.

**Question.** Is $P_N^{\mathbb R}=P_N^{\mathbb C}$ for every $N\ge2$? Prove equality for all $N$, or establish a strict separation for some $N$. Independent constant phases have no effect. The issue is time-dependent phase in either pulse.

\newpage

## 2. A common sharp asymptote

We obtain the following partial result:
$$
 \begin{aligned}
 &P_N^{\mathbb C}<1 \quad(N\ge2),\\
 &\lim_{N\to\infty} N^2(1-P_N^{\mathbb K})
     =\frac18-\frac{\pi^2}{128}=0.0478937156\ldots
       \qquad(\mathbb K=\mathbb R,\mathbb C).
 \end{aligned}
 \tag{2}
$$
Consequently the possible advantage is $o(N^{-2})$. This does not force it to vanish. Our construction for the limit even uses nonnegative real pulses.

The success event is projection on a complete $N$-photon Fock state. The mean energy radiated forward, the probability that the atom decays and the occupation of the most populated mode are different observables. The question asks if general phase control buys anything over a single real quadrature with sign changes.

The proof of the lower bound on loss uses only earlier portions of the field. If little light can appear outside the target mode, a one-photon test forces a specific pulse shape on every interval up to a fixed rotation area below $\pi/2$. A two-photon test on the same interval then has a residual variance with two components. Keeping both gives the constant in (2). This argument allows pulses of unbounded duration, arbitrary phase and shapes varying with $N$.

The upper bound on loss uses an input close to a Lorentzian in amplitude and a small output deformation. Matching requires control of the end of the pulse, where an expansion in inverse photon number at a fixed time would not suffice.

Sections 3–6 justify the model and exclude certain delayed pulses. Sections 7–16 give the lower estimate on loss. Sections 17–25 construct the matching pulses. The remaining sections discuss finite photon numbers, checks and references.

\newpage

## 3. A causal isometry

We describe the traveling field in bosonic Fock space. The exponential vector $e(w)$ has components $w^{\otimes j}/\sqrt{j!}$ in symmetric tensor powers. On ordered times $s_1<\cdots<s_j$ multiply the symmetric wavefunction by $\sqrt{j!}$, so the norm uses ordinary simplex integration. In this convention $e(w)$ has ordered components $\prod_i w(s_i)$.

Let $D=|g\rangle\langle e|$ be atomic lowering and $E=D^*D$. For an incident exponential vector $e(w)$ on a finite interval the output at any ordered set of times is obtained by propagating an atomic column. Between counts and at each count, respectively, use
$$
 K_w=-qE/2-\sqrt q\,wD^*,\qquad
 J_w=wI+\sqrt q\,D .
 \tag{3}
$$
That is, solve $v'=K_w v$ and multiply by $J_w$ at each count. This is the one-channel Markov coupling with identity transmission and emission operator $\sqrt q\,D$, in the sign convention of [1]. It can also be taken as an elementary dilation of (1).

Indeed the sum over ordered records of inner products of outputs, for inputs $e(u),e(w)$, evolves by
$$
 K_u^*+K_w+J_u^*J_w=\bar u w I .
$$
Differentiating the endpoint adds the last-count term. Integration gives the exponential-vector inner product times the initial atomic pairing. The series is absolutely controlled on bounded intervals by the integral of $\|K_w\|$ and the exponential series in $\int\|J_w\|^2$, and similarly for $u$. Thus the map extends isometrically from the total set of exponential vectors.

Concatenation acts only on the atom and unused time intervals. Future input factors are unchanged until used. These statements follow first on exponential vectors, then by linearity and completion.

\newpage

## 4. Projection on an output mode

Take the atom initially excited. Each monomial in (3) conserves total excitation: a transmission uses one incoming photon, an absorption raises the atom, and an emission lowers it. This follows by matching degrees in the incident function. With vacuum after a finite input the atom ends in the ground state: any remaining excited component decays with amplitude $e^{-qs/2}$ over an additional time $s$, emitting one photon into that tail. This defines the infinite-time output isometry, first for finite inputs of bounded temporal support, then by density.

Test incident $e(\lambda f)$ against output $e(\bar\mu h)$ and the ground state. Summing the ordered series amounts to propagation with matrix
$$
 \lambda\mu\bar h f I-qE/2-\sqrt q\,\lambda f D^*
                         +\sqrt q\,\mu\bar h D .
$$
Extract the scalar exponential $\exp(\lambda\mu z)$. The remaining column is $(a,\sqrt q\,\mu b)$ of Section 1, with $x=q\lambda\mu$ in the differential equation. For normalized Fock states the desired amplitude is the coefficient of $\lambda^{N-1}\mu^N$ multiplied by $\sqrt{(N-1)!N!}$. This gives exactly (1), including the falling weights. The same argument applies to integrable pulses or by truncation where the coefficient series converge.

In particular the modulus is at most one. At fixed $N$, replacing the two unit modes by $\tilde f,\tilde h$ changes the amplitude by at most
$$
 (N-1)\|f-\tilde f\|_2+N\|h-\tilde h\|_2,
$$
by telescoping tensor products. This proves the asserted extension. For loss $\varepsilon=1-|A_N|^2$ the full output is within norm $\sqrt{2\varepsilon}$ of the target up to phase. Any event orthogonal to the target has probability at most $\varepsilon$.

\newpage

## 5. The first two count sectors

Temporarily use lifetime units $r=s/N$ and physical envelopes $F(r)=\sqrt N f(Nr)$, $H_o(r)=\sqrt N h(Nr)$. Thus (3) uses rate one. Write $X(t),Y(t)$ for the two cumulative mode intensities through time $t$.

The actual and target probabilities for vacuum on this interval are
$$
 e^{-t}(1-X(t))^n,\qquad (1-Y(t))^N .
 \tag{4}
$$
No count leaves the atom excited, so every incident photon must be in the tail. For exactly one count through a fixed time $\tau$, the two actual amplitudes as functions of the count time $0<r<\tau$ are
$$
 \begin{aligned}
 &(1-X(\tau))^{n/2} e^{-r/2},\\
 &(1-X(\tau))^{(n-1)/2} e^{-\tau/2}
 \left[W(r)-\int_r^\tau e^{(v-r)/2}W(v)\,dv\right],
 \qquad W=\sqrt n\, F .
 \end{aligned}
 \tag{5}
$$
They correspond to ground with $n$ future photons and excited with $n-1$ future photons. These are orthogonal states before further evolution. Formula (3) gives the second line by transmission or by emission followed by absorption. Tail modes here are normalized when occupied with nonzero weight.

Suppose along a sequence $\varepsilon\to0$ and $(1-X(\tau))^n$ stays bounded away from zero. Then $W$ is bounded in $L^2(0,\tau)$, also when $N$ grows. Each function in (5) has distance at most $\sqrt\varepsilon$ to the span of $H_o$ restricted to the interval: its orthogonal part is an impossible target event and further evolution preserves norms. In particular this one-dimensional span converges to the span of $e^{-r/2}$. The vacuum probabilities in (4) differ by $o(1)$ uniformly for $t\le\tau$.

\newpage

## 6. A strict finite gap and a delay test

The bracketed map in (5) has bounded inverse on this interval. After multiplication by $e^{r/2}$ it is the Volterra map $G\mapsto G-\int_r^\tau G(v)\,dv$ on $G=e^{r/2}W$; its Neumann series converges by factorial decay. It takes a multiple of $e^{-r}$ to a constant in these coordinates. Hence on a subsequence $W\to A e^{-3r/2}$ strongly. The scalar coefficients have convergent subsequences by boundedness. By (4), $N Y(\tau)$ is bounded too.

For $N\to\infty$, take logarithms of (4) using the positive lower bound. The limiting cumulative intensities $NY(t)$ and $nX(t)$ must differ by $t$. But (5) forces their densities to tend in $L^1$ to $B e^{-r}$ and $|A|^2e^{-3r}$ respectively, impossible. Thus for any near-perfect sequence with $N\to\infty$,
$$
 nX(\tau)\to\infty\quad\text{for each fixed }\tau>0 .
 \tag{6}
$$
Indeed bounded $nX$ on a subsequence would give the excluded vacuum lower bound.

For fixed $N$, (4) would similarly imply, with $v=e^{-t}$,
$$
 (1-B+Bv)^N=v(1-D_0+D_0v^3)^n
$$
for some constants. Polynomial identity at zero forces $B=1$, then $D_0=1$, contradicting $N=n+1$ since $n>0$.

To ensure the vacuum lower bound for fixed $N$, choose $\tau$ so small that $(\sqrt n+\sqrt\tau)^2<N$. The output mean count on this prefix is at most this quantity by the single-count removal formula in Section 7. If $X(\tau)\to1$, then $Y(\tau)\to1$ by (4), forcing mean count tending to $N$. Thus a near-perfect sequence is impossible, proving strictness in (2).

\newpage

## 7. Removing photons from an early interval

Return to scaled time. Stop evolution at $T$, leaving the unused field in the state space. Write $\Psi_m^I$ for the output on input $m_f$ with the excited atom, inserting $D$ at each ordered time in a set $I\subset[0,T]$. It has norm at most one by the isometries between insertions. Let $b(s)$ now denote field annihilation density. For $k\le n$ and distinct times,
$$
 \begin{aligned}
 &b(s_1)\cdots b(s_k)\Psi_n^\varnothing\\
 &=\sum_{I\subset\{s_1,\ldots,s_k\}}
 q^{|I|/2}\sqrt{(n)_{\underline{k-|I|}}}
 \left(\prod_{s_i\notin I} f(s_i)\right)\Psi_{n-k+|I|}^I .
 \end{aligned}
 \tag{7}
$$
Underlining denotes falling factorial. This identity holds for square-integrable vector kernels. On ordered records, removal means evaluating the wavefunction with the indicated times inserted: the usual square-root factors are absorbed in the simplex convention. Expand $J_{\lambda f}$ at the inserted times, and take the normalized coefficient of $\lambda^n$ to obtain (7).

In particular the norm of the one-removal kernel is at most $\sqrt n\|f\|_{[0,T]}+\sqrt{qT}$. Its square is the mean count used in Section 6.

Let $P$ project in $L^2[0,T]$ onto the orthogonal complement of the restricted $h$ (the full space if that restriction vanishes). Write $M_k$ for the squared norm of (7) after applying $P^{\otimes k}$ on its time variables. This equals the $k$th falling factorial moment of the photon count in this subspace, by expansion in an orthonormal basis. Such counts are unaffected by later evolution. The probability of any positive count is at most $\varepsilon$.

\newpage

## 8. Moment bounds for the loss

For the lower bound it suffices to consider sequences with $\varepsilon=O(q^2)$ as $N\to\infty$. All estimates below concern such sequences; $n=N-1$. Since the total count cannot exceed $N$,
$$
 M_1\le N\varepsilon=O(q).
$$
For $k=1$ the direct term in the projected (7) has norm $\sqrt n\|Pf\|_2$, while the other term has norm at most $\sqrt{qT}$. Hence
$$
 \|Pf\|_2\le Cq(1+\sqrt T).
 \tag{8}
$$
Each uninserted variable occurs only in its scalar factor $f$. Thus (7) and contractivity on the inserted variables imply
$$
 M_k^{1/2}\le(\sqrt n\|Pf\|_2+\sqrt{qT})^k
             \le C_k[q(1+T)]^{k/2}.
$$
The integer count inequalities
$$
 M_1\le\varepsilon+M_2,\qquad M_2\le2\varepsilon+M_3
 \tag{9}
$$
follow by separating counts one and two, respectively. In particular if $T\ge c_*>0$ and $qT\to0$,
$$
 M_1/(qT)\to0,\qquad M_3/(qT)^2\to0.
$$

These normalizations matter. The estimate $M_1\le N\varepsilon$ alone would not force the first-order shape relation at fixed $T$. Similarly, counting pairs in a rare high-occupation event without controlling triples might overestimate the probability of loss.

We will lower bound $M_2$ by retaining just two components of the post-removal state. They have a simple uniform description when the absolute pulse area up to $T$ is bounded, even when $T$ grows.

\newpage

## 9. Rotation with lowering insertions

Suppose $\int_0^T|f|\le H=\pi/2$ and $qT\to0$. Let $U(t,s)$ propagate the unitary equation with generator
$$
 J_f(t)=\begin{pmatrix}0&-f(t)\\\bar f(t)&0\end{pmatrix},
 \qquad U(t,0)=
 \begin{pmatrix} a(t)&-\bar b(t)\\ b(t)&\bar a(t)\end{pmatrix}.
$$
Here $a,b$ are the undamped first column. In (7) project the state at the stop onto the excited and ground components with all remaining photons in the full mode $f$, including unused input. The photon numbers in these components are $N-k-1,N-k$ for every $I$.

The two coordinates of the projection of $\Psi_m^I$, $m=n-k+|I|$, equal, up to uniform $o(1)$, the first column of the propagator $U$ with the same $D$ insertions. To verify this, use the exponential-vector calculation of Section 4, with output test mode $f$. Transmission through the unused field completes the scalar to $e^{\lambda\mu}$. An ordered path with $j$ absorptions and $l$ ordinary emissions has weight, besides its ordered integrand and damping,
$$
 q^{(j+l)/2}\frac{\sqrt{m!(m-j+l)!}}{(m-j)!}.
$$
Here inserted lowerings do not produce ordinary photons. The weight vanishes for $j>m$, tends to one for fixed orders and is at most one since $m,m-j+l\le N$ for contributing paths. Damping differs from one by at most $qT/2$. The absolute series is bounded by $\sum H^d/d!$ over $d=j+l$, as the two states force the sequence of ordinary transitions between insertions. This proves the uniform approximation for fixed $k$.

\newpage

## 10. Stopping at a fixed area

Fix $0<A<H$. Stop at the first $T$ with $\int_0^T|f|=A$. We show that this exists for all sufficiently large $N$ and $qT\to0$. Otherwise along a subsequence the area through some fixed lifetime $\tau_0>0$ stays at most $A$. By (6),
$$
 n\int_0^{N\tau}|f|^2\to\infty\quad(0<\tau\le\tau_0).
$$
Choose $\tau_N\downarrow0$ slowly enough that $\tau_N n\int_0^{N\tau_N}|f|^2\to\infty$ by a diagonal choice: at each fixed positive stage the extra multiplier is constant. Temporarily stop at $T=N\tau_N$.

By Section 9, rotating the projected one-insertion column back by $U(T,0)^*$ gives
$$
 U(t,0)^*D U(t,0)e_1=(a\bar b,a^2)^{\mathsf T}.
$$
The projected no-insertion column rotates to $e_1$ up to $o(1)$. In the second coordinate of (7) for $k=1$, the direct term thus contributes $o(\sqrt{qT})$ by (8). The bound for $M_1$ in Section 8 gives
$$
 \|P a^2\|_2=o(\sqrt T).
 \tag{10}
$$
Also $|a|\ge\cos A$ since $|b|' \le |f|\sqrt{1-|b|^2}$ wherever the modulus derivative exists, so $\arcsin |b|$ cannot exceed accumulated area.

Thus the normalized restricted $h$ and $a^2$ approach each other up to phase. By (8) so do normalized $f$ and $h$: here $\sqrt n\|f\|_2\to\infty$ on the prefix. This forces $\int_0^T |f|\ge c_A\sqrt T\|f\|_2$ since $|a^2|\ge\cos^2 A$. The right side diverges by the diagonal choice, a contradiction.

\newpage

## 11. The forced shape on the prefix

Now $T$ is the true first area stop. We have $T\ge A^2$ by normalization, $qT\to0$, and (10) again holds. Introduce $u=t/T\in[0,1]$ and $g(u)=T f(Tu)$. Use the same symbols $a,b,P$ in this coordinate, with $P$ transported by unitary dilation. Equations (8) and (10) give
$$
 \|Pg\|_2=o(1),\qquad \|P a^2\|_2=o(1).
$$
The span complementary to $P$ tends in angle to the line through $a^2$, whose normalized vector has $L^1$ norm at least $\cos^2 A$. Since $\|g\|_1=A$, the coefficient along that span stays bounded. Consequently $\|g-\lambda_N a^2\|_2\to0$ for bounded complex scalars $\lambda_N$ bounded away from zero. Change the constant input phase to make $\lambda_N$ positive: this leaves $a$ unchanged.

Along a subsequence $\lambda_N\to\lambda>0$. The columns are equicontinuous by the bounded $L^2$ norms of $g$. Thus along a further subsequence they converge uniformly, $g$ converges strongly in $L^2$, and the limiting equation has drive $\lambda a^2$. Uniqueness of this smooth real-coordinate ODE yields
$$
 \theta(u)=\arctan(\lambda u),\quad
 a=\cos\theta,\quad b=\sin\theta,\quad g=\lambda\cos^2\theta.
$$
Indeed $\theta'=g$, and the limiting area gives $\lambda=\tan A$. Here and below expressions without errors in rescaled variables describe limits.

The projections converge in operator norm to projection off $g$. Also
$$
 \liminf T\ge\int_0^1g^2\,du=\lambda I_A,\qquad
 I_A=\int_0^A\cos^2\theta\,d\theta ,
 \tag{11}
$$
since the original pulse has unit norm.

\newpage

## 12. The two-removal kernel

In the unit interval variables define
$$
 y_N=\sqrt{n/q}\,P[f(T\,\cdot)] .
$$
This is bounded in $L^2$ by (8). Write $C_u=\cos\theta(u)$, $S_u=\sin\theta(u)$. After the projection and inverse rotation of Section 10, the first component of the one-removal identity divided by $\sqrt q$ gives
$$
 y_N\longrightarrow-P(CS)
$$
strongly: its squared norm before dividing is controlled by $M_1/T$ in the new coordinate, and the insertion column tends uniformly to $W(u)=(C_u S_u,C_u^2)^{\mathsf T}$. Here $P$ on the right denotes the limiting projection.

Apply the same state projections to (7) with $k=2$ and divide by $q$. On $u<v$ the inverse-rotated double insertion has limit
$$
 W_2(u,v)=-C_u\sin(\theta(v)-\theta(u))(S_v,C_v)^{\mathsf T}
$$
with symmetric extension. Indeed after the first lowering the state is $C_u e_2$ and one propagates it to the second insertion. In $L^2([0,1]^2)$ the projected pair kernel converges to
$$
 (P\otimes P)\left[ W_2(u,v)
   -C_u S_u W(v)-C_v S_v W(u)
   +C_u S_u C_v S_v e_1\right].
$$
The direct coefficient relative to $y_N\otimes y_N$ is $\sqrt{1-1/n}\to1$. The uniform insertion errors remain negligible because the uninserted factors after projection are bounded in these normalized variables.

Since $P C^2=0$, the second component reduces to that of the projected $W_2$. In the first component only a single subtraction $C_u S_u C_v S_v$ from $W_2$ remains inside the projection. Both components will contribute to the loss.

\newpage

## 13. Double centering

Set $x=\lambda u=\tan\theta(u)$ and $y=\lambda v$. Divide the vector inside the final projection of Section 12 (after simplification) by $C_u^2 C_v^2$. For $x<y$ one gets
$$
 (-y(y-x)-xy,-(y-x))=(-y^2,-(y-x)).
$$
Projection off $C^2$ in each argument amounts, after this division, to subtracting the two one-variable means and adding back the overall mean under
$$
 d\mu_A(x)=\frac{dx}{I_A(1+x^2)^2},\qquad 0\le x\le \tan A .
$$
Indeed $C_u^4\,du=(I_A/\lambda)d\mu_A$. In particular additive functions of separate arguments vanish. Replace $-\max(x,y)^2$ by $\min(x,y)^2$ and reverse the sign of the second channel. Write $V_A$ for the sum of squared $L^2(\mu_A\otimes\mu_A)$ norms after double centering
$$
 K(x,y)=(\min(x,y)^2,|x-y|).
$$
Then
$$
 \liminf\frac{M_2}{q^2T^2}\ge (I_A/\lambda)^2 V_A.
$$
The factor $T^2$ comes from the two time integrations. By (9), $M_3/(qT)^2\to0$, so (11) gives
$$
 \liminf_{N\to\infty} N^2\varepsilon
 \ge \tfrac12 I_A^4 V_A .
 \tag{12}
$$
This uses nonnegativity of loss and does not need an upper bound on $T$. The subsequence arguments apply along any sequence realizing the liminf.

Let $A\uparrow H$. The full law $\mu_H$ has finite second moment and tail $O(x^{-3})$, so the minimum of two independent draws has finite fourth moment. Thus both kernels are square integrable. Restriction and renormalization give $V_A\to V_H$ by dominated convergence, including for the products defining squared conditional means.

\newpage

## 14. Computing the residual variance

For this calculation put $a=1/H$ and $c=2a=1/I_H$. Let $X,Y$ be independent with law $\mu_H$. The density in angle $\theta=\arctan X$ is $c\cos^2\theta$. Write $u=H-\theta$, $z=\tan\theta$, $S=\sin\theta$, $C=\cos\theta$. The tail beyond $z$ is $a(u-SC)$. For $m(z)=\mathbb E K(z,Y)$,
$$
 \begin{aligned}
 m_1(z)&=1+(z^2-1)au-az,\\
 m_2(z)&=z+a-2azu .
 \end{aligned}
$$
For instance, the first derivative of $m_1$ in $z$ is twice $z$ times the tail; that of $m_2$ is one minus twice the tail. The initial values are $0,a$. These are also obtained by splitting the expectations at $Y=z$.

Integration gives
$$
 \mathbb E m(X)=(1-2a^2,a),\qquad
 \mathbb E |m(X)|^2=2a^2.
$$
For the first pair use $\int_0^H u\cos(2\theta)\,d\theta=1/2$ and $\int_0^H uSC\,d\theta=H/4$. For the squared norm,
$$
 C^2 |m(z)|^2=1+a^2-2au+a^2\frac{d}{d\theta}(u^2\tan\theta).
$$
The endpoint terms vanish. Multiplying by $c$ and integrating proves the stated formula.

Orthogonal projection onto the complement of both one-variable subspaces gives
$$
 V_H=\mathbb E|K(X,Y)|^2-2\mathbb E|m(X)|^2+|\mathbb E m(X)|^2 .
$$
In this formula the constant term of the projection has been added back once. Dropping it, or computing just one component, would give the wrong coefficient.

\newpage

## 15. The lower coefficient

Since $\mathbb E X=a$ and $\mathbb E X^2=1$,
$$
 \mathbb E |X-Y|^2=2-2a^2 .
$$
Conditioning on the smaller draw gives
$$
 \begin{aligned}
 \mathbb E\min(X,Y)^4
 &=2ca\int_0^H(\sec^2\theta-1-S^2)(u-SC)\,d\theta\\
 &=8a^2-3 .
 \end{aligned}
$$
In fact the integral involving $\sec^2\theta$ is $1$ by parts using $(u-SC)'=-2C^2$. The integral involving $1+S^2$ is $3H^2/4-1$ by elementary trigonometric integration.

Hence
$$
 V_H=6a^2-1-4a^2+(1-2a^2)^2+a^2=4a^4-a^2 .
$$
Substitute in (12) and use $I_H=1/(2a)$:
$$
 \liminf_{N\to\infty} N^2\varepsilon
 \ge\frac{4a^4-a^2}{2(2a)^4}
 =\frac18-\frac{H^2}{32}.
 \tag{13}
$$

To pass to the infimum of the loss, select pulse pairs within $N^{-3}$ of that infimum along a subsequence realizing the lower limit. If the scaled lower limit is finite the bounded-loss hypothesis of Section 8 applies; otherwise the inequality is automatic. Nothing requires the best pair to exist.

As a numerical cross-check, **pairs.py** directly integrates separately on the two sides of the diagonal, without the conditional mean formulas. In the order of Section 13, the contributions including the prefactor are approximately $0.025543061$ and $0.022350655$. Their sum is $0.047893716$ to the shown precision.

\newpage

## 16. How the shape condition guides the construction

The first-removal test requires the component $a^2$ to lie in the pulse direction to leading order. On the limiting real trajectory $a=\cos\theta$, so the drive in scaled time is proportional to $\cos^2\theta$. At the shortest allowed prefix durations of (11), with $A$ tending to $H$, the formal limiting law is
$$
 \theta'=c_0\cos^2\theta,\qquad
 f_0(s)=\frac{c_0}{1+c_0^2 s^2},\qquad c_0=\frac{2}{H}.
$$
It has unit squared norm and area $H$. The other first-removal component is $\sin\theta\cos\theta$. Its part orthogonal to the input suggests an order-$q$ correction of the output mode. That correction falls off more slowly than $f_0$, so even a small coefficient can affect the tail.

These observations motivate the next sections, but we will verify the construction directly using (1). In particular we will change the angle law itself at order $q$ to control the last part of the pulse. There is also a free time scale correction denoted by $\beta$.

Two distinctions are helpful:

* The pulse test of Sections 7–13 used the field up to a stop, before the future atomic evolution. Its two components need not describe the atom at infinite time. They correspond to orthogonal residual states, whose distinction survives further isometries.
* A pair of pulses with the correct limiting shape need not attain the coefficient in (13). We will exhibit different coefficients at the same leading shape by changing $\beta$. An optimal leading shape alone cannot decide the finite-$N$ phase question.

The calculation next uses $\theta$ as a parameter along the designed curves. It agrees with the undamped rotation angle only in the limiting design.

\newpage

## 17. A pair of positive pulses

Fix a real number $\beta$. For small $q>0$ use $0\le\theta<H$, $S=\sin\theta$, $C=\cos\theta$ and parameters $c,\alpha$ close to $c_0=2/H,\alpha_0=1/2$. Define
$$
 \begin{aligned}
 f&=c C^2,\qquad k=SC-\alpha f,\qquad d=k C^2+SC/2,\\
 F&=f+q(d-\beta f),\qquad ds=d\theta/F,\quad s(0)=0 .
 \end{aligned}
 \tag{14}
$$
Here $F$ denotes a speed, not a physical mode. It is comparable to $C(C+q)$ uniformly: use
$$
 F=c C^2(1-q\beta-q\alpha C^2)+qSC(C^2+1/2).
$$
Thus the interval in $s$ is the entire positive half-line. Choose the parameters by
$$
 \int f^2\,ds=1,\qquad \int fk\,ds=0 .
$$
These conditions are addressed in Section 18. With $K=\int k^2\,ds$, set
$$
 z=(1+q^2 K)^{-1/2},\qquad h=z(f+qk).
$$
Then $h$ is normalized, positive and has inner product $z$ with $f$. We have $K=O(1)$ since $k=O(C)$. The integrals of $f$ and $q|k|$ in time are bounded uniformly, by direct comparison in the angle variable.

At positive $q$ the tail is regularized by the term $qSC/2$ in (14). The order-$q$ change in the two modes is used for different purposes: the angle law controls the residual excitation, and the change from $f$ to $h$ captures the leading change of shape of the emitted light.

\newpage

## 18. Exact normalization

Equivalently solve
$$
 \int_0^H \frac{f^2}{F}\,d\theta=1,\qquad
 \int_0^H \frac{fSC}{F}\,d\theta=\alpha.
$$
At $q=0$ the left sides are $cH/2$ and $1/2$. Subtracting the right sides gives invertible parameter Jacobian $\operatorname{diag}(H/2,-1)$ there. These two functions are continuously differentiable up to $q=0$ from the right. Indeed $\partial_q F=O(C)$, $\partial_c F,\partial_\alpha F=O(C^2)$ and $F\gtrsim C^2$; even the $q$-derivatives of the two fractions are bounded. Use dominated convergence. The implicit function theorem now gives a branch for small positive $q$ (extend each function to negative arguments by twice its value at zero minus its reflection).

Primes on parameters at zero denote right derivatives. Differentiating gives
$$
 \frac{c'_0}{c_0}=\frac18-\beta,\qquad
 \alpha'_0=\frac18-\frac{3H^2}{16}+\frac{\beta}{2}.
$$
For the first derivative use $\int d\,d\theta=1/8$ at zero, from $\int SC^3=1/4$, $\int C^4=3H/8$. For the second, integrate $-SC(d/f-\beta)$ at zero, using $\int S^2 C^2=H/8$.

We only need continuity of $K$. Its limiting value is
$$
 K_0=1/c_0^2-1/4=(H^2-1)/4
$$
by integrating $k^2/f$ at zero. This follows also from $k=SC-\alpha f$ and the two normalizations. No second derivative of $c$ or $\alpha$ is needed.

\newpage

## 19. Extracting the photon-number correction

Use an auxiliary variable $x$ and write
$$
 A'=-qA/2-xf B,\qquad B'=(f+qk)A,\qquad
 (A,B)(0)=(1,0)
$$
in scaled time. Put $G_q(x)=B(\infty)$. Relative to (1), replacing $h$ by $h/z$ removes one $z$ for each emission. Thus
$$
 A_N=z^N\left[G_q(1)-q\,\mathcal L G_q
              +q^2\mathcal R G_q+O(q^3)\right],
 \tag{15}
$$
where derivatives are at $x=1$ and
$$
 \mathcal L G=G'+G''/2,\qquad
 \mathcal R G=G''+5G'''/6+G^{(4)}/8 .
$$
Indeed on $x^p$ these operators give $\sum_{j=1}^p j$ and $\sum_{1\le i<j\le p}ij$. For $p<N$, the product in (1) differs from this quadratic truncation by at most $q^3(\sum j)^3$, for example by the first three inclusion-exclusion bounds for independent events of probabilities $jq$. For $p\ge N$ the omitted coefficient weight is zero and the same error estimate with a fixed larger constant follows from $q\sum j\ge1$.

All these sums are uniform after weighting by the absolute Taylor coefficients. The ordered expansion for $G_q$ is bounded absolutely on every fixed complex disk using the integrated off-diagonal norms from Section 17 and diagonal decay bounded by one. In particular the coefficient sums with any fixed polynomial weight are bounded. At $q=0$ the rotation gives
$$
 G_0(x)=\sin(H\sqrt x)/\sqrt x .
$$
We next justify the expansion needed under $\mathcal L$ and the extra order needed at $x=1$.

\newpage

## 20. Endpoint cancellation in the transfer matrix

Let $Y_q=(A,B)^{\mathsf T}$, now as a function of angle. Put $r=\sqrt x$, $u=H-\theta$ and
$$
 J_x=\begin{pmatrix}0&-x\\1&0\end{pmatrix},
 \quad M_x=\begin{pmatrix}-1/2&xd\\k-d&0\end{pmatrix},
 \quad M_x^\beta=M_x-\beta f J_x .
$$
The angular equation is
$$
 \frac{dY_q}{d\theta}=(J_x+qM_x^\beta/F)Y_q .
$$
The full perturbation is not integrable in norm at the endpoint. Instead take the last row of the unperturbed propagator,
$$
 L_x(u)=(\sin(ru)/r,\cos(ru)).
$$
Integration of the derivative of $L_x(u)Y_q$ gives
$$
 G_q(x)-G_0(x)=q\int_0^H L_x(u)M_x^\beta Y_q(\theta)\,\frac{d\theta}{F}.
 \tag{16}
$$
In fact $L_x M_x^\beta=O(C^2)$ uniformly on compact $x$ disks. In the first entry $-u/2$ cancels the leading term of $k-d=u/2+O(u^2)$; in the second, $d=O(u)$ multiplies a sine factor of order $u$. The $\beta$ term is already $O(C^2)$.

The full $Y_q$ is bounded by the time-domain series of Section 19, and converges to $Y_0=(\cos(r\theta),\sin(r\theta)/r)^{\mathsf T}$ on every compact subinterval before $H$. Thus (16) is justified by truncating the endpoint and passing to the limit. Dominated convergence yields $G_q=G_0+qG_{[1]}+o(q)$, locally uniformly, with $G_{[1]}$ the integral at $q=0$. Cauchy's formula allows differentiation in $x$.

\newpage

## 21. Evaluating the first correction

We claim
$$
 G_{[1]}(x)=-G_0(x)/4+H(\beta-1/2)\cos(rH) .
 \tag{17}
$$
The $-\beta f J_x$ term in (16) contributes $\beta H\cos(rH)$. For the rest use $C=\sin u$, $S=\cos u$, $f=c_0 C^2$ and $k=SC-f/2$. The integrand is
$$
 \frac{(-\sin(ru)/(2r)+k\cos(ru))\cos(r\theta)
        -d\cos(rH)}{f}.
$$
The terms from $-f/2$ in $k$ integrate to
$$
 -\tfrac12\int_0^H
  [\cos(ru)\cos(r(H-u))- \sin^2 u\cos(rH)]\,du
 =-G_0(x)/4 .
$$
For the remaining terms, temporarily remove the factor $1/c_0$. Integrate
$$
 \frac{(\cot u)'}{2r}\sin(ru)\cos(r(H-u))
$$
by parts. The boundary term is $-\cos(rH)/2$ and the interior term is $-\cot u\cos(r(2u-H))/2$ in the integrand. Combine it with
$$
 \cot u\,[\cos(ru)\cos(r(H-u))-\cos(rH)/2].
$$
The two terms cancel by the product identity. Do this first with a common lower cutoff to avoid separating divergent integrals. The last term $-SC\cos(rH)$ integrates to $-\cos(rH)/2$. Thus the remaining total is $-\cos(rH)/c_0$, proving (17).

In particular $G_{[1]}(1)=-1/4$. Knowing this first correction alone is not sufficient for (15): the undifferentiated term $G_q(1)$ requires a second-order estimate.

\newpage

## 22. A rotating frame at unit argument

At $x=1$ resolve the column $Y_q$ along $(C,S)$ and $(-S,C)$, writing the coordinates as $l,v$. Direct multiplication gives
$$
 \begin{aligned}
 l'&=(q/F)[R l+(D_1-\beta f)v],\\
 v'&=(q/F)[\beta f l+(-1/2-R)v],\\
 R&=-C^2/2+kSC,\qquad
 D_1=SC+k(C^2-S^2).
 \end{aligned}
$$
Here the independent variable is $\theta$. The lower-left entry of the rotated $M_1$ vanishes because $d=kC^2+SC/2$. Also
$$
 D_1=2SC^3-\alpha f(C^2-S^2).
$$
Hence $R/F,D_1/F,f/F$ are uniformly bounded.

We have $l(0)=1,v(0)=0$ and $G_q(1)=l(H)$ by the endpoint limit. In the second equation the homogeneous propagator forward has modulus bounded by $\exp(q\int|R|/F)$, since $-1/2$ is dissipative. Variation of constants and the uniform bounds on $Y_q$ give $v=O(q)$ on the whole interval. The first equation then gives $l=1+O(q)$. On every fixed interior subinterval,
$$
 v(\theta)/q\to\beta\theta,
$$
by the second equation. No assertion of uniform convergence of this ratio at the far endpoint is needed.

Set $D_q=\int_0^H R\,d\theta/F$. Integrating the first equation with its scalar integrating factor and using dominated convergence yields
$$
 G_q(1)=e^{qD_q}
   +q^2\beta\int_0^H\theta\,[(D_1/f)_0-\beta]\,d\theta
   +o(q^2),
$$
where subscript zero evaluates parameters at $q=0$.

\newpage

## 23. Combining the normalization with the evolution

First,
$$
 \int_0^H \theta (D_1/f)_0\,d\theta
 =\int_0^H\theta [2SC/c_0-(C^2-S^2)/2]\,d\theta
 =\frac{H^2+1}{4}.
$$
The exponential term in Section 22 must be combined with $z^N$. Since $K$ stays bounded,
$$
 z^N e^{qD_q}
 =\exp\{q(D_q-K/2)+O(q^3)\}.
$$
Use the two normalizations and $k=SC-\alpha f$ to obtain an exact identity:
$$
 \begin{aligned}
 D_q-K/2
 &=\tfrac12\int[-C^2+2kSC-k^2]\,ds\\
 &=-\tfrac12\int[C^4+\alpha^2 f^2]\,ds
 =-\tfrac12(c^{-2}+\alpha^2).
 \end{aligned}
$$
In particular this combination has a right derivative even though tail terms before cancellation may be less regular. Put $A_0=-(H^2+1)/8$. By Section 18,
$$
 D_q-K/2=A_0+q\left(\frac{H^2}{8}-\frac1{16}
                       -\beta\frac{H^2+1}{4}\right)+o(q).
$$
Combining with Section 22 cancels the linear term in $\beta$:
$$
 z^N G_q(1)=1+qA_0+
 q^2\left(\frac{H^2}{8}-\frac1{16}
       +\frac{A_0^2}{2}-\frac{\beta^2 H^2}{2}\right)+o(q^2).
$$
The falling factorials in (15) still contribute at both orders. They are essential: ignoring them would leave a spurious order-$q$ loss.

\newpage

## 24. Matching the two-photon lower estimate

From (17) and the unperturbed sine,
$$
 \begin{aligned}
 \mathcal L G_0&=A_0,\\
 \mathcal L G_{[1]}&=-3H^2\beta/8+7H^2/32+1/32,\\
 \mathcal R G_0&=(H^4+3H^2+1)/128.
 \end{aligned}
$$
These evaluations use $\cos H=0,\sin H=1$ after differentiating. See also **coefficients.py**. The last two terms in (15), including the normalization, contribute
$$
 -q A_0+q^2[-\mathcal L G_{[1]}+(K_0/2)A_0+\mathcal R G_0]+o(q^2)
$$
to the amplitude. The linear term cancels Section 23. All quantities are real here. Adding, squaring the amplitude and subtracting from one gives
$$
 1-|A_N|^2=q^2\left[
    \frac18-\frac{H^2}{32}+H^2(\beta-3/8)^2
                  \right]+o(q^2) .
 \tag{18}
$$
Thus $\beta=3/8$ gives precisely the lower coefficient of (13). Since the constructed modes are both real and admissible, while the lower estimate on loss allowed complex modes, this proves the limit in (2).

The two derivations are quite different. The lower bound uses a projected second factorial moment on a prefix and takes its area up to $H$ only after the limit in photon number. The upper bound uses a full-pulse coefficient with a tail that depends on photon number. It also explains why at finite $N$ the two modes should not simply be identified in an attempt to test the phase question.

\newpage

## 25. Numerical checks of the construction

The script **pulse.py** solves the normalization equations and then integrates the coefficient equations directly, without the expansion in (15). It uses $\sin\theta=\tanh t$ to resolve the endpoint, so $d\theta/dt=C$. The equations are triangular: the excited coefficient at order $p$ is driven by the ground coefficient at order $p-1$. The finite sum uses the product weights of (1), with $z^N$ removed before propagation as in Section 19.

Illustrative values of $N^2(1-|A_N|^2)$, rounded:
$$
 \begin{array}{r|rr}
 N&\beta=0&\beta=3/8\\ \hline
 2&0.132313&0.062435\\
 5&0.214425&0.051394\\
 10&0.271334&0.048902\\
 30&0.335250&0.047898\\
 100&0.371017&0.047822\\
 300&0.385161&0.047858\\
 1000&0.391392&0.047881\\ \hline
 \text{limit}&0.394872&0.047894
 \end{array}
$$
The finite rows are floating-point diagnostics, not certified bounds. The code compares two angular cutoffs and coefficient counts for the adjusted family. In particular monotone approach to the displayed limit is not being assumed.

As independent checks, **pairs.py** uses a quadrature split at equal ordered times for both residual components; **coefficients.py** checks the squared conditional mean identity, the falling factorial correction and the final square completion. The scripts reject the comparisons with only one residual component or with the time correction omitted. They do not optimize over the two function spaces.

The following sections give a finite-$N$ reduction for the smallest case, resolution criteria and sources.

\newpage

## 26. Eliminating the incident photon at N = 2

Use lifetime units as in Section 5 and set
$$
 U(r)=\int_0^r \overline{H_o(t)}e^{-t/2}\,dt,\qquad T=U(\infty).
$$
For just one incident photon (1) reduces to
$$
 A_2=\sqrt2\int_0^\infty F(r)
 \left[T\overline{H_o(r)}-e^{r/2}U(r)(T-U(r))\right]\,dr .
$$
The second term follows by placing the absorption at $r$ and integrating the earlier and later emission independently. These factors do not require the output to equal the drive. For each choice of $H_o$, the supremum of $|A_2|^2$ over $F$ is twice the squared norm of the bracket, by Cauchy–Schwarz with a conjugated maximizing input. The same applies over the reals for real $H_o$.

Equivalently put $y=T-U$. The optimization is over locally absolutely continuous $y$ with $y(\infty)=0$, $T=y(0)$ and $\int e^r|y'|^2\,dr=1$. Then
$$
 P_2^{\mathbb K}=2\sup_y\int_0^\infty
    e^r|-T(y'+y)+y^2|^2\,dr .
 \tag{19}
$$
Indeed $\overline{H_o}=-e^{r/2}y'$. Moreover $e^{r/2}y$ is in $L^2$ by the integrable one-sided convolution kernel $e^{-t/2}$, and $y$ is bounded by Cauchy–Schwarz. Hence all terms are well defined.

This removes an entire function from the two-photon comparison. Even here, taking absolute values in the integrand before optimizing is delicate: doing so separately on the two paths loses their interference, and removing the phase of $y$ also changes the norm constraint.

\newpage

## 27. Checking an answer

For a positive answer it suffices to bound every complex amplitude by the supremum over real pairs at the same $N$. A construction producing a sequence of real competitors is enough. A negative answer needs a complex witness or a limiting family and a rigorous strictly smaller upper bound for all real inputs and outputs at that $N$. Neither separate lower estimates nor success in two restricted variational families decide a strict advantage.

Formula (1) is finite and handles zero overlap without division. For step pulses on a finite interval, one can propagate the polynomial coefficients by triangular matrix exponentials and bound truncation with interval arithmetic. The norm estimate in Section 4 controls replacing a proposed pulse by a step function. To certify a global upper bound via discretization one would still need uniform control of the discarded shapes and tails. Formula (19) gives a separate variational approach at $N=2$.

The comparison permits independent constant phases of input and output. Rotating both by general time-dependent phases does not obviously keep (1) fixed: absorption and emission occur at distinct times. Conjugating both pulses only conjugates the amplitude. An extremizer and its conjugate, even if known to exist, would not in themselves imply a real extremizer.

There is no loss to other channels, no time-dependent control of the emitter, no extra photon in another incoming field and no conditional measurement to improve the output state. The selected target is a Fock state of the freely traveling pulse. A theory allowing additional operations or distinguishing photons by their history would require a separate comparison.

All accompanying results concern this ideal model. They are submitted for review. The finite phase comparison remains the proposed open question.

\newpage

## 28. Related work and status

[1] Kevin A. Fischer, [Exact calculation of stimulated emission driven by pulsed light](https://doi.org/10.1364/OSAC.1.000772), [author version](https://arxiv.org/abs/1806.04862v2), especially Eqs. (9)–(11) and Appendix A. This gives the alternating histories for stimulation into the incident mode, considers exponential pulses and discusses projecting on a different mode. Section 4 gives our normalization for independent modes.

[2] Haoyuan Luo, Parth S. Shah, Frank Yang, Mohammad Mirhosseini and Sahand Mahmoodian, [Dynamic stimulated emission for deterministic addition and subtraction of propagating photons](https://arxiv.org/abs/2512.09711v2), Sections II C–F. Their time-dependent coupling designs allow the output shape to differ. They report very high fidelities and investigate the relation to single-mode exchange. Our question compares two suprema over temporal envelopes at constant coupling.

[3] Mads M. Lund et al., [Subtraction and Addition of Propagating Photons by Two-Level Emitters](https://doi.org/10.1103/PhysRevLett.133.103601), [preprint](https://arxiv.org/abs/2404.12328v2), Fig. 5 and discussion. The extra excitation in that addition protocol is supplied in another optical mode. Its fitted scaling concerns different initial data.

[4] Eden Rephaeli and Shanhui Fan, [Stimulated Emission from a Single Excited Atom in a Waveguide](https://doi.org/10.1103/PhysRevLett.108.143602), [preprint](https://arxiv.org/abs/1204.4668). In particular, emission in a direction need not mean occupation of a specified temporal mode.

We found no statement or determination of the real versus complex comparison in the searches checked through 27 December 2026. We propose it as a new question, without a claim of exhaustive priority. The asymptotic comparison here does not decide equality at any specified finite $N$.


\newpage

## 29. Appendix: an exact finite verifier

In lifetime units put $v=e^{-r}$ and take unnormalized modes $\sqrt v\,P(v),\sqrt v\,Q(v)$ with nonzero Gaussian rational polynomials and $P(0)=0$. Their squared norms are $d=\int_0^1|P|^2$ and $e=\int_0^1|Q|^2$. These families are dense: multiplication by $\sqrt v$ is an isometry from ordinary $L^2(0,1)$, and polynomials divisible by $v$ approximate functions supported away from zero by polynomial approximation after division. Such functions are dense.

In (1) before normalization set $a=\sqrt v\sum x^j A_j(v)$ and $b=\sqrt N\sum x^j B_j(v)$. The two equations give
$$
 A_0=1,\quad B_j(v)=\int_v^1\bar Q A_j,\quad
 A_{j+1}(v)=N\int_1^v (P(w)/w) B_j(w)\,dw .
$$
Thus **fidelity.py** uses only polynomial arithmetic. Use $\sqrt N B_j(0)$ as the coefficient in (1), $z=\int_0^1\bar QP$, and divide the resulting squared modulus by $d^{N-1}e^N$.

At $N=2$ take
$$
 \begin{aligned}
 Q={}&1000+2550v+2377v^2+2287v^3\\
     &+1134v^4-655v^5-2626v^6 .
 \end{aligned}
$$
By Section 26 put $Y(v)=\int_0^v\bar Q$, $T=Y(1)$, $P=\overline{T\bar Q-Y(T-Y)/v}$. The constant term cancels. Direct evaluation and (19) both give
$$
 \frac{47742758341640670156872436743}{47907034792293775715455511946}
 >0.99657 .
$$
This is a real benchmark, not an upper bound. The code also tests the complex reduction and a zero-overlap example.
