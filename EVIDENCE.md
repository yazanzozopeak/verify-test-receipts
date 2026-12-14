# Evidence and validation

Source: [a developer's firsthand report of unsupported test claims](https://www.reddit.com/r/ClaudeAI/comments/1yk21cn/your_agents_summary_is_not_evidence_i_started/) and [official pytest exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html). The Reddit thread is a qualitative signal, not a measure of how often this happens.

A disposable Python 3.12 unittest fixture checked four distinct statuses: zero collected (5 in this runtime), all skipped (0), intentional failure (1), and a real pass (0). A failing command piped to a successful Bash command returned 0 without pipefail and 1 with it. The follow-up fixture `check-stale-receipt.py` tests a relevant untracked input so it becomes clear why HEAD or a clean diff alone is insufficient. It reads only its own synthetic files.

The Windows Python 3.10 follow-up fixture accepts one real pass, rejects an all-skipped run (exit 0), and rejects a receipt when the selected untracked input differs between the two readings. It is an illustrative unittest fixture, not a generic parser or a tamper-proof attestation. The walkthrough requires matching a specific passing test for real Pytest use; the fixture does not require Pytest.
