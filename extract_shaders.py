from pathlib import Path
s = Path('main.bundle.js').read_text(encoding='utf-8')
parts = s.split('`')
lits = parts[1::2]
out = [x for x in lits if ('gl_FragColor' in x or 'gl_Position' in x or 'sampler2D' in x)]
print('template_literals', len(lits))
print('shader_like', len(out))
Path('shader_strings.txt').write_text('\n\n---SHADER---\n\n'.join(out), encoding='utf-8')
print('wrote shader_strings.txt')
