import json
from report import HERE, ROOT, report

template = (HERE / 'template.html').read_text(encoding='utf8')
data = json.dumps(report()).replace('<', r'\u003c')
(ROOT / 'docs').mkdir(exist_ok=True)
(ROOT / 'docs/index.html').write_text(template.replace('__DATA__', data), encoding='utf8')
