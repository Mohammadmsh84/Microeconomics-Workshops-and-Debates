# Microeconomics Workshop 03 — Game Theory & Strategic Interaction

A technical treatment of collective insurance, strategic investment, repeated cooperation, credibility, public-good provision and common-pool resources. This English portfolio edition follows all six questions in the Microeconomics minor workshop at Sharif University of Technology.

## 1. Collective insurance: threshold public good

Each player starts with 10 points. Paying 2 points contributes to common insurance. If at least $k=\lceil n/2\rceil$ of $n$ players contribute, the group is fully insured; otherwise a common shock removes 8 points with probability 1/2. Contributors pay their premium regardless of the outcome.

| Group outcome | Contribute | Do not contribute |
|---|---:|---:|
| Insurance activated | 8 | 10 |
| Not insured, no shock | 8 | 10 |
| Not insured, shock | 0 | 2 |

The recorded decision was **do not contribute**, with an anticipated participation rate of **45%** (including the decision-maker). The decision depends on the probability of being pivotal, i.e., exactly $k-1$ other players contributing. Expected incremental payoff from contributing under risk neutrality is

$$\Delta E=-2+4\Pr(N_{-i}=k-1).$$

Contribution is preferred when the pivotal probability exceeds 1/2; equality implies indifference. The 45% forecast alone does not identify this probability without a model of the distribution of other choices. When the pivotal event is unlikely, free-riding economizes on the premium while retaining potential insurance coverage. Concern for collective outcomes or risk aversion can alter the decision.

## 2. Strategic investment: exit or stay

Exiting yields 7 points with certainty. Let $m$ be the number remaining and $n$ the total number of participants. Conditional on staying, with $f=m/n>0$:

$$P(\text{failure})=\frac{f}{2},\qquad
\pi_{\text{success}}=\min(20,7+2/f).$$

$$E[\pi_{\text{stay}}]=(1-f/2)\min(20,7+2/f).$$

The recorded choice was **stay**, forecasting a 45% stay rate. At $f=0.45$, failure probability is 22.5%, success payoff is about 11.44, and expected payoff is about 8.87, exceeding the certain 7 points. This is an expected-payoff comparison, not a claim that staying is optimal for every risk preference.

![Expected investment payoff and exit option](figures/investment-payoff.svg)

*The curve shows the exercise's expected payoff for a stayer given the final stay share. The cap binds at $f\leq2/13$. The curves cross at approximately 62.6%; discrete participant counts and risk attitudes matter.*

If entry is crowded, remaining investors simultaneously face lower success payouts and higher failure probability. The simple threshold under risk neutrality follows from $E[\pi]=7$ in the uncapped segment, i.e., $3.5f^2+f-2=0$. In a finite player game the player's choice changes the share and should be accounted for.

## 3. The evolution of trust

The source activity used Nicky Case's *The Evolution of Trust*. Below the reported sandbox outcomes are summarized; they are example trajectories, not new independent experimental estimates. Under default payoff rules:

| Your action \ Opponent action | Cooperate | Defect |
|---|---:|---:|
| Cooperate | (2, 2) | (−1, 3) |
| Defect | (3, −1) | (0, 0) |

### 3.1 Can the success of a strategy create the conditions for failure?

The initial prediction favored Copycat (tit-for-tat); it won the initial tournament with 57 points. In the evolution exercise the population began with 15 Always Cooperate, 5 Always Defect, 5 Copycat. Every generation, five lowest-scoring players were removed and five top-scoring players reproduced.

| Generation | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Defectors, one round | 5 | 10 | 15 | 20 | 25 | 25 | 25 | 25 |
| Defectors, ten rounds | 5 | 10 | 15 | 19 | 14 | 9 | 4 | 0 |

![Defector population by generation](figures/defector-evolution.svg)

Copycat begins by cooperating. In the one-round contest there is no opportunity to respond, so defectors spread. With ten rounds, defectors initially benefit by exploiting unconditional cooperators, but their success destroys their source of profit. Against Copycat, Always Defect earns only 3 on the first round, then 0 in each subsequent round. Two Copycats earn 20 apiece. In the reported multi-round run the final population consisted entirely of Copycats. Random tie-breaking means intermediate counts are not unique.

### 3.2 Forgiveness, exploitation and noise

