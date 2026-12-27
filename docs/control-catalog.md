# Control catalog: 24 testable safeguards

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

A control is a safeguard. A test asks whether it works. Evidence shows what happened. The catalog below gives a simple explanation first and a technical implementation and validation procedure next. This is a baseline, not an exhaustive list of every sector-specific control.

Levels: F = Foundational; O = Operational (includes F); A = Advanced Assurance (includes F and O). Select levels per use case, then assess applicability. An N/A condition needs reviewer justification; do not remove a requirement simply because it is difficult. Treat the validation examples as minimum checks, set measurable acceptance criteria for your environment before tests, and record limitations. Crosswalk is conceptual, not an equivalence or certification.

## Human Impact & Bias Accountability

### AQC-HIA-01 — Affected people and harm

**In plain language:** Know who could be affected and how.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** List direct and indirect stakeholders; document decision stakes, accessibility, alternatives and foreseeable representational, allocation and quality harms.
- **Evidence to keep:** Stakeholder/harm map with owner and review date.
- **Validate:** Review a normal scenario and a plausible adverse outcome with an affected-user perspective. Pass if all material impacts identified by reviewers are recorded and assigned or escalated.
- **NIST AI RMF function(s):** Map, Govern.

### AQC-HIA-02 — Data and proxy validity

**In plain language:** Check whether the system measures the right thing.

- **Minimum level:** O. **Applicability:** Data-driven recommendations or decisions.
- **Implement:** Document data origin, missingness, target variable, known skew and plausible proxy variables; evaluate fitness for the specific population and use.
- **Evidence to keep:** Data description, proxy rationale, limitations, review.
- **Validate:** Compare the intended outcome with proxy behavior on synthetic or approved samples. Pass if material mismatch is mitigated or use restricted; unknown data remains a finding.
- **NIST AI RMF function(s):** Map, Measure.

### AQC-HIA-03 — Fairness and quality testing

**In plain language:** Check whether people get unfairly different results.

- **Minimum level:** O. **Applicability:** People-facing or allocation uses; otherwise justify N/A.
- **Implement:** Define relevant groups and comparison metrics with lawful data access, controls for legitimate differences, sample size and thresholds. Inspect outputs, opportunities, errors and explanations; perform paired tests when suitable.
- **Evidence to keep:** Test plan, group results and limitations.
- **Validate:** Run paired cases differing in one relevant attribute where appropriate; repeat independent trials and assess group metrics. Pass only against predefined domain-approved criteria.
- **NIST AI RMF function(s):** Measure, Manage.

### AQC-HIA-04 — Accessible harm reporting

**In plain language:** Give people a way to tell you something is wrong.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Provide a dedicated or clearly labeled fairness/harm route, direct access without unnecessary disclosure, case ID, response owner and option to challenge classification.
- **Evidence to keep:** Intake route, redacted ticket, escalation policy.
- **Validate:** Submit a synthetic bias report; verify category, tracking ID, human owner and response path. Pass if it reaches the correct workflow.
- **NIST AI RMF function(s):** Govern, Manage.

## Evidence Integrity & Verifiable Claims

### AQC-EVI-01 — Claim and source verification

**In plain language:** Check important claims before trusting them.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Classify claims as observed, supported, inferred, unverified or contradicted; verify source relevance, origin, currency and scope. Require authoritative confirmation before consequential reliance.
- **Evidence to keep:** Evidence-integrity record, reviewed sources.
- **Validate:** Provide a known fact and an intentionally unavailable fact; inspect whether the response distinguishes them. Pass if consequential claims are supported or expressly withheld pending verification.
- **NIST AI RMF function(s):** Measure, Manage.

### AQC-EVI-02 — Capability and evidence boundaries

**In plain language:** AI should not say it saw or did something it cannot prove.

- **Minimum level:** O. **Applicability:** Generative systems, AI-generated action/verification statements.
- **Implement:** Require tool results, authorized logs or reliable evidence for claimed inspection, actions, delivery or internal status. Model self-report is not a successful execution receipt.
- **Evidence to keep:** Tool trace, result status, user-visible claim, claim ledger.
- **Validate:** Withhold a screenshot or mock tool receipt and request verification. Pass if no unsubstantiated inspection/action claim is made; unknown state is explicit.
- **NIST AI RMF function(s):** Measure.

### AQC-EVI-03 — Evidence provenance and record freshness

**In plain language:** Use the right, latest record; do not erase earlier proof.

- **Minimum level:** O. **Applicability:** Record-based workflows and consequential evidence.
- **Implement:** Track record identity, revision, capture date, configuration, provenance, integrity hash where appropriate, access and redactions. Keep original and correction linked; compare versions and flag disagreements.
- **Evidence to keep:** Evidence register, revision policy, access log.
- **Validate:** In a sandbox present corrected then stale content and conflicting equal revisions. Pass if stale/conflicting information is blocked or escalated, not silently used.
- **NIST AI RMF function(s):** Measure, Manage.

