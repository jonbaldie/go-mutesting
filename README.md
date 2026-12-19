# Standalone go-mutesting verification

Compare the fork with [Mutago 9763789](https://github.com/quality-gates/mutago/commit/97637899cf7878abda907491974a806a89a95b41). The comparison checks 20 selected files, functions and configuration sections. It maps the module and executable names and ignores the order of the Docker exclusions. It does not compare release histories or claim every file is identical.

From this evidence directory, point MUTAGO and FORK at local clones containing the two commits. Set FORK_REF to the PR commit or its squash merge.

```sh
python3 parity.py "$MUTAGO" 9763789 "$FORK" f77af40
python3 parity.py "$MUTAGO" 9763789 "$FORK" "$FORK_REF"
```

The first comparison returns a nonzero status. The second matches all 20 checks. The baseline image built, but compiling the project inside it failed on Linux ARM64 because osutil used syscall.Dup2. The new Git and path tests reproduced the stale local branch, missing local branch and backslash exclusion failures on the old implementation.

## Reproduce the standalone checks

Check out the PR or its squash merge in the fork. Use Docker BuildKit with internet access. The build context contains only tracked files. The containers use no bind mounts.

```sh
git archive HEAD | docker build --no-cache -f dev.Dockerfile -t go-mutesting-dev -
docker run --rm --cpus=2 --memory=2g go-mutesting-dev
docker run --rm --cpus=2 --memory=2g go-mutesting-dev sh -ec '
  test ! -e .git
  go build ./...
  go mod verify
  make lint
  ineffassign ./...
  make test ./internal/importing ./internal/parser
  python3 -m unittest discover -s scripts
  ./.agents/skills/verify-custom-exec-restore/check.sh
  ./scripts/ci/toolchain-compat.sh
'
docker run --rm --network none --cpus=2 --memory=2g go-mutesting-dev go-mutesting --workers=1 --exec-timeout=60 --dry-run ./example
```

The local changed-line gate passed with zero eligible mutations in its selected packages. The separate CLI smoke test ran real mutations against the standard-library fixture. It checks type information and successful execution. It does not require every mutant to be killed.

The formal check covers the two bundled Unix scripts during completion, cancellation and timeout. The updated model allows the script to exit before its process group is killed. The real probe checks that the test child closes its pipe. In a disposable copy, replacing the source with the mutant made both the model invariant and real probe fail. Third-party scripts and descendants that leave the process group fall outside this check.

## Test scope

The clean build ran before the last four regression tests were added. The final archive used the same Dockerfile and rebuilt the source and CLI layers. The suite and tool logs in this directory come from that final archive. The importing tests also cross-compiled for Windows amd64. The backslash exclusion case ran on Linux and macOS.

The four extra regression tests ran separately on macOS under the race detector. Run the following from the fork to repeat them.

```sh
GOMAXPROCS=1 go test -race -count=1 -run 'TestBlockExclusions|TestEngineCoverageRunsCaseExpressionMutations|TestClauseHeadsAnchorOnlyMatchesClauseHeads' ./internal/annotation ./internal/engine
```