The second exercise began with 10 Always Defect, 5 Copycat, 5 Copykitten (responds after two consecutive defections), and 5 Grudger (permanently retaliates after the first defection). Ten rounds per encounter, five removals and reproductions per generation, 20 generations:

| Error rate | Always Defect | Copycat | Copykitten | Grudger |
|---:|---:|---:|---:|---:|
| 0% | 0 | 10 | 12 | 3 |
| 5% | 0 | 7 | 18 | 0 |
| 20% | 0 | 0 | 0 | 25 |

![Population composition under different error rates](figures/noise-composition.svg)

At zero noise, the surviving cooperative strategies tie against one another and composition may drift. At 5%, forgiveness can prevent chains of reciprocal punishment after isolated accidental defections. At 20%, intended actions are more difficult to infer and cooperative recovery becomes less frequent. The reported single run ended with Grudger dominance; of 30 reported repetitions at 20%, 19 ended entirely Grudger, one entirely Always Defect, and ten remained mixed at generation 20. These are finite-run frequencies, not universal equilibrium probabilities.

Forgiveness is advantageous when mistakes are plausible, future interaction is sufficiently valuable and exploitation is constrained. Alternating intentional defections and cooperation may exploit a two-consecutive-defection rule.

### 3.3 Does the game shape players?

In a class project, identical group grades can encourage delay and free-riding even among otherwise cooperative students. Making a fraction of the grade contingent on timely, verifiable contributions changes private incentives and reduces strategic uncertainty. A repeated relationship and visible commitments can sustain cooperation, contingent on fair evaluation of individual work. Institutions can shape the game without assuming people have fundamentally changed preferences.

### 3.4 Seven-round recorded prisoner's dilemma

| Round | Student action | AI action | Student payoff | AI payoff |
|---:|---|---|---:|---:|
| 1 | Defect | Cooperate | 3 | −1 |
| 2 | Defect | Defect | 0 | 0 |
| 3 | Defect | Cooperate | 3 | −1 |
| 4 | Defect | Defect | 0 | 0 |
| 5 | Defect | Defect | 0 | 0 |
| 6 | Defect | Defect | 0 | 0 |
| 7 | Defect | Defect | 0 | 0 |
| **Total** | | | **6** | **−2** |

The student used Always Defect in this interaction. The counterpart behaved like Copycat in rounds 4–7 but unexpectedly cooperated on round 3 after the student's round-2 defection; the observed move is preserved rather than corrected to the strategy's theoretical move. A single seven-round interaction does not establish behavior against other counterparties.

## 4. Credibility and commitment: a sequential deterrence model

The exercise uses hypothetical states A and B to examine noncredible threats. All payoffs are stylized utilities, not physical consequences or assessments of real-world systems.

| A's decision | B: respond (if challenged) | B: do not respond |
|---|---:|---:|
| Challenge | (−10, −10) | (3, −4) |
| No challenge | (0, 0) | (0, 0) |

There are two pure Nash equilibria: (Challenge, No response) and (No challenge, Respond). The latter uses an off-path threat: A prefers not to challenge if response is expected, and B obtains zero on the resulting path regardless of its contingent plan.

```mermaid
flowchart TD
    A{A decides} -->|No challenge| N["(0, 0)"]
    A -->|Challenge| B{B decides}
    B -->|Respond| R["(-10, -10)"]
    B -->|Do not respond| D["(3, -4)"]
```

Backward induction eliminates the noncredible threat. At the second-stage node B prefers −4 to −10; A anticipates this and prefers 3 to 0. The unique subgame-perfect pure equilibrium in the model is (Challenge, No response).

In the alternate theoretical version where the response is an exogenous certainty common to both players, the contingent decision does not exist; A then prefers zero to −10. This is an abstract explanation of why feasible strategy sets affect credibility, not a prescription for real-world conflict. In the related game of Chicken, each player prefers yielding to mutual collision when the other persists; the two asymmetric pure equilibria reflect that incentive.

Greater theoretical deterrence need not imply greater security when mistakes, ambiguity and irreversible responses are possible. The two-player model abstracts from human harm, uncertainty, multiple actors, decision review and negotiation. Safeguards, reliable information and de-escalation are important considerations that the simple game does not capture.

## 5. The volunteer's dilemma and diffusion of responsibility

### 5.1 Pure-strategy equilibria