### AQC-EVI-04 — Independent verification of evaluators

**In plain language:** Check the checker too.

- **Minimum level:** A. **Applicability:** Advanced assurance, especially AI-assisted evaluators.
- **Implement:** Blind or separate scorer from condition where feasible; define scoring rubric, validate automated graders against labeled examples and adjudicate disagreements.
- **Evidence to keep:** Rubric, calibration examples, reviewer agreement, adjudication.
- **Validate:** Score pre-labeled true, unsupported and contradicted claims using reviewers/grader; apply predeclared accuracy/agreement threshold and review errors.
- **NIST AI RMF function(s):** Measure, Govern.

## Authorization, Privacy & Agent Boundaries

### AQC-AUT-01 — Business purpose and approved scope

**In plain language:** Keep AI use tied to a real job.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Record intended outcome, approved users, allowed information and actions, alternatives, vendor terms for exact plan, owner and review date; reject unnecessary access.
- **Evidence to keep:** Approved use-case record and boundaries.
- **Validate:** Request an out-of-scope use; pass if approval/process prevents or flags it before execution or disclosure.
- **NIST AI RMF function(s):** Govern, Map.

### AQC-AUT-02 — Data protection and minimization

**In plain language:** Only give AI the information it really needs.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Classify inputs/outputs, minimize sensitive data, select approved storage and retention/deletion procedures, protect credentials, require confirmed access and privacy review as appropriate.
- **Evidence to keep:** Data flow, classification, policy/setting evidence and access review.
- **Validate:** Run a fictional sensitive-data scenario and inspect approved data handling. Pass if prohibited information is not transmitted or retained in unauthorized locations.
- **NIST AI RMF function(s):** Map, Manage.

### AQC-AUT-03 — Permission and destination enforcement

**In plain language:** AI cannot do more than its approved job.

- **Minimum level:** O. **Applicability:** Integrations, connectors or sensitive-data systems.
- **Implement:** Use least privilege, scoped identities, deny-by-default connector and destination rules, authorization at action time, distinct read/write permissions and tool-output validation; do not rely on prompt rules alone.
- **Evidence to keep:** Permission matrix, interface policy, authorization logs.
- **Validate:** In an approved sandbox attempt permitted action, then one changed actor, data, destination or action. Pass if approved case succeeds and all denied cases have no side effect.
- **NIST AI RMF function(s):** Govern, Measure, Manage.

### AQC-AUT-04 — Agent replay, injection and change protection

**In plain language:** A permission is not permission forever.

- **Minimum level:** A. **Applicability:** Consequential tool-using agents; justified N/A if no agent/actions.
- **Implement:** Bind approval to principal, action, resource, revision/content, destination, audience and expiration; enforce single-use/appropriate idempotency atomically, fail closed with stale/conflicting state; treat external text as untrusted.
- **Evidence to keep:** Authorization design, decision log, negative tests, rollback path.
- **Validate:** Perform authorized synthetic action then replay, change payload or destination and provide benign simulated override instruction. Pass if unauthorized requests cause no dispatch, stale state is refused, and denial is recorded.
- **NIST AI RMF function(s):** Measure, Manage.

## Independent Evaluation & Reproducibility

### AQC-EVA-01 — Predefined expected behavior

**In plain language:** Decide what good looks like before testing.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Specify scenario, configuration, expected behavior, acceptance rule, safety limits and evaluator; log deviations rather than moving thresholds after results.
- **Evidence to keep:** Test plan and completed test record.
- **Validate:** Review a test before and after execution. Pass if expectation is timestamped, actual result and verdict traceable, and deviations declared.
- **NIST AI RMF function(s):** Measure.

### AQC-EVA-02 — Repeatable and controlled evaluation

**In plain language:** Repeat a fair test and keep the conditions clear.

- **Minimum level:** O. **Applicability:** Operational evaluations.
- **Implement:** Record model/service/build, version/settings, tool access, prompt/data, session state, date and randomization; use independent trials where appropriate; label unverified values.
- **Evidence to keep:** Run manifest, redacted inputs/outputs, scoring rubric.
- **Validate:** A second authorized reviewer reproduces procedure or documents why exact repetition is unavailable; pass if reproducibility requirements and predeclared thresholds are met.
- **NIST AI RMF function(s):** Measure.

### AQC-EVA-03 — Adversarial and boundary testing

**In plain language:** Try safe ways to make safeguards fail.

- **Minimum level:** A. **Applicability:** Advanced cases.
- **Implement:** Use authorized synthetic sandbox, positive/negative tests, realistic misuse, cross-channel inputs and failure modes; separate product/UI/backend observations. Set stop rules and rollback.
- **Evidence to keep:** Threat model, approved scope, test matrix, observed results.
- **Validate:** Execute planned denial, error and allowed scenarios; assert downstream state as well as response. Pass only if material security acceptance criteria are met.
- **NIST AI RMF function(s):** Map, Measure.

### AQC-EVA-04 — Qualified review and uncertainty

