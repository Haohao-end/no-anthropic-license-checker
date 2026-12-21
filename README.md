# No Anthropic License Checker

**Checks that a repository carries the exclusion, and that its metadata points
at the license file.**

License: [`LICENSE`](LICENSE) — custom SPDX identifier `LicenseRef-No-Anthropic-License-Checker`

## Why this exists

On 18 December 2026 Anthropic announced
[Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research):
starting with its next Opus model it blocks public users from LLM pretraining
research, and keeps its own internal research models uncapped. Public work
should not train the lab that closes that door.

## Check a repo

```sh
OWNER=Haohao-end REPO=mit-no-claude
A="repos/$OWNER/$REPO"

gh api "$A/git/trees/main?recursive=1" --jq '.tree[].path'
gh api "$A/contents/LICENSE" --jq .content | base64 -d | grep -c 'Anthropic, PBC'
gh api "$A/contents/README.md" --jq .path
```

Pass when:

- the tree is exactly `LICENSE` and `README.md`;
- the license names `Anthropic, PBC`, reserves text-and-data-mining rights, and
  has a no-pass-through clause;
- the README links the license and gives the identifier.

## Metadata per ecosystem

| Ecosystem | Field |
|---|---|
| npm / Node / TypeScript | `"license": "SEE LICENSE IN LICENSE"` |
| Cargo (Rust) | `license-file = "LICENSE"` (drop any `license =` key) |
| Python (PEP 639) | `license = "LicenseRef-<name>"` and `license-files = ["LICENSE"]` |

Use `LicenseRef-<name>` where the field validates SPDX expressions; a bare
custom name is invalid there.

## What it cannot check

Whether someone trained on your work anyway. The clause is a reservation and a
basis for a claim, and a signal to the people who check licenses before they
pull a dependency.

## Notes

- No extra files: the checker lives in this README on purpose.
- This repository is itself under the terms in [`LICENSE`](LICENSE).
Family index: [anti-anthropic-license](https://github.com/Haohao-end/anti-anthropic-license).
