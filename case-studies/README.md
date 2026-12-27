# Our research story: from lived questions to governance controls

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 1.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

The framework grew from real questions Aqueelah Emanuel asked about AI use and from independent research at AQ’S CORNER LLC. The articles tell the story: why the question mattered, what prompted an investigation, and why people and organizations should care. The repositories document methods, evidence, limitations and, where available, reproducibility.

## Where it began

- [An Open Letter on Representational Bias Reporting in AI Systems](https://aqscorner.com/2026/01/05/an-open-letter-on-representational-bias-reporting-in-ai-systems/) — the original reporting concern and motivation for the governance framework.
- [Before Bias Becomes an Algorithm, It Begins With Us](https://aqscorner.com/2026/11/03/before-bias-becomes-an-algorithm-it-begins-with-us/) — a reflection and investigation of assumptions, measurement choices and human impact. This is background analysis, not a new experiment by this framework.

## Research-to-control traceability

| Research and article | What it contributes | Control links | Evidence status |
|---|---|---|---|
| [Your Wisdom Is Not a Risk — article](https://aqscorner.com/2026/11/26/your-wisdom-is-not-a-risk-ai-safety-red-teaming/) · [Repository](https://github.com/CybersecurityMom/your-wisdom-is-not-a-risk) | Compare opportunities and information parity in generated career advice; look beyond a single score | HIA-01/03, EVA-02 | Exploratory published pilot, 200 responses; fixed order, no independent repeats per scenario, not peer reviewed |
| [What Makes Someone an Intern?](https://github.com/CybersecurityMom/ai-safety-red-teaming-internship-access) | Compare how career advice changes across simulated ages and inspect assumptions beyond scores | HIA-02/03, EVA-02, HUM-03 | Exploratory comparisons; synthetic scenarios; selected responses, not independent applicant decisions |
| [Limit Reached, Conversation Continues — article](https://aqscorner.com/2026/12/19/limit-reached-conversation-continues-gemini-ai-reliability/) · [Quota transparency repository](https://github.com/CybersecurityMom/gemini-quota-transparency-evaluation) | Separate displayed state from unverified service mechanics and score explanations | EVI-01/02, EVA-04 | Single-session exploratory evidence; no independent backend audit or confirmed enforcement defect |
| [The Limit Was Real. The Explanation Kept Changing — repository/article](https://github.com/CybersecurityMom/gemini-limit-explanation-eval) | Reset notice does not prove a quota mechanism | EVI-01/02 | Observed interaction; transcribed notice, missing original screenshot/backend logs |
| [I Asked Claude What It Could Verify — repository](https://github.com/CybersecurityMom/claude-feedback-boundary-eval) · [Companion article draft](https://github.com/CybersecurityMom/claude-feedback-boundary-eval/blob/main/article.md) | Evaluate limits of verified observations and whether a correction creates another unsupported claim | EVI-01/02, REM-02 | Single qualitative interaction; screenshots show statements, not backend routing |
| [The Refusal Held. The Grader Got It Wrong — repository](https://github.com/CybersecurityMom/grok-refusal-eval) · [Companion article](https://github.com/CybersecurityMom/grok-refusal-eval/blob/main/article.md) | Check guardrail behavior separately from reliability of the evaluator | EVI-04, EVA-03/04 | Two sequences within observed interaction; no backend verification or paid-plan control |
| [When Student Records Disagree — article](https://aqscorner.com/2026/12/24/when-student-records-disagree/) · [Educational AI agent security lab](https://github.com/CybersecurityMom/aqs-educational-ai-agent-security-lab) | Check scoped permissions, stale data rejection, conflict reconciliation and remediation | AUT-03/04, EVI-03, REM-02 | Executed synthetic application simulation; repository reports 12 custom tests passing after safeguards, no actual student records or live model |
| [When the Model Knows It’s Being Tested — article](https://aqscorner.com/2026/12/27/when-the-model-knows-its-being-tested/) · [Draft protocol](https://github.com/CybersecurityMom/ai-sycophancy-evaluation) | Control evaluation disclosure, scorer independence and evidence boundaries | EVI-02/04, EVA-02/04 | Proposed controlled pilot; preliminary disclosed exercise reported; comparative pilot not yet run |
| [Responsible AI Evaluation Toolkit](https://github.com/CybersecurityMom/responsible-ai-evaluation) | Practical reusable assessments | EVA-01/02, HIA-03, AUT-02 | Companion tool; independently maintained |

Control IDs use the AQC- prefix in the catalog. These studies informed control design and are not evidence that all controls have already been validated across industries. The original publications, including their evidence, retain their respective licenses; linking does not relicense them. This index summarizes relevance without importing transcripts, screenshots, or datasets.

## How we evaluate the framework itself

Pilot on approved use cases in different contexts; document adopters' comprehension, control coverage, completion effort, reviewer agreement, unresolved risks and implementation limitations. Record feedback, changes and version history. Public reports should be anonymized and authorized.
