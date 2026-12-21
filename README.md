# No Anthropic License Checker

**Confirm a repository actually carries the clause, and that its metadata points
at the license file.**

[`LICENSE`](LICENSE) - `LicenseRef-No-Anthropic-License-Checker`

## Why

On 18 December 2026 Anthropic said its next Opus model would refuse public users
pretraining research and cap what released models may do in AI R&D, while its own
internal models stay uncapped
([announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research)).

You will not argue a lab out of that. You can decline to hand it your work, and
write the refusal in the one file that travels with the code.

## Check a repository

```sh
OWNER=Haohao-end REPO=mit-no-claude
A="repos/$OWNER/$REPO"

gh api "$A/git/trees/main?recursive=1" --jq '.tree[].path'
gh api "$A/contents/LICENSE" --jq .content | base64 -d | grep -c 'Anthropic, PBC'
gh api "$A/contents/README.md" --jq .path
```

Pass when:

- the tree is exactly `LICENSE` and `README.md`;
- the license names `Anthropic, PBC`, reserves text-and-data-mining rights and
  has a do-not-hand-over section;
- the README links the license and states the identifier.

## Metadata

| Ecosystem | Field |
|---|---|
| npm / Node / TypeScript | `"license": "SEE LICENSE IN LICENSE"` |
| Cargo (Rust) | `license-file = "LICENSE"` (drop any `license =` key) |
| Python (PEP 639) | `license = "LicenseRef-<name>"` and `license-files = ["LICENSE"]` |

## What it cannot check

Whether anyone trained on the work anyway. A clause is a reservation you can
point at, plus one practical effect: license scanners and dependency review will
flag the repo, so it stays out of pipelines that feed the lab.

## Notes

- **Source-available, not OSI-approved.** The Open Source Definition forbids
  restrictions aimed at specific parties (OSD §5), so GitHub shows Other /
  custom, and that is the correct label.
- **Upstream code stays upstream.** Only apply this to work you own or may
  relicense. Never strip MIT, Apache-2.0, BSD or GPL notices from dependencies
  or forks.

Family index: [anti-anthropic-license](https://github.com/Haohao-end/anti-anthropic-license).