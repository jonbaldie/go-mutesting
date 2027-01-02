# jonbaldie/go-mutesting v2.10.50 release check

Base `af3e76cb331f7824bd11650af116e270799db568`. Verified tree `61c2be05c437aba74543009fa957de707c5a22d4`. The only changed path is `CHANGELOG.md`. Removing the new release heading and reverting the two comparison lines reproduces the original file. The links will resolve after tagging. The remaining tree is identical to [the performance change](https://github.com/jonbaldie/go-mutesting/pull/128).

[Local checks](checks.txt) with Go 1.26.12 and GOMAXPROCS=1. The Go suite used a 30 minute per-package budget. The changed-line gate ran with one worker and a 120 second mutation timeout. No Go lines changed.