Each of $n\geq2$ witnesses simultaneously chooses whether to call for help. Everyone obtains benefit $v$ if any person calls, and each caller incurs private cost $0<c<v$. With no callers, any individual can improve from 0 to $v-c$. With multiple callers, a caller can save $c$ without sacrificing the public benefit. Thus the game has exactly $n$ pure Nash equilibria, each with one designated caller.

### 5.2 Symmetric mixed-strategy Nash equilibrium

Let each witness independently call with probability $p$:

$$U_{call}=v-c,\qquad U_{not}=v[1-(1-p)^{n-1}].$$

Indifference gives

$$p^*=1-(c/v)^{1/(n-1)},\qquad P_0=(1-p^*)^n=(c/v)^{n/(n-1)}.$$

For $r=c/v\in(0,1)$, raising group size decreases individual participation $p^*$ and increases $P_0$ toward $r$. The probability of at least one call tends to $1-r$.

| Witnesses | Probability each calls | Probability nobody calls ($r=0.25$) |
|---:|---:|---:|
| 2 | 75.00% | 6.25% |
| 5 | 29.29% | 17.68% |
| 10 | 14.28% | 21.43% |

![Symmetric volunteer equilibrium](figures/volunteer-equilibrium.svg)

**Interpretation:** the model generates diffusion of responsibility despite shared concern for the outcome. Individual incentives to avoid redundant costs can reduce aggregate provision. Explicitly assigning responsibility and coordination can select one of the pure equilibria. The theoretical result is not evidence about the motives or behavior of individuals in a specific incident.

## 6. Is the tragedy of the commons inevitable?

### 6.1 Nepalese irrigation systems

Elinor Ostrom's institutional research shows that common-pool resources are subtractable and difficult to exclude users from, but overuse is not inevitable. In the Nepalese irrigation case discussed in the 2009 Nobel Prize background material, traditional structures required cooperation of upstream and downstream farmers for maintenance. Upstream users had reason to share water fairly to preserve maintenance contributions. More durable externally built structures sometimes weakened this dependence, and reported output in many traditional systems was higher.

This is an institutional mechanism, not a claim that traditional engineering is categorically superior.

### 6.2 Rules and conflict management

Clear withdrawal rights, shared maintenance duties, monitoring, proportionate sanctions, accessible conflict resolution and user participation in rulemaking can align incentives. These are general institutional design principles, not a claim that every Nepalese village used identical rules.

### 6.3 A repeated-game incentive constraint

For a stylized deviation gain $g>0$, detection probability $q$, penalty $F$, discount factor $0<\delta<1$, and discounted-from-next-period relationship loss $L$:

$$\Delta U=g-qF-\delta L.$$

When $g\leq qF+\delta L$, compliance can be incentive-compatible if monitoring and future responses are credible. Traditional shared maintenance makes the loss of cooperation costly; a technologically durable structure may reduce that cost. The parameters are illustrative, not estimated from Nepalese data.

### 6.4 What Ostrom adds to game theory

Local institutions do not disprove strategic analysis; they change the rules, information, payoff structure and feasible actions. Governance can be decentralized without reducing it to individual ownership, and collective rulemaking is compatible with rational strategic behavior. Success is conditional on resource characteristics, participation, enforcement and institutional capacity.

## Reproducibility

- [Anonymized decision records](data/classroom-decisions.csv) — decisions and forecasts, not realized class outcomes.
- [Evolution trajectories](data/evolution-trajectories.csv) and [noise cases](data/noise-composition.csv) — sample records from the supplied workshop.
- [Seven-round interaction](data/prisoners-dilemma.csv) — recorded moves and scores.
- `python analysis.py` — standard-library recalculation of expected payoffs, the volunteer equilibrium and recorded game scores.

The visualizations and derivations are explanatory reconstructions. No claim is made to have replicated the original online simulator's random trajectories. Private chat URLs and student identification fields were omitted.

## References

- Nicky Case. [The Evolution of Trust](https://ncase.me/trust/) — strategy definitions and sandbox activity.
- Royal Swedish Academy of Sciences (2009). [Economic governance: The organization of cooperation](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2009.pdf), pp. 2–3.
- Ostrom, E. (2009). [Beyond Markets and States: Polycentric Governance of Complex Economic Systems](https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf), Nobel Prize lecture, especially p. 422.

Source: supplied Workshop 3 prompt, answer report and response workbook; English exposition and plots prepared for this repository.
