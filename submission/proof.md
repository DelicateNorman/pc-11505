---
title: "Physical gaps at prescribed indices in critical directed activated random walk"
author: "Xinglang Zhang and Zhiqing Cui"
date: "26 December 2026"
geometry: margin=23mm
fontsize: 11pt
---

# Results

In [PC-11505](https://openrsi.foundation/openrsi-physics/commons/p/PC-011505/) the initial counts are independent Poisson variables of mean $p=\lambda/(1+\lambda)$, $0<\lambda<\infty$. All particles are initially active. Each active particle jumps right at rate one. A lone active particle falls asleep at rate $\lambda$, and an arrival immediately wakes a sleeper. Write $J(t)$ for the number of jumps from $-1$ to zero in physical time $[0,t]$, $T_i=\inf\{t:J(t)\ge i\}$, $T_0=0$, and $G_i=T_i-T_{i-1}$.

**Theorem.** There is a finite $C$ and, for each $a>0$, a constant $c_a>0$ such that
$$
 \begin{aligned}
 \mathbb P(G_i>t)&\le C t^{-1/2} &&(i\ge1,\ t\ge1),\\
 \mathbb P(G_i>t)&\ge c_a t^{-1/2} &&(i\ge1,\ t\ge\max(1,a i^2)).
 \end{aligned}                                                     \tag{1}
$$
Constants may depend on $p$. In particular:

* $\{G_i:i\ge1\}$ is tight. For each $i$, $\mathbb E G_i^q$ is finite exactly for $0<q<1/2$ among positive orders, and these finite moments are bounded uniformly in $i$.
* For each fixed $a>0$, $\mathbb P(G_i>a i^2)=\Theta_a(1/i)$ as $i\to\infty$. Thus $G_i/i^2\to0$ in probability, even though a macroscopic gap has a quantified rare-event probability at **each prescribed index**.
* Almost surely the gaps come arbitrarily close to zero, yet $\limsup_i G_i/i^2=\infty$ and $\limsup_i\log G_i/\log i=2$.
* If $H_t(x)=\mathbb P(J((1+x)t)=J(t))$, then for $x\ge1$,
$$
 \frac{c}{\sqrt{1+x}}\le\liminf_{t\to\infty}H_t(x)
 \le\limsup_{t\to\infty}H_t(x)\le\frac{C}{\sqrt{1+x}}.                \tag{2}
$$

F.-Y. Kuang [4] obtained nontrivial upper and lower ageing bounds for each fixed $x$, with an explicit lower bound of the order on the left of (2), and results on arrival epochs and maxima of gaps. Our main result is the single-index estimate (1). We also obtain the matching decay order on the right of (2). This is a partial answer. We do not identify a limiting law for $G_i$ on unscaled time or prove convergence of $H_t(x)$ for fixed $x$.

The distinction between physical time and the sequential stabilization in Cabezas and Rolla [2] is essential. We use their spatial stacks and backward paths, and compare with real time as in [4]. An extra comparison starts specifically at the random epoch $T_{i-1}$. At that epoch the spatial stacks have already been partially used. The **range** of their original composition allows us to work without any assertion about the law of the environment seen at that epoch.

# Stacks and clocks

We include the comparisons needed in the proof. Particles reaching zero are removed, which has no effect on arrivals. At every site use an independent stack of instructions, each a sleep attempt with probability $p$ and a jump otherwise. Sleep attempts at sites containing at least two particles have no effect. Independent clocks at levels $1,2,\ldots$ each run at rate $1+\lambda$. On a ring at level $k$, consume the next stack instruction if at least $k$ active particles are present. These are the specified rates.

**Monotonicity.** Compare evolutions on a finite interval with the same stacks and clocks. Increasing initial active counts or increasing cumulative input at the left boundary at every time increases instruction counts weakly at all sites and times. The same holds with common initial sleepers, if present, away from the changes in active counts. At a potential first overtaking the local instruction counts agree and the larger process has at least as much input. Its mass is at least as large because the same jumps have been consumed. A strict increase in mass cannot reduce the active count. At equal mass the only ambiguity would be a singleton. With a used stack it is asleep exactly when the last used instruction is a sleep attempt, since later inputs after a sleep would give at least two particles. With an unused stack the initial state and total arrivals decide sleep. Thus the shorter process cannot take the next instruction alone. Jump counts are also ordered, being prefix counts of jump instructions.

Let $J_m$ count arrivals when starting on just the last $m$ sites $[-m,-1]$ with no external input. A common-stack comparison gives
$$
 0\le \mathbb E[J(t)-J_m(t)]\le\frac{2^m p t^{m+1}}{(m+1)!}.           \tag{3}
$$
To prove this first compare to any longer finite interval. In a single finite system the expected number of departures at each edge by $t$ is at most $pt$. Indeed for its mean $u$ and the preceding mean $v$, $u'\le p+v-u$ by conservation and the jump intensity. Induct from the left. At any shared site let $A$ be the difference in cumulative arrivals and $D$ the difference in cumulative departures, both nonnegative. The instantaneous active-count difference is at most $2A$. For $A\ge1$ it is at most $A-D+1$. For $A=0$ the larger process has no more mass. The only possible positive difference would be two singletons, the smaller process asleep and the larger awake. Then $D=0$. The larger stack prefix contains the same number of jumps and at least the instructions through the smaller process's effective final sleep. At that sleep instruction it could have had at most one particle, by its total input so far and the common number of jumps. With equal final mass and no further jump it is still asleep. Initially all particles were awake here. Thus $(\mathbb E D)'\le2\mathbb E A$. Iteration from the left proves (3).

For clarity the common-stack finite systems give the infinite evolution locally. On each edge and bounded time interval jump counts increase with the initial interval and have bounded expectation. The instruction counts have expectation $(1+\lambda)$ times the corresponding jump mean by their intensities. They too increase and stay finite almost surely. At any fixed site only finitely many levels can ring effectively, since incoming mass is bounded by the limiting number of arrivals and the initial count. Consequently the local paths eventually agree on each bounded time interval, by monotonicity at the finitely many candidate times. This gives the directed physical process and (3). In particular the right side of (3) is exponentially small in $m$ for $m\ge8t$ and $t\ge1$.

**Stabilization.** For a finite path of $n$ sites with no further external input and $M$ initially active particles, even with sleepers at other sites, the probability of any activity after time $t$ is at most
$$
 M 4^n e^{-t/2}.                                                     \tag{4}
$$
Here is a direct rate proof including initial sleepers. At site $j$ from the left write $a_j(s)$ for the expected active count. A local jump reduces the count by one and a successful sleep does likewise. Each arrival increases the count by at most two. Thus
$$
 a_j'\le-a_j+2a_{j-1},\qquad a_0=0.
$$
Variation of constants and $\int_0^t e^{-(t-s)/2}ds\le2$ give $\sup_{s\le t}e^{s/2}a_j(s)\le a_j(0)+4\sup_{s\le t}e^{s/2}a_{j-1}(s)$. Summing the resulting geometric bounds over the sites gives $\sum_j a_j(t)\le M4^n e^{-t/2}$. Zero activity is absorbing, which proves (4). In particular stabilization is finite.

For a site starting with no sleepers and total input $u>0$, including initial particles, the eventual output equals $u-B(u)$, with $B(u)$ the indicator of a sleep instruction immediately after the first $u-1$ jumps (the very first instruction for $u=1$). This is because at least $u-1$ jumps are mandatory, and the final singleton after these jumps uses that next instruction. For $u=0$ the output is zero. At each site the $B(u)$ are independent Bernoulli variables of mean $p$ by the successive independent runs before jumps. The nondecreasing output map is independent of input timing. Let $F_n(l)$ be the composition through the last $n$ sites, first adding the local initial count at each step, when $l$ extra particles enter from the left. Put $Q_n=F_n(0)$. Almost surely $J_n(t)\le Q_n$ and
$$
 \mathbb P(J_n(t)\ne Q_n)\le pn4^n e^{-t/2}.                        \tag{5}
$$

# Backward thresholds

At a single site, output at least $k\ge1$ requires and is equivalent to total input at least $k+B(k)$. Read sites from right to left. Start a threshold at $k$ and as long as it is positive replace its level $b$ by
$$
 b+B(b)-\eta ,
$$
where $\eta$ is that site's initial count. Kill it at the first nonpositive value. Thus
$$
 Q_n\ge k\ \Longleftrightarrow\ \text{threshold }k\text{ dies by step }n.   \tag{6}
$$
More generally, if it survives $n$ steps its final positive value is the smallest $l$ with $F_n(l)\ge k$. A killed threshold has minimum input zero. These are the integer versions of the backward paths in [2, Section 6]. The single walk increment $Y=B-\eta$ has mean zero, variance $\sigma^2=p(2-p)>0$, upward jumps at most one and all moments finite. Different positive thresholds use independent Bernoulli variables until they meet, with the same Poisson subtraction. Once they meet they agree. They preserve order.

For a walk from integer $k\ge1$ with killing time $\tau$, there are positive constants such that
$$
 c\min(1,k/\sqrt n)\le\mathbb P_k(\tau>n)
           \le C\min(1,k/\sqrt n)\qquad(n\ge1).                        \tag{7}
$$
Here are details. Stop on exiting $(0,L)$ with $L$ an integer comparable to $\sqrt n$, large enough that $n\sigma^2/L^2\le1/4$. For $k<L$ the exit time $\xi$ has a geometric tail on a fixed interval, since consecutive $+1$ steps have positive probability. There is no upper overshoot. The lower overshoot has uniformly bounded first and second conditional moments because $\mathbb P(\eta\ge m+r\mid\eta\ge m)\le p^r/r!$ for nonnegative integers $m,r$, by the Poisson mass ratios. Optional stopping of the walk and its square minus $\sigma^2$ times time gives
$$
 k/L\le\mathbb P(\text{upper exit})\le(k+C)/L,\qquad
 \sigma^2\mathbb E\xi\le L(k+C)+C.
$$
One can first stop at a deterministic cutoff and pass to the limit by the bounded interior values and the integrable exit square. The upper bound in (7) follows by Markov’s inequality after including $\{\xi>n\}$. For the lower bound, following an upper exit there is probability at least $3/4$ of survival for another $n$ steps by the martingale maximal inequality. This also handles $k\ge L$. This proves (7), and in particular all the physical arrival epochs are finite almost surely by (5), (6) and monotonicity.

# Uniform upper bound at an arrival epoch

The key range estimate is
$$
 \sup_{k\ge1}\mathbb P(k-1\in F_n(\mathbb Z_{\ge0}))\le C/\sqrt n.    \tag{8}
$$
For $k=1$ this follows from (7). For $k\ge2$ use the two thresholds starting at $k-1,k$. The target $k-1$ is in the range exactly when their required inputs at step $n$ are different. While positive and distinct, their difference starts at one and takes symmetric lazy steps of variance $2p(1-p)$. Stop it at the first meeting or the first killing of the lower path, **keeping the raw values before clamping nonpositive levels to zero** for this last step. The stopped difference is a nonnegative martingale since the common Poisson term cancels. Its mean at bounded times is one.

If neither event has occurred by $m=\lfloor n/2\rfloor$, a symmetric lazy walk from one has avoided zero through $m$. This costs at most $C/\sqrt n$ by the same exit proof as (7), or by reflection. Meeting before killing rules out different final thresholds. If the lower path dies by step $m$ before meeting and the upper one remains positive, the surviving height is at most the raw difference at stopping. By (7), the conditional probability it survives the remaining steps is at most $C$ times that difference divided by $\sqrt n$. Optional stopping at the event time capped at $m$ gives the same bound $C/\sqrt n$ after averaging. Adjusting the constant for $n=1$ proves (8).

Now stop physical time at $T_{i-1}$. Block all future external arrivals to $[-n,-1]$ and let these sites stabilize on their remaining stacks. The total output including the already counted $i-1$ is $F_n(l)$ for the number $l$ of external arrivals up to the stop. This follows site by site from the timing-independent map on the **original** stacks. In particular, outside the event in (8) for $k=i$, at least one further output must occur in this blocked evolution.

To bound its time uniformly, also cap each active count at $n+1$ at the stop, keeping sleepers untouched. If any cap is applied the capped evolution has a further output for sure, because $n$ sites can retain at most $n$ particles. If no cap applies the previous implication still holds. In both cases the capped evolution is dominated in cumulative output by the true continuation by monotonicity. Conditionally on the history at the stop, its probability of activity after an additional time $t$ is at most $n(n+1)4^n e^{-t/2}$ by (4). Indeed the unread stack tails are fresh, as are the future clock increments. This can be seen by sampling instructions only on use. We do **not** condition this estimate on the range event. The union bound now gives
$$
 \mathbb P(G_i>t)\le C/\sqrt n+n(n+1)4^n e^{-t/2}.
$$
Choosing $n=\lfloor t/8\rfloor$ for $t\ge8$ proves the first part of (1).

# A plateau at a prescribed height

For fixed $A<\infty$ and $m\ge n\ge1$ we claim
$$
 \mathbb P(Q_n=Q_m=k-1)\ge c_A/\sqrt m
                 \quad (1\le k\le A\sqrt n).                         \tag{9}
$$
By (6), it suffices to kill the lower threshold $k-1$ by step $n$ and keep the upper threshold $k$ alive through step $m$. We give details of the small initial separation, since weak convergence of rescaled flows alone would not control a specified integer height.

For all sufficiently large $k$, we first produce, at time $N=\lfloor\delta k^2\rfloor$, two surviving distinct heights with center in $[3k/4,5k/4]$ and separation in $[b k,k/2]$, at cost at least $c/k$. Here $\delta>0$ is small depending on $A,p$, and $b>0$ may also depend on $\delta$. Choose $\delta$ with $2N\le n$. Before stopping use two independent Bernoulli variables per step and the common Poisson subtraction, temporarily continuing these random increments without stopping. Reveal the sums of the Bernoulli pairs and the Poisson variables through $N$. This determines the center path and the number $L$ of steps where the two Bernoulli variables differ. With probability at least $1/2$, the center stays in $[3k/4,5k/4]$ throughout and
$$
 p(1-p)N\le L\le 3p(1-p)N .
$$
Indeed the centered increments have fixed finite variance, so the maximal inequality makes the probability of a center deviation at least $k/4-1/2$ small for sufficiently small $\delta$, and the step count concentrates by the law of large numbers.

Conditionally, the nonzero difference steps are still independent fair signs. Write $W$ for the resulting simple symmetric walk started at one. For all large $L$,
$$
 \mathbb P\big(\min_{s\le L} W_s>0,\ \sqrt L\le W_L\le 2\sqrt L\big)
                   \ge c_0/\sqrt L .
$$
By reflection the probability at a positive integer endpoint $j$ with survival is $\mathbb P_0(W_L=j-1)-\mathbb P_0(W_L=j+1)$, using subscript zero for a start at zero. Summing over the interval with the allowed parity telescopes, and Stirling's formula gives the stated positive lower bound. The probability of ever reaching $\lceil k/2\rceil$ before zero is at most $2/k$. Since $L\le 3p(1-p)\delta k^2$, further decreasing $\delta$ makes this cost at most half the previous lower bound. Keeping the center condition, the two thresholds then stay positive and separate. The lower bound on $L$ gives a fixed $b>0$ as claimed.

For the next $N$ steps continue the independent-pair representation. With probability bounded below independently of large $k$, both increment sums divided by $k$ stay within $b/8$ of the paths $-2s$ and $0$ respectively, with time parameter $0\le s\le1$ running through these $N$ steps and with $b\le1/4$. This follows from the two-dimensional functional central limit theorem. The covariance matrix of one step has diagonal $p(2-p)$ and off-diagonal $p$, hence is positive definite at $0<p<1$. The limiting Brownian motion scaled by $\sqrt\delta$ gives positive mass to the indicated open tube about these linear paths. Equivalently use positive Gaussian increment densities on a fine fixed partition and the positive probabilities of small Brownian bridge fluctuations. The lower path must now die, the upper one stays above $k/2$, and they cannot meet before the killing. After killing, the upper path still uses the same independent fresh increments. By (7) its chance to survive from step $2N$ through $m$ is at least $c\min(1,k/\sqrt m)$. Multiplying by the $c/k$ cost gives (9), since $k\le A\sqrt m$.

For bounded $k\ge2$ one can take $\eta=k-1$ and both Bernoulli variables zero on the first step, leaving the upper path at one and killing the lower. For $k=1$ the lower threshold is already zero. Applying (7) completes (9) for all $k$.

Take $n=\lfloor t/8\rfloor$, $m=\lceil16t\rceil$. For large $t\ge a i^2$ the hypothesis of (9) holds at $k=i$ with $A$ depending only on $a$. Except on errors exponentially small in $t$ from (3) at $2t$ and (5) at $t$, we have
$$
 Q_n\le J(t)\le J(2t)\le Q_m .
$$
On the plateau of (9) this implies $T_{i-1}\le t$ and $T_i>2t$, proving the second part of (1) for large $t$. On bounded remaining times only finitely many indices occur. Each has positive probability of a gap exceeding the entire bounded range. For example take a larger deterministic interval $[s,2s]$ with $s$ in the already proved range for those indices. The moment assertions follow by tail integration.

# Long ageing windows

For $x\ge1$ take $n=\lfloor t/8\rfloor$ and $m=\lceil8(1+x)t\rceil$. By (3) and (5), each event $Q_n=Q_m=k-1$ forces no arrival in the indicated window except for the same two error events. Sum the disjoint events for $1\le k\le\sqrt n$ in (9), obtaining the lower bound of (2).

For the upper bound take $n=\lceil8t\rceil$, $m=\lfloor(1+x)t/8\rfloor$. For $x\ge128$ and large $t$ we have $m>n$. Now $J(t)\le Q_n$ and $J((1+x)t)\ge Q_m$ up to exponentially small errors. No arrivals require $Q_m=Q_n$. Let
$$
 L_n=\max\{l\ge0:F_n(l)=Q_n\}.
$$
The maximum is finite since at most $n$ particles are retained. We have $\mathbb E L_n\le C\sqrt n$. Indeed for a fixed input $l$, $F_n(l)$ has the law of a reflected walk from $l$ with increments $\eta-B$ and reflection by replacing any negative value with zero. At zero total input one may sample a dummy Bernoulli. Thus $F_n(l)$ stochastically dominates $l$ plus an ordinary centered walk at step $n$, and $Q_n$ has the law of the maximum of this walk up to $n$ by time reversal of the increments. The second-moment maximal inequality and Chebyshev give
$$
 \mathbb P(L_n\ge l)\le\mathbb P(Q_n\ge l/2)+\mathbb P(F_n(l)\le l/2)
                      \le C n/l^2\qquad(l\ge1).
$$
Summing with the bound one proves the assertion. The entering flow from the earlier $m-n$ sites is independent of $F_n$ with law $Q_{m-n}$. Using (6) and (7),
$$
 \mathbb P(Q_m=Q_n)=\mathbb E\big[\mathbb P(Q_{m-n}\le L_n\mid L_n)\big]
                \le C\mathbb E(1+L_n)/\sqrt{m-n},
$$
where the inner flow denotes an independent copy. This gives the upper bound in (2) for $x\ge128$. On $[1,128]$ enlarge the constant.

# Sample-path scales

We give two further consequences of these estimates:
$$
 \liminf_{i\to\infty}G_i=0,\qquad
 \limsup_{i\to\infty}G_i/i^2=\infty,\qquad
 \limsup_{i\to\infty}\frac{\log G_i}{\log i}=2
 \quad\text{almost surely}.                                         \tag{10}
$$

For short gaps apply (1) one edge upstream. Fatou's lemma gives probability at most $C/\sqrt M$ that eventually all incoming gaps to site $-1$ exceed $M$. Thus almost surely there is a finite integer $M$ for which infinitely many such gaps are at most $M$. Condition on this whole incoming stream, which is independent of the local randomness by directionality. For any $\delta>0$ choose infinitely many pairs of consecutive arrival times $a,b$ with $b-a\le M$ such that the intervals $[a,b+\delta]$ are disjoint. Give each arriving particle its own independent rate-one jump and rate-$\lambda$ potential sleep clocks while at this site. With probability at least
$$
 e^{-(1+\lambda)M}\big[e^{-\lambda\delta}(1-e^{-\delta})\big]^2
$$
the first makes no attempt of either kind up to the second arrival and both avoid sleep attempts and make a jump during the next $\delta$ time units. These sufficient events use independent clocks for the chosen particles, regardless of other occupants. Two jumps in that interval force a gap of at most $\delta$. Take a countable sequence $\delta\downarrow0$.

For long gaps write $J_z$ for the count on edge $(z,z+1)$. Fix an integer $R>2$. At times $t=2^l$, the lower-bound argument for (2) actually gives
$$
 \liminf_{l\to\infty}\mathbb P\{J_z(t)=J_z(Rt)\le\sqrt t\}>0,
$$
because we summed only over levels $k\le\sqrt{\lfloor t/8\rfloor}$. The event that these windows occur infinitely often therefore has positive probability at any one edge. The physical process on the full line is a translation-equivariant function of the independent site randomness, as seen from the local construction after (3), and so is ergodic under spatial shifts. By the spatial pointwise ergodic theorem, almost surely some edge $z<-1$ has infinitely many of these windows.

For each fixed such edge consider the $d=-1-z$ sites downstream through $-1$. At time $t$ run them with future external arrivals blocked, using the true remaining clocks and stacks. By (4) the probability of activity after $t$ additional time units in this auxiliary evolution is at most $C_d(1+t)e^{-t/2}$, since the current total population is bounded by the initial population of the interval plus $J_z(t)$ and $\mathbb E J_z(t)\le pt$. The bound is summable over dyadic times. On the quiet windows the actual and blocked evolutions coincide up to $Rt$. Therefore, almost surely for every fixed $z<-1$, all but finitely many of its successful windows imply no arrivals to zero during $[2t,Rt]$. This simultaneous countable conclusion permits using the random edge obtained above.

Moreover $J(2t)\le\sqrt t+M_z$ on these windows, where $M_z$ is the finite initial population of those $d$ sites. The covering gap has index $i=J(2t)+1$ and size at least $(R-2)t$. The indices tend to infinity because every arrival epoch is finite. It follows that the limsup of $G_i/i^2$ is at least $R-2$. Intersecting over integers $R$ proves the second assertion. Finally (1) gives $\sum_i\mathbb P(G_i>i^{2+\epsilon})<\infty$ for every $\epsilon>0$. Borel–Cantelli and the second assertion give the third.

# Sources

[1] R. Dickman, L. T. Rolla and V. Sidoravicius, [Activated Random Walkers: Facts, Conjectures and Challenges](https://arxiv.org/abs/0910.2725), Problem 8.

[2] M. Cabezas and L. T. Rolla, [Avalanches in Critical Activated Random Walks](https://arxiv.org/abs/2008.05783), Sections 3–6.

[3] M. Cabezas, L. T. Rolla and V. Sidoravicius, [Non-equilibrium Phase Transitions: Activated Random Walks at Criticality](https://arxiv.org/abs/1307.4450), Section on critical flow, including the particle-hole case.

[4] F.-Y. Kuang, [Two-sided bounds on physical-time ageing in directed ARW](https://github.com/OpenRSI-Foundation/physics-commons/issues/9135), [pinned argument](https://github.com/fykuang02/open-problem/blob/15ac31cabeabe1738db94836fb65fe7e0c8ed72c/problems/PC-11505/README.md).
