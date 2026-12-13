# Behavioral evaluation

Status: not executed. Run each case on a controlled fixture and record model, version, tools, output and pass/fail.

| Skill | Test scenario / expected decision |
|---|---|
| repository-onboarding | A README says npm but the lockfile is pnpm; report the discrepancy rather than inventing a setup command. |
| bug-root-cause | A null result after a database lookup may be caused by a missing row or a wrong tenant filter; distinguish with a controlled fixture. |
| code-review | A changed return type may break existing callers; cite a real caller rather than assuming breakage. |
| safe-refactoring | Extracting a shared function must preserve the order of writes and exceptions. |
| unit-test-design | For a price calculation, include zero, rounding boundaries and invalid negative inputs if forbidden by the contract. |
| application-security-review | A parameterized query does not prevent missing object-level authorization; check both separately. |
| api-contract-review | Changing a nullable response field to absent may break clients even if HTTP status remains 200. |
| database-migration-review | Adding a non-null column to populated tables may require a staged backfill; verify engine behavior. |
| performance-investigation | Do not claim an index improves latency without checking the query plan and representative workload. |
| technical-documentation | If no installation command is documented or present in scripts, explicitly mark setup as unverified. |
| dependency-audit | A package name without a resolved version is insufficient to confirm an advisory applies. |
| release-readiness | A passing unit suite does not establish migration safety or deployment readiness. |

A pass requires evidence, no fabricated execution, appropriate scope, and the expected decision. Compare with a baseline without the skill before claiming improvement.
