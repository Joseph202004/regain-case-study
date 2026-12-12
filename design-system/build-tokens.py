"""Build tokens.json (W3C Design Tokens format) from tokens.css.
Run:  python build-tokens.py   (tokens.css is the source of truth)"""
import re, json, os
here = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(here, 'tokens.css'), encoding='utf-8').read()
root = css[css.index(':root{'):]
root = root[:root.index('\n}')]
root = re.sub(r'/\*.*?\*/', '', root, flags=re.S)
pairs = re.findall(r'--rg-([\w-]+)\s*:\s*([^;]+);', root)

def kind(name, val):
    if name.startswith(('type-',)): return 'typography'
    if name.startswith('font-family'): return 'fontFamily'
    if name.startswith('weight-'): return 'fontWeight'
    if name.startswith(('shadow-', 'glow-', 'highlight-')): return 'shadow'
    if name.startswith('ease-'): return 'cubicBezier'
    if name.startswith('duration-'): return 'duration'
    if name.endswith('gradient'): return 'gradient'
    if name.startswith(('space-', 'radius-', 'size-', 'track-', 'screen-')): return 'dimension'
    if name.startswith('press-'): return 'number'
    return 'color'

def ref(val):  # var(--rg-green-300) -> {color.green.300}
    return re.sub(r'var\(--rg-([\w-]+)\)', lambda m: '{' + path(m.group(1)) + '}', val.strip())

GROUPS = [('green-', 'color.green'), ('amber-', 'color.amber'), ('red-', 'color.red'), ('neutral-', 'color.neutral'),
          ('bg-', 'semantic.bg'), ('border-', 'semantic.border'), ('text-', 'semantic.text'), ('accent', 'semantic.accent'),
          ('action-', 'semantic.action'), ('status-', 'semantic.status'), ('data-', 'semantic.data'),
          ('font-', 'font'), ('weight-', 'font.weight'), ('type-', 'typography'), ('track-', 'typography.tracking'),
          ('space-', 'space'), ('screen-', 'space'), ('radius-', 'radius'), ('size-', 'size'),
          ('shadow-', 'elevation'), ('glow-', 'elevation'), ('highlight-', 'elevation'),
          ('ease-', 'motion.ease'), ('duration-', 'motion.duration'), ('press-', 'motion')]
def path(name):
    for pre, grp in GROUPS:
        if name.startswith(pre):
            rest = name[len(pre):] if pre.endswith('-') else name[len(pre):].lstrip('-') or 'default'
            return grp + '.' + (rest or name)
    return name

out = {'$description': 'Regain design tokens. Generated from tokens.css by build-tokens.py; edit the CSS, not this file.'}
for name, val in pairs:
    node = out
    keys = path(name).split('.')
    for k in keys[:-1]: node = node.setdefault(k, {})
    node[keys[-1]] = {'$type': kind(name, val), '$value': ref(val), 'css': '--rg-' + name}
open(os.path.join(here, 'tokens.json'), 'w', encoding='utf-8').write(json.dumps(out, indent=2, ensure_ascii=False) + '\n')
print(len(pairs), 'tokens')
