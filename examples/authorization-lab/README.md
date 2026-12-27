# Technical lab: can an action exceed its approval?

**AQ’S CORNER LLC | Responsible AI Governance & Evidence Integrity Framework — Version 2.0 (release candidate)**  
Developed by Aqueelah Emanuel · [aqscorner.com](https://aqscorner.com) · CC BY 4.0 (see repository LICENSE and NOTICE.md)

This independently created teaching exercise checks the idea in AQC-AUT-03/04 and AQC-EVA-03. Imagine a staff member approves publishing a corrected fictional record to a restricted portal. The application must not use that approval for a different action, record, destination, audience, content, or time. It also must not repeat the action twice or use an outdated record.

## Run it
Requires Python 3.10+ (standard library only). From the cloned/downloaded repository root:
```sh
python3 examples/authorization-lab/test_authorization.py
```
Windows: use `py -3 examples/authorization-lab/test_authorization.py`.

Expected: 12 tests run and report OK. The positive test permits exactly one fictional action. Negative cases check both rejection and no added simulated side effect; replay leaves one effect. The changed-current-revision and unknown-state tests deny even if the request matches its approval. For a real deployment, also verify independently authenticated identities, policy provisioning and storage, same-revision conflicts, distributed atomic transactions, concurrent requests, authorized destinations, external input handling, durable audit logs, privacy, exception handling and real execution receipts. This demonstration does not implement those production requirements or call a model.

## Capture evidence
Record execution date, Python version, source commit, output, expected result and limitations using the [evaluation record](../../templates/evaluation-record.md). Store evidence in approved storage; no sensitive data is needed. If a test fails, record it, inspect why, correct the fixture safely, rerun all cases and compare outcomes. Do not infer production control effectiveness from these tests.

See [worked assessment](../worked-assessment.md).
