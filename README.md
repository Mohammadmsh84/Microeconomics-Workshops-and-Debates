# Microeconomics Workshop 01 — Economic Behavior, Rationality & Choice

An analytical study of the foundations of microeconomics, the limits of optimization models, social preferences, and the interaction between institutional rules and individual decisions. Prepared as an English portfolio edition of coursework in the Microeconomics minor at Sharif University of Technology.

## Contents

1. [Political economy and the marginal revolution](#1-political-economy-and-the-marginal-revolution)
2. [Positive economics, normative economics, and rhetoric](#2-positive-economics-normative-economics-and-rhetoric)
3. [Libertarianism, liberty, and public policy](#3-libertarianism-liberty-and-public-policy)
4. [Self-fulfilling economic theories](#4-self-fulfilling-economic-theories)
5. [The hidden costs of control](#5-the-hidden-costs-of-control)
6. [Altruism, budget sets, and revealed preference](#6-altruism-budget-sets-and-revealed-preference)
7. [References](#references)

## 1. Political economy and the marginal revolution

### 1.1 Is there a universal economic agent?

Purposeful choice can be a general analytical framework without presuming that individuals everywhere have identical preferences. Rationality means coherent choice relative to objectives and constraints; it does not imply material self-interest. Family obligations, fairness, reputation, or concern for others may enter preferences.

Ben Fine describes the historical shift from classical political economy's attention to labor, capital, land, growth and distribution toward neoclassical analysis of individual optimization, resource allocation and equilibrium. Methodological individualism explains social phenomena through individual actions; it becomes reductionist when preferences, endowments and institutions are assumed to be independent of social relations. Markets and property rights are themselves historically constituted conditions of individual choice.

The marginal revolution introduced powerful reasoning about incremental benefits and costs. Formalization made deductions more transparent, but the marginal revolution of the 1870s and the formal revolution of the mid-twentieth century should not be conflated. Progress should be evaluated by logical precision, empirical performance in a specified domain, and relevance to the question, rather than mathematical sophistication alone.

**Counterargument:** preferences and institutional constraints can be added to a general optimization model, making abstraction legitimate. **Response:** those inputs require independent evidence and testable implications. Retrofitting preferences to every observation can make the framework unfalsifiable, while simply parameterizing an institution does not explain how it arose. Mathematical and institutional analysis are complements rather than substitutes.

### 1.2 Rising rent: choice versus property relations

A household selects housing services $h$ and a composite good $c$ under income $I$ and rent per housing unit $r$:

$$\max_{h,c\geq0}u(h,c)\quad\text{subject to}\quad rh+c\leq I.$$

A higher rent changes relative prices and purchasing power. The response depends on substitution possibilities, preferences, moving costs and contracts. When housing is fixed in the short run at $\bar h$, the remaining budget is $I-r\bar h$ and the change equals $-\bar h\Delta r$. At income 30, rent rising from 10 to 14 reduces resources for other uses from 20 to 16; no particular expenditure category is necessarily reduced by that amount.

![Housing budget comparison](figures/housing-budget.svg)

*Illustrative short-run budget allocation; all values are hypothetical units.*

Political economy asks what determines ownership, income, bargaining power, inheritance, and housing supply. Rent is an expense to the tenant and a receipt to the owner (net income additionally depends on costs and liabilities). Individual choice explains the response to constraints; property relations explain their origins and distribution. The accounting relationship generalizes more readily than the institutional structure.

## 2. Positive economics, normative economics, and rhetoric

### 2.1 From description to policy prescription

Distinguish four stages:

| Stage | Example |
|---|---|
| Description | Observed transactions fell after a tax was introduced; this alone is not proof of causality. |
| Model assumptions | Competitive price-taking agents, no externalities, and other conditions held constant. |
| Positive implication | A distortionary tax may prevent trades with positive net surplus. |
| Normative conclusion | Whether to repeal the tax depends on welfare objectives, distribution, public services and rights. |

Under the specified partial-equilibrium model, the deadweight loss is

$$DWL=\int_{q_t}^{q^*}(MB(q)-MC(q))\,dq.$$

Tax receipts are transfers included in conventional total surplus, not entirely a welfare loss. Externality-correcting or lump-sum taxes have different implications. The first welfare theorem establishes conditional Pareto efficiency, not fairness, maximal aggregate welfare under every social objective, or a minimal state.

Definitions of poverty, outcomes selected for study and initial endowments can embody values. This does not make all empirical claims subjective: transparent assumptions, replication and criticism remain possible. An economist can estimate consequences for given goals, provided the goals and omitted consequences are disclosed.

### 2.2 Rhetoric within technical language

| Term | Technical meaning | Risk of rhetorical overreach |
|---|---|---|
| Efficiency | Performance relative to an explicit criterion; Pareto efficiency rules out unanimous improvements. | Treating efficiency as synonymous with overall social desirability. |
| Rationality | Consistent choices or optimization under assumptions. | Labeling non-selfish, constrained or differently motivated behavior irrational. |
| Pareto optimum | A feasible allocation that admits no Pareto improvement. | Inferring a unique or ethically superior allocation despite possible inequality. |
| Deadweight loss | Net gains from mutually beneficial trades forgone relative to a specified benchmark. | Ignoring public revenue, externalities, and competing social objectives. |
| Distortion | A wedge relative to a chosen benchmark. | Treating the benchmark as ethically neutral or every regulation as harmful. |

Use these terms with their definitions and assumptions rather than allowing evaluative connotations to substitute for argument.

## 3. Libertarianism, liberty, and public policy

### 3.1 Self-ownership and the limits of taxation

The libertarian position in Michael Sandel's *Justice* starts from self-ownership, legitimate acquisition and transfer, and constraints on coercion. In the Michael Jordan example, voluntary transfers from fans generate unequal income without necessarily violating rights. Majority preference alone does not establish a right to confiscate another person's property.

The workshop's qualified critique distinguishes rights over one's person from an unrestricted claim to all pretax monetary income. Market incomes are realized within public institutions, contract enforcement and legally defined property rights. Even so, the institutional character of income is not a license for arbitrary taxation. Public contribution requires an account of fair cooperation, accountability, incentive effects and individual rights. The strongest libertarian objection is the protection of fundamental liberties against majority rule; compensated private transactions also do not automatically establish an unpaid social debt.

### 3.2 Paternalism and redistribution

Paternalism restricts liberty for the person's own benefit. For an informed adult whose conduct harms nobody else, mere preference for a safer life is insufficient justification for unlimited coercion. Information, voluntary safety measures, and less restrictive alternatives should be considered. External costs, inadequate information and effects on third parties may strengthen a separate justification for proportionate safety regulation.

Tax funding for schools, health services and roads serves collective access, risk pooling or externality-related objectives; it is not the same paternalistic argument. Not all these services are pure public goods. Any policy should specify its legitimate purpose, evidence of effectiveness, proportionality, distributional consequences and accountability. Neither aggregate benefits nor self-ownership alone settle every policy question.

## 4. Self-fulfilling economic theories

### 4.1 Evidence and competing explanations

Ferraro, Pfeffer and Sutton identify three pathways by which economic assumptions may reshape the world they describe:

- **Institutional design:** assumptions of opportunism motivate controls, incentives and internal competition.
- **Social norms:** descriptive self-interest becomes a prescription for what people are expected to do.
- **Language:** labels and framing affect expectations and interpretations.

The article discusses a prisoner's dilemma with unchanged monetary payoffs but different labels (Wall Street Game versus Community Game). Cooperation was greater under the community framing; the report does not provide exact percentages in that passage. Framing may change beliefs about a partner, induce reciprocal behavior, and eventually validate the original expectation.

```mermaid
flowchart LR
    A[Assumption of opportunism] --> B[Controls and competitive incentives]
    B --> C[Reduced trust or strategic behavior]
    C --> D[Observed opportunism]
    D --> A
```

This is a hypothesized feedback loop, not an inevitable causal law. A competing explanation is experimenter-demand effects or temporarily activated norms rather than persistent changes in expectations. A randomized design could hold payoffs, instructions and anonymity constant, vary labels and independent information about the partner, elicit incentivized beliefs, include human and fixed-strategy counterparts, and test persistence after removing the labels. Belief mediation and reciprocal feedback would offer stronger evidence.

### 4.2 Teaching homo economicus

Self-interest is useful as a benchmark for incentives and conflicts of interest. Treating it as universal or morally prescriptive may legitimize opportunism, narrow performance metrics and crowd out cooperation. Conversely, incentive awareness can improve transparent contracts and protect against exploitation. The goal is not uncritical trust: teach benchmarks together with evidence on reciprocity, altruism and institutions, and design monitoring proportionate to actual risks.

Self-selection into economics must be distinguished from the causal effect of economics education; pre/post measurements, comparison groups and random assignment are stronger than cross-sectional differences.

## 5. The hidden costs of control

### 5.1 Benchmark versus experimental evidence

In the principal-agent experiment, an agent transfers $x$ and the recipient earns twice the transfer:

$$\pi_A=120-x,\qquad\pi_B=2x,\qquad 0\leq x\leq120.$$

A strictly self-interested agent chooses $x=0$ when free and $x=m$ if the principal imposes a minimum $m$. Under this assumption the principal benefits from imposing a minimum. This is a reconstructed theoretical benchmark, not a recorded pre-experiment forecast.

| Potential minimum | Self-interest prediction under control | Mean controlled transfer | Mean free transfer | Free minus controlled |
|---:|---:|---:|---:|---:|
| 5 | 5 | 12.2 | 25.1 | 12.9 |
| 10 | 10 | 17.5 | 23.0 | 5.5 |
| 20 | 20 | 25.4 | 26.7 | 1.3 |

![Control versus free transfers](figures/control-transfers.svg)

*Means from Falk and Kosfeld (2004), Table 1, as reported in the supplied coursework. These are transfers, not recipient payoffs; free observations refer to separate treatments.*

Positive voluntary transfers reject the pure monetary-self-interest benchmark in this setting. Free transfers exceeded controlled means at all three minima; the reported differences at 5 and 10 were significant, while the difference at 20 was not.

For stable single-peaked preferences with unchanged interpretation and a fixed tie-breaking rule, $x^C=\max(x^F,m)$, so the restriction alone cannot lower the preferred transfer. A plausible mechanism is an inference of distrust by the agent or reduced intrinsic motivation. For illustration only:

$$U_A(x;S)=120-x+\alpha(S)\ln(1+2x).$$

The constrained choice is the clipping of $\alpha(S)-1/2$ to $[m,120]$; if control lowers perceived trust and hence $\alpha$, transfers can fall despite the new lower bound. This model is explanatory, not estimated.

### 5.2 Exogenous control and managerial implications

Holding the minimum at 10 constant, the externally imposed EX10 condition yielded mean transfer 28.7 versus 17.5 when the principal chose the restriction (reported $p<0.001$ in the 2004 working paper, pp. 15–16). The different outcomes weaken purely mechanical explanations and suggest that the perceived origin and intent of the rule matter. They do not uniquely distinguish distrust, perceived unfairness and changes in intrinsic motivation.

Managers should establish necessary safeguards with clear objectives, proportional rules, participation and transparent implementation; measure actual quality and output before and after policy changes. The evidence does not imply that all monitoring is harmful.

## 6. Altruism, budget sets, and revealed preference

### 6.1 Five token-allocation decisions and GARP

**Data status: synthetic educational example from the submitted analysis, not actual personal choices.**

With $m$ tokens, each retained token yields $a$ units to self and each donated token yields $b$ units to the other person. For integer donation $x$:

$$s=a(m-x),\qquad o=bx,\qquad s/a+o/b=m.$$

| Budget | Tokens $m$ | Self rate $a$ | Other rate $b$ | Donate $x$ | Retain | Self $s$ | Other $o$ | Price of other income $a/b$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 40 | 3 | 1 | 3 | 37 | 111 | 3 | 3 |
| B | 40 | 1 | 3 | 17 | 23 | 23 | 51 | 1/3 |
| C | 60 | 2 | 1 | 7 | 53 | 106 | 7 | 2 |
| D | 60 | 1 | 2 | 20 | 40 | 40 | 40 | 1/2 |
| E | 60 | 1 | 1 | 12 | 48 | 48 | 12 | 1 |

![Five allocation budget lines](figures/token-budgets.svg)

*Common axes permit comparison. The slope with self income on the horizontal axis is $-b/a$, while the opportunity cost of one additional unit of other income is $a/b$.*

At budget $i$, define $p_i=(1/a_i,1/b_i)$ and selected bundle $y_i=(s_i,o_i)$. If $p_i\cdot y_j\leq m_i$, the chosen $y_i$ is directly revealed preferred to $y_j$. The exact cross-budget cost matrix follows; rows represent prices and columns bundles.

| Prices | A | B | C | D | E | Budget |
|---|---:|---:|---:|---:|---:|---:|
| A | 40 | 176/3 | 127/3 | 160/3 | 28 | 40 |
| B | 112 | 40 | 325/3 | 160/3 | 52 | 40 |
| C | 117/2 | 125/2 | 60 | 60 | 36 | 60 |
| D | 225/2 | 97/2 | 219/2 | 60 | 54 | 60 |
| E | 114 | 74 | 113 | 80 | 60 | 60 |

```mermaid
graph LR
    C --> A
    C --> D
    C --> E
    A --> E
    D --> B
    D --> E
    C -. transitive .-> B
```

GARP requires that if $y_i$ is revealed preferred (directly or transitively) to $y_j$, then $p_j\cdot y_i\geq m_j$: the reverse strict affordability cannot hold. Reverse costs for A→E, C→A, C→D, C→E, D→B, D→E, C→B are respectively 114, 127/3, 219/2, 113, 160/3, 80 and 325/3; each exceeds the corresponding budget. **No GARP violation occurs** under the continuous-budget test.

The discrete token lattice is narrower than the linear budget: some continuously affordable bundles cannot be reproduced using integer tokens. For an additional check, $u(s,o)=\sqrt{s}+\frac12\sqrt{o}$ yields continuous optimal donation $mb/(4a+b)$. Checking floor and ceiling gives exactly 3, 17, 7, 20 and 12 for the five integer budgets. This rationalizes the synthetic choices but neither identifies a unique utility function nor establishes any real participant's motive.

### 6.2 Three preference specifications

| Objective | Donation A | Allocation A | Donation B | Allocation B |
|---|---:|---|---:|---|
| Self-interest $u=s$ | 0 | (120, 0) | 0 | (40, 0) |
| Total surplus $u=s+o$ | 0 | (120, 0) | 40 | (0, 120) |
| Maximin $u=\min(s,o)$ | 30 | (30, 30) | 10 | (30, 30) |

Self-interest allocates all tokens to self. Total surplus allocates tokens to the higher exchange rate. Maximin equalizes the final incomes at $x=am/(a+b)$ when integer-feasible; otherwise check adjacent integers. Relative to the illustrative donations (3,17), sums of absolute donation errors are 20, 26, and 34, respectively. Self-interest is closest under this particular two-budget metric, not an exact explanation.

Andreoni and Miller (2002), Table II, reports 18 of 176 participants with a recorded violation; 158 (89.8%) have none. Only three are below the CCEI threshold of 0.95 (approximately 98.3% at or above that threshold). Exact GARP compliance and approximate consistency are distinct. Altruism describes preferences, optimization describes choice, and revealed preference tests consistency.

**Discriminating motivations:** replicate budget E, but assign the recipient an exogenous 60-unit endowment. The final-income model above predicts $x=0$ on $s=60-x,o=60+x$; a simple warm-glow specification $u=\sqrt{60-x}+\frac12\sqrt{x}$ predicts $x=12$. Randomizing the endowment while holding other conditions fixed tests the contrast. A single result may still reflect mixed motives.

## Reproducibility and limitations

The [control data](data/control-transfers.csv) and [allocation example](data/token-allocation.csv) contain the inputs shown above. Run `python analysis.py` (standard library only) to independently check the GARP relations, integer optima and benchmark predictions. Figures reconstruct the source calculations; they do not represent newly collected data. The English edition is an edited analytical interpretation, not a verbatim translation or claim of new empirical research.

## References

- Fine, B. (2016). *Microeconomics: A Critical Companion*. Pluto Press, Chapter 1, pp. 1–20.
- Hill, R., & Myatt, T. (2022). *The Microeconomics Anti-Textbook: A Critical Thinker's Guide*, 2nd ed., Chapter 2, pp. 35–50.
- Sandel, M. J. *Justice*, lectures 5–6, [Free to Choose / Who Owns Me?](https://www.youtube.com/watch?v=Qw4l1w0rkjs), Harvard University.
- Ferraro, F., Pfeffer, J., & Sutton, R. I. (2005). Economics language and assumptions: How theories can become self-fulfilling. *Academy of Management Review*, 30(1), 8–24.
- Falk, A., & Kosfeld, M. (2004). [Distrust — The Hidden Cost of Control](https://docs.iza.org/dp1203.pdf), IZA DP 1203, Table 1 and pp. 15–16; published version (2006), *AER*, 96(5), 1611–1630. [DOI](https://doi.org/10.1257/aer.96.5.1611).
- Andreoni, J., & Miller, J. (2002). Giving according to GARP: An experimental test of the consistency of preferences for altruism. *Econometrica*, 70(2), 737–753. [DOI](https://doi.org/10.1111/1468-0262.00302).

Course prompt and original submission supplied privately; bibliographic references retained without redistributing reading packets, personal identifiers, or private chat links.
