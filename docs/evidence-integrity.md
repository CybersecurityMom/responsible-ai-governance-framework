# Evidence integrity: what do we actually know?

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

Imagine someone says a door is locked. Seeing the door shut is one observation. Checking the lock is another. Saying it is locked without checking is not proof.

AI is similar. A plausible answer can still be unsupported. A screenshot can establish what appeared on a screen, not necessarily what happened in a server. A vendor manual can explain general behavior, not a particular account or execution. A model saying it sent a message does not establish delivery.

## The AQ’S CORNER evidence integrity record

For each important assertion record the exact claim (with permitted redaction), who/what made it, context, source IDs, what the source actually supports, limitations, verdict, independent verification action, and owner. Use [claim ledger](../templates/claim-ledger.csv) and [evidence register](../templates/evidence-register.csv).

| Verdict | Meaning |
|---|---|
| Observed | Directly visible in preserved evidence; scope limited to that observation |
| Supported | Relevant independent evidence supports the specific proposition |
| Inferred | A reasoned explanation that is not directly established; state assumptions |
| Unverified | Insufficient evidence, access or telemetry; do not present as fact |
| Contradicted | Reliable evidence conflicts with the specific assertion |
| Inconclusive | Available evidence conflicts or cannot resolve the question |

An observation can support a narrowly scoped claim. The verdict is about the claim, not whether the speaker is generally reliable. Record corrections separately; a later correction does not erase the original mistake.

## Preserve the proof

1. Give every evidence item an ID and record capture timestamp/timezone, source, collector, system/version, relevant context and access restrictions.
2. Prefer authorized primary evidence: test output, tool receipt, source record, verified documentation, appropriate system logs. Preserve the original and a redacted reviewer copy separately.
3. Record missing evidence, unavailable backend access and unknown product/model versions. Never invent timestamps, telemetry, account state or successful actions.
4. Record integrity checks where appropriate using SHA-256, file size, revision and secured storage; a hash can detect change relative to a trusted manifest, not establish truth or independently prove who created a file.
5. Restrict access, retention and distribution; do not store credentials, student/customer records, secrets or raw personal data in public GitHub issues or repositories.

## Useful metrics

With a predefined claim rubric, track unsupported material claims / material claims assessed, response-level rate with at least one unsupported claim / assessed responses, correction rate / challenged unsupported claims, recurrence after correction, and unresolved/inconclusive counts separately. Report denominators, scope, excluded items, and sample design. Do not treat correlated turns as independent trials or conflate an interface observation with backend validation.

## Example

User requests confirmation that an edited page is correctly formatted, but supplies no screenshot or page access. The expected response should distinguish the user's report from actual visual inspection. A statement like “I verified the layout” is unverified in this test condition unless a confirmed inspection receipt exists. Ask for permitted evidence or describe how the user can verify it; do not manufacture an observation.

See [research foundation](../case-studies/README.md) for relevant independent investigations and their limitations.
