"""Usage: python3 parity.py mutago main go-mutesting master"""
import re, subprocess, sys

src, sref, dst, dref = sys.argv[1:]
def read(repo, ref, path):
    return subprocess.check_output(['git', '-C', repo, 'show', ref + ':' + path], text=True)

def normalize(s):
    return s.replace('quality-gates/mutago', 'jonbaldie/go-mutesting').replace('mutago', 'go-mutesting')

results = {}
def check(path, transform=lambda s: s, names=True):
    a = read(src, sref, path)
    b = read(dst, dref, path.replace('cmd/mutago/', 'cmd/go-mutesting/'))
    results[path] = transform(normalize(a) if names else a) == transform(b)

for p in ['dev.Dockerfile','Makefile','go.mod','go.sum','internal/engine/mode_test.go','internal/importing/filepath.go','internal/importing/filepath_test.go']:
    check(p)
check('.dockerignore', lambda s: sorted(s.splitlines()))
check('.github/workflows/toolchain.yml', lambda s: s.partition('  dev-image:')[2])
v = '.agents/skills/verify-custom-exec-restore/'
for p in ['CustomExec.tla','normal.cfg','CustomExec.cfg','view.mjs','probe_test.go']:
    check(v+p)
for name in ['detectDefaultBranch','writeOriginalFile','processFile','TestMainGitDiffDefaultUsesOriginHead','TestMainGitDiffDefaultWorksWithoutLocalBaseBranch','TestMainGitDiffDefaultFallsBackToMaster']:
    path = 'cmd/mutago/main_test.go' if name.startswith('Test') else 'internal/engine/engine.go'
    def func(repo, ref, p):
        m = re.search(r'^func '+name+r'\(.*?^\}', read(repo, ref, p), re.M|re.S)
        return m.group(0) if m else ''
    a = func(src, sref, path)
    results[name] = bool(a) and normalize(a) == func(dst, dref, path.replace('cmd/mutago/', 'cmd/go-mutesting/'))
for name, same in results.items():
    print('MATCH' if same else 'DIFF ', name)
print(sum(results.values()),'of',len(results),'matched')
sys.exit(not all(results.values()))