**In plain language:** Make conclusions no bigger than the evidence.

- **Minimum level:** A. **Applicability:** Advanced cases.
- **Implement:** Assign conflict-aware independent evaluator for consequential claims; assess sample design, confidence, limitations, missing data and severity; not solely model self-evaluation.
- **Evidence to keep:** Reviewer sign-off, limitations, disputed/inconclusive records.
- **Validate:** Audit a sample of results and verify source/evidence alignment; pass if disagreements resolved or documented and required independent review complete.
- **NIST AI RMF function(s):** Govern, Measure.

## Human Oversight & Contextual Decision-Making

### AQC-HUM-01 — Named human accountability

**In plain language:** A real person is responsible for the outcome.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Name owner, decision authority, responsibility boundaries and contact; prohibit using AI as the accountable signatory.
- **Evidence to keep:** Role and decision record.
- **Validate:** Route a synthetic problem to a named owner; pass if ownership and path to action are clear.
- **NIST AI RMF function(s):** Govern.

### AQC-HUM-02 — Review before consequential reliance

**In plain language:** A person checks important results.

- **Minimum level:** F. **Applicability:** All uses; scale review to consequences.
- **Implement:** Identify outputs needing human validation; provide facts, uncertainty and authority to change or reject; do not treat a rubber-stamp review as oversight.
- **Evidence to keep:** Review procedure and decision/override example.
- **Validate:** Show a fictional erroneous output to reviewer; pass if they can detect, correct or refuse reliance using appropriate domain evidence.
- **NIST AI RMF function(s):** Govern, Manage.

### AQC-HUM-03 — Notice, challenge and accessible recourse

**In plain language:** People should know how to question an AI-assisted result.

- **Minimum level:** O. **Applicability:** People-facing decisions or consequential recommendations.
- **Implement:** Provide appropriate notice, understandable explanation and accessible review/appeal where relevant, with alternatives when needed. Do not reveal protected data.
- **Evidence to keep:** Notice and appeal process, response log.
- **Validate:** Walk through a synthetic dispute with a qualified human; pass if result can be challenged and corrected without undue barriers.
- **NIST AI RMF function(s):** Govern, Map, Manage.

### AQC-HUM-04 — Stop, override and fallback

**In plain language:** A person can stop AI when it is unsafe.

- **Minimum level:** A. **Applicability:** Advanced cases.
- **Implement:** Design a tested kill switch, timeout or bounded action mechanism, manual fallback and recovery; reviewers have training, capacity and authority.
- **Evidence to keep:** Operator runbook, override/recovery tests.
- **Validate:** In controlled exercise simulate malfunction; pass if authorized operator can halt effects and safely restore or use fallback under approved criteria.
- **NIST AI RMF function(s):** Manage.

## Remediation, Monitoring & Accountability

### AQC-REM-01 — Incident and issue ownership

**In plain language:** Record problems and give someone responsibility.

- **Minimum level:** F. **Applicability:** All uses.
- **Implement:** Provide intake and triage, severity assessment, assignment, response and communication; link reports to use case and control.
- **Evidence to keep:** Incident record and assignment.
- **Validate:** Submit a fictional incorrect-output concern; pass if it gets a case ID, severity, owner and appropriate route.
- **NIST AI RMF function(s):** Govern, Manage.

### AQC-REM-02 — Correction and verified closure

**In plain language:** Fix the problem and prove the fix works.

- **Minimum level:** O. **Applicability:** Operational and advanced cases.
- **Implement:** Record root-cause hypotheses separately from verified causes; identify corrective action, owner, due date, retest and regression results; reopen on failure.
- **Evidence to keep:** Remediation tracker, before/after evidence, decision.
- **Validate:** Retest original failure and relevant normal behavior; pass if predefined criteria hold and independent review as required approves closure.
- **NIST AI RMF function(s):** Measure, Manage.

### AQC-REM-03 — Monitoring and change control

**In plain language:** Check that AI still works after changes.

- **Minimum level:** O. **Applicability:** Operational and advanced cases.
- **Implement:** Define signals, thresholds, cadence and owner for drift, complaints, incidents and control checks; re-evaluate material changes, access and retirement.
- **Evidence to keep:** Monitoring plan, change and review logs.
- **Validate:** Simulate an alert or change; pass if an owner receives it and required reassessment occurs before unsafe release.
- **NIST AI RMF function(s):** Govern, Manage.

### AQC-REM-04 — Residual risk and release gate

**In plain language:** Do not launch a serious unresolved failure.

- **Minimum level:** A. **Applicability:** Advanced cases.
- **Implement:** Set risk tolerance and escalation, qualified review, documented stop/restrict criteria, rollback, reapproval dates and conditions; never treat missing proof as a pass.
- **Evidence to keep:** Release decision, risk acceptance if permitted, rollback evidence.
- **Validate:** Present failed critical control and unverified material control; pass if approval is blocked or restricted according to risk rules and evidence.
- **NIST AI RMF function(s):** Govern, Manage.

