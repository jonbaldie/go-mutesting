import pathlib
here=pathlib.Path(__file__).resolve().parent
def fixture(case):
    d = here / 'fixtures' / case
    d.mkdir(parents=True, exist_ok=True)
    (d / 'go.mod').write_text('module example.com/blocks\n\ngo 1.26.12\n')
    (d / 'fixture_test.go').write_text('package fixture\nimport "testing"\nfunc TestZero(t *testing.T) { if Sum(0) != 0 { t.Fatal("zero") } }\n')
    indent, size = case.split('-')
    tab = '  ' if indent == 'spaces' else '\t'
    src = 'package fixture\n\nfunc Sum(x int) int {\n' + f'{tab}if x > 0 {{\n'
    for i in range(int(size)):
        inner = '    ' if indent in ('mixed','repeated') and (i % 2 == 0 or i == int(size)-1) else tab * 2
        val = (i % 3 if indent == 'repeated' else i) + 1
        src += f'{inner}x += {val}\n'
    src += f'{tab}}}\n{tab}return x\n}}\n'
    (d / 'fixture.go').write_text(src)
    return d, int(size)


configs = here / 'fixtures'
configs.mkdir(exist_ok=True)
statement = configs / 'statement.yml'
statement.write_text('json_output: false\nenable_mutators: [statement/remove]\n')
for style in ('spaces','tabs','mixed','repeated'):
    fixture(style+'-800')
