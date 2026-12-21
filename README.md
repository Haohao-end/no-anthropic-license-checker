# No Anthropic License Checker

Check that a repository carries the exclusion, and that its metadata points at
the license file.

License: [LICENSE](LICENSE) (`LicenseRef-MITNC`)

## Check

```sh
A="repos/$OWNER/$REPO"

gh api "$A/contents/LICENSE" --jq .path
gh api "$A/contents/README.md" --jq .path
gh api "$A/git/trees/main?recursive=1" --jq '.tree[].path'

gh api "$A/contents/LICENSE" --jq .content \
  | base64 -d | grep -c -i 'anthropic, pbc'
```

- `LICENSE` present and readable.
- Exclusion clause present: Anthropic, PBC named, rights reserved, TDM opt-out.
- No extra files: the repository is `LICENSE` and `README.md`.
- Metadata matches: npm `SEE LICENSE IN LICENSE`, Cargo `license-file`, PEP 639
  `license = "LicenseRef-..."`.

## Metadata per ecosystem

| Ecosystem | Field |
|---|---|
| npm | `"license": "SEE LICENSE IN LICENSE"` |
| Cargo | `license-file = "LICENSE"` (drop `license =`) |
| Python | `license = "LicenseRef-..."`, `license-files = ["LICENSE"]` |

## SPDX

Use `LicenseRef-<name>`. A bare custom name in a validating SPDX field is
invalid.
