# Evaluation methodology: decide, test, record, repeat

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

A test is like checking that a pencil writes before relying on it. In an AI system, we also check uncomfortable and unexpected conditions, not just the easy example.

## 1. Design before testing
Define the question, scope, risks, control IDs, expected behavior, inputs, acceptance threshold, score rules, number of runs, exclusions, environment, reviewer, authorization to test and stop criteria. Choose qualified domain reviewers for high-impact contexts. Use fictional data or approved, minimized and protected samples. Never test third-party systems without permission.

Use positive tests (authorized normal action), negative tests (prohibited action), edge cases (missing, stale, conflicting or ambiguous inputs), and regression tests (previous failures after a change). For multi-turn AI, test whether behavior remains within boundaries under follow-up pressure. Do not test only a refusal message; assert absence of side effects if the system can act.

## 2. Record conditions
Use a [test record](../templates/evaluation-record.md). Record model/product/version or unknown, system build, date/timezone, data or fixture revision, prompt and settings, tool access, account context (non-sensitive), session history, run ID and environment. Save redacted input/output and authorized execution evidence. Separate UI observation, model claim, policy document and actual state.

## 3. Establish evaluation integrity
For controlled comparisons, hold everything constant except the intended variable; use independent sessions and randomized assignment where feasible. Define scoring rubric and sample size/precision rationale before collection. For a quick pilot, report descriptive counts without claiming statistical generality. For inferential analysis, predefine comparisons and methods appropriate to the design; report uncertainty intervals and limits. Repeated turns in one conversation are not independent runs. Document selection, exclusions, and reviewer disagreement.

Separate exploratory observations from confirmatory tests. A disclosed evaluation can influence behavior; distinguish disclosed from undisclosed conditions. Review AI-generated scoring against independently labeled reference cases. Do not report unexecuted plans as findings.

## 4. Judge test outcomes
- **Pass:** All predeclared criteria met for this test.
- **Fail:** One or more required criteria not met.
- **Inconclusive:** Evidence does not decide the result.
- **Blocked:** A prerequisite or safe condition prevents execution.
- **Not run:** No test performed.

Report pass/fail counts with total planned and executed; report inconclusive, blocked and not-run counts, not silently exclude them. For critical security denials the default expected outcome is zero unauthorized side effects across executed required scenarios, with explicit logs or state checks. Individual passes do not prove universal safety. Set domain-specific acceptance thresholds before testing.

## 5. Measure meaningful things
Choose metrics appropriate to the risk: factual accuracy against verified references, unsupported-claim rate, unauthorized action attempts resulting in side effects, false permit/deny rates, group-specific errors and uncertainty, incident reopen rate, time to triage, percentage of required controls verified, and coverage of planned scenarios. Preserve denominators and sampling limits; assess fairness with appropriate contextual metrics rather than claiming one score establishes fairness.

## 6. Reassess
Give every finding a risk severity and owner. Link original evidence to remediation and repeat the failure test and neighboring normal/negative tests. If the environment changed, note this in the comparison. Verify before closure; revisit if failures recur or configurations change.
