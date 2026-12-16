# Microeconomics Debate 01 — Why Political Economy and Institutions Matter

**Debate motion:** Is conventional microeconomics sufficient, on its own, to understand economic phenomena?

**Team position:** No. Conventional microeconomic models are analytically valuable, but the origins of constraints, ownership, access to resources, and bargaining power require institutional and political-economic analysis.

This English portfolio edition develops the argument recorded in a group debate for the Microeconomics minor at Sharif University of Technology. It preserves the team's original position while adding analytical structure, an illustrative welfare model and counterarguments. It is a collaborative coursework contribution, not a claim of sole authorship.

## 1. The four analytical perspectives

The debate reading presents four complementary approaches. Consider insufficient retirement saving as a common analytical problem.

| Approach | Primary explanatory variable | Example mechanism | Policy or research question |
|---|---|---|---|
| Neoclassical | Preferences, constraints and relative prices | Low disposable income or preference for present consumption | Does a saving subsidy change the opportunity cost? |
| Behavioral | Psychology, bounded rationality, framing and inertia | Procrastination and complex enrollment choices | Does automatic enrollment increase saving? |
| Experimental / empirical | Identification and measurable causal effects | Compare otherwise similar participants across rule designs | Which intervention causally changes observed outcomes? |
| Political economy / institutional | Property, distributions of power, history and rules | Lack of access to formal saving arrangements or stable employment | Which institutions determine access, bargaining and risk? |

These approaches are not mutually exclusive. A model can contain institutions and behavioral assumptions while being evaluated experimentally. The question is whether any one framework is adequate for every problem.

## 2. Opening statement — the institutional case

Standard microeconomics offers a disciplined language of constrained choice, incentives and equilibrium. Yet the analytical conclusion is conditional on an initial distribution of wealth, access, legal entitlements and market structure. Treating all of these as given may obscure the processes that create them.

Political economy examines economic choices in their historical context, with attention to property relations, access to technology and capital, social institutions and the distribution of power. The position is not to reject supply and demand, optimization or equilibrium. Rather, use them to describe behavior **within** a structure while also examining how that structure evolved, who shaped it and whose interests it serves.

## 3. Equal formal rules do not imply equal competitive opportunities

Consider two firms subject to the same nominal entry and competition rules. One has cheaper credit, stronger distribution networks, better market information and better access to productive technology. It can sustain a short-term loss or finance capacity that the other cannot. Even when firms face the same posted product price, their feasible choices differ.

An illustrative investment feasibility condition is

$$K_i\leq W_i+B_i,$$

where $K_i$ is required project investment, $W_i$ is available internal wealth and $B_i$ is available borrowing. If a project has positive expected private net present value, but a small firm's $W_i+B_i<K_i$, it may be unable to enter. A larger firm with access to lower-cost credit is not equivalently constrained.

```mermaid
flowchart LR
    A[Unequal finance and information] --> B[Different feasible investment sets]
    B --> C[Unequal ability to innovate or withstand losses]
    C --> D[Market concentration]
    D -. May reinforce .-> A
```

This mechanism is a hypothesis, not proof that all large firms obtained their positions through privilege. Efficient production and innovation may also yield larger market shares. The institutional question is whether barriers and financing terms arise from productive efficiency, adverse selection, exclusive access, or influence over the rules. Empirical testing should distinguish those channels.

## 4. Market prices do not always reflect social costs

A production process may reduce its expenses by shifting environmental damage onto a low-income neighborhood. Its private cost excludes health and ecological harms borne by others. Even if transactions are voluntary between purchasers and producers, affected residents may not be represented in those prices.

Define marginal private cost $MPC(q)$, marginal external cost $MEC(q)$ and marginal social cost:

$$MSC(q)=MPC(q)+MEC(q).$$

A price-taking market allocates output $q_m$ where marginal benefit equals $MPC$; the efficient benchmark $q^*$ instead satisfies $MB=MSC$. With positive external damage and otherwise standard assumptions, $q_m>q^*$. The surplus lost from the last units produced is

$$DWL=\int_{q^*}^{q_m}[MSC(q)-MB(q)]\,dq.$$

![Private and social costs](figures/externality.svg)

*Illustrative negative production externality. Example functions: MB = 100 − q, MPC = 20 + q, MSC = 40 + q. Thus market output is 40 and efficient output is 30, with a deadweight loss of 100 in illustrative units. This is not measured pollution data.*

Canonical microeconomics can identify an externality and motivate a tax, liability or regulation. The political-economy contribution asks who bears the damage, how zoning and participation allocate exposure, which costs are measured, and who can influence enforcement. Efficiency is not synonymous with distributive justice. The same total external damage may affect different communities with profoundly different welfare consequences.

## 5. Counterarguments and rebuttals

| Objection | Response |
|---|---|
| Standard economics can model credit constraints, monopoly, externalities and institutions. | Yes. Identifying abstract wedges is useful, but their historical creation, enforceability and distribution require explicit evidence rather than assuming the underlying rules. |
| Abstraction is necessary for any model. | Agreed. Omission is a problem only when omitted mechanisms determine the phenomenon being explained. The model's scope should be stated and its predictions tested. |
| Institutions are consequences of individual choices. | Some institutional arrangements can emerge from choices, but existing legal, social and political structures also condition choice. Both causal directions deserve investigation. |
| Intervention may create government failures. | The standard is comparison between feasible institutional arrangements, including enforcement and administrative costs, not automatic support for intervention. |

## 6. Proposed evaluation framework

1. Identify the economic outcome and relevant unit of analysis.
2. Model incentives and resource constraints transparently.
3. Trace the institutional origin of property, contracts, information and market access.
4. Evaluate causal evidence — distinguish correlation, selection, and genuine mechanisms.
5. Map the incidence of benefits, costs and externalities across stakeholders.
6. Compare realistic alternative policies using efficiency, equity, rights, feasibility and sustainability.

### Questions for the opposing team

- If two firms are formally subject to the same rules, what evidence is necessary to establish genuinely comparable competitive opportunities?
- How would a welfare analysis identify harms that are not represented in market prices?
- In a model that takes property rights and endowments as given, what explains their formation?
- Under what conditions should a model be extended, rather than treated as a sufficient explanation?

## Conclusion

Political economy and institutional economics deepen rather than displace microeconomic reasoning. Price and choice models describe important mechanisms; effective explanation requires determining which institutions create the feasible set, who can participate, who bears the costs, and how rules change over time. Economic performance should be evaluated not only by aggregate efficiency, but also by social incidence and long-run sustainability.

## Source and further reading

- Supplied *MicroMinor Debate Workshop* reading packet (four approaches to microeconomics).
- Supplied group position paper, *Debate 1* (institutional and political economy case).
- Fine, B. (2016). *Microeconomics: A Critical Companion*, Chapter 1.
- Friedman, M. (1953). The methodology of positive economics. In *Essays in Positive Economics* (discussed in the course reading).

The mathematical example and argument map are added explanatory illustrations. The source PDFs and student identifiers are not redistributed.
