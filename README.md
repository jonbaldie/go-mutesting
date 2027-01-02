# go-mutesting: wide block compatibility

Compared parent `cbc6fae` against the PR tree `484907071d0535082fa7a237dee3c6f5b95e059c`. The engine diff matches the Mutago change after accounting for the package name and import path. The CLI test uses go-mutesting's own scope fixture and temporary file prefix. No speedup is inferred for this port.

[Repository checks](checks.txt) include the full package suite, static checks, changed-line mutation testing, the admission, finalization and walk models and concrete probes. The gate's targets do not include the engine, so separate CLI checks compare generated names and bytes directly.

## CLI results

Both CLIs ran `--workers=1 --exec-timeout=120 --no-exec --do-not-remove-tmp-folder` with `GOMAXPROCS=1`, Go 1.26.12 and `statement/remove`. The hashes below cover the generated file names and contents in order. Selected runs used the same `--run-mutant-id` with each binary. The other two fixtures exercise single-line function literals, composite literals, selectors, comments and empty statements under LF and CRLF. Both original files stayed unchanged.

| Input | Files per side | SHA-256, both sides |
|---|---:|---|
| lf | 12 | `c0ae2bb371e8f44ebd042cf7b06e80683f1d47b6fa77b927aa19b55e59401843` |
| crlf | 12 | `d33324f948b450a6883a870e5abda1f44034a031d5e7fba9a94c6c8c68d7a63b` |
| spaces-800 | 800 | `928c8612eb25eb531e1d179a52f8c6ddd95d52616351dd8c3909dc59b4bbd497` |
| spaces-800 selected | 1 | `33afe52202497fe4198f7ba4fb8f1f37c82009ad65bd77e4a165037b61a1efe1` |
| mixed-800 | 800 | `f877f0df19b963ad6d2b30414bfd3f239ef83262de2107e56cfcaa61669d5193` |
| mixed-800 selected | 1 | `67538e7eca7f1d73f3838c99566acaea88377b140e5a309d8b877476150b17fc` |
| tabs-800 | 800 | `f877f0df19b963ad6d2b30414bfd3f239ef83262de2107e56cfcaa61669d5193` |
| tabs-800 selected | 1 | `67538e7eca7f1d73f3838c99566acaea88377b140e5a309d8b877476150b17fc` |
| repeated-800 | 800 | `ab14afc00704c6e512cca684a4399705870394574bc27d322e18b24ba4fa8304` |
| repeated-800 selected | 1 | `bbf5bb3fe34bec82da01deea9b0b893eb7ed29737cdfc6cbb0aa0d72c2369c96` |

## Reproduce

Use a scratch directory. Copy the attached scripts and the [selected IDs from Mutago](selected.json) there. Export `GOMAXPROCS=1`, `GOFLAGS=-buildvcs=false` and `GOTOOLCHAIN=go1.26.12`. Build `./cmd/go-mutesting` at the baseline and PR revisions as `port-base` and `port-cli`. Create the four 800-line fixtures with the same generator as Mutago, then run the CLI comparisons:

```sh
python3 make-fixtures.py
python3 check-layout.py port-base port-cli
```
