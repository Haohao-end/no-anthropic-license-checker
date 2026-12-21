# No Anthropic License Checker

**Offline verification of license text.** Anthropic and parties acting for it receive no license.

[Full terms](LICENSE) · `LicenseRef-No-Anthropic-License-Checker`

Run `python3 check.py /path/to/repo` or pass several directories. With no argument it checks the current directory.

The checker compares each LICENSE against the bundled fingerprints, ignoring only line endings and the copyright holder line. It also checks the README license link and matching custom reference. Exit status is zero only if all directories match.

A mismatch calls for review. A match verifies text, not behavior or legal compliance. Refresh fingerprints when the terms change.
