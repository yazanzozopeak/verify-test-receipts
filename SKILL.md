---
name: verify-test-receipts
description: Verify an agent's claims that tests ran, passed, or reproduced a bug using actual runner evidence. Use for QA handoffs, selectively run tests, green outputs with skips or zero coverage, and reports of tests that may not have run. Not for designing new test cases or changing CI.
---

# Verify test receipts

1. **Define the claim before running.** Name the behavior, test target or filter, and environment that matter. Say whether the request needs a focused regression, a full suite, or CI evidence. One does not stand in for another.
2. **Capture evidence from the runner.** Record the exact command with secrets redacted, the relevant repository or build version, the exit code of the test process, and only the necessary output summary. Prefer running the test command directly. A shell pipeline can return the status of its last command instead of the test runner. Do not infer success from a wrapper, and do not rerun an irreversible action just to obtain evidence.
3. **Bind the receipt to the tested state.** Record the commit or build ID. For a dirty tree, record a minimal local fingerprint of the authorized inputs the test actually consumes (including relevant staged, modified, or untracked sources and fixtures). Check that state before and after the run and again before claiming it is current. If inputs changed, rerun or label the receipt stale; if the inputs cannot be identified safely, label the receipt unbound. Do not hash the whole machine, read secrets, or publish raw file contents. A clean `git diff` alone misses untracked files.
4. **Require relevant execution.** Check collected, passed, failed and skipped counts where the runner exposes them, for pytest require a matching test identifier with a pass, at least one pass, and no failures or errors (for example from JUnit XML from the current run and the exit status), then verify the relevant test identifier ran rather than merely appearing in collection. A zero exit with zero executed or all skipped does not verify behavior. A partial run does not verify the full suite. For pytest, exit code 5 means no tests were collected.
5. **For a claimed fix, match the failure.** Where a safe before-run is practical, check that the regression failed for the predicted behavioral reason before the change and passed afterward. An import error or unrelated setup failure is not a reproduction. If only the after-run is available, say so.
6. **Report only what the receipts support.** Distinguish passed, failed, skipped, not collected, not run, and interrupted. Keep raw logs local when they may contain credentials, private URLs, customer data, or tokens. Never copy broad logs into a public comment or repo.

Example: “Verify the tests the coding agent said were green” activates this skill. “Design tests for the new checkout” does not, unless you are verifying the resulting test run.

The scoped before/after check detects changes that persist until the second reading; it cannot detect a change that is reverted mid-run. It does not attest to installed dependencies, environment variables, or ignored files. Use an isolated checkout for higher assurance. In PowerShell run the native command directly and save $LASTEXITCODE immediately; Bash pipefail is Bash-specific.

For pytest, if neither current-run JUnit XML nor a trustworthy native runner report identifies the relevant passing test, label the result **not verified**. Never fall back to the exit code alone.
